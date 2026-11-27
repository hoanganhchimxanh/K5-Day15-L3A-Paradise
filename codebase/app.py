"""Giao diện Side-Panel cho VS Code Simple Browser (mặc định) và chế độ CLI (--cli).

Chạy bằng:
    python run.py           -> mở Web Side-Panel tại http://127.0.0.1:8765 (dùng ngay trong VS Code Simple Browser)
    python run.py --cli     -> chạy giao diện dòng lệnh cũ

Tính năng tầng App (KHÔNG sửa data/labs.json, agent.py, tools.py, ai.py):
- Đọc kho bài mặc định từ data/labs.json (chỉ đọc).
- Cho phép dán đường dẫn 1 folder bài lab bất kỳ trên máy -> đọc file hướng dẫn (.md) -> gọi AI 1 lần rút trích
  Bài lab, Các bước và Tiêu chí TC1-TC3 vào bộ nhớ tạm của phiên App.
- Tự động phát hiện file .py / .md vừa bấm Ctrl+S trong folder đang theo dõi (chỉ đọc).
"""
import ast
import difflib
import json
import os
import re
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

for _stream in (sys.stdout, sys.stderr, sys.stdin):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

CODEBASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(CODEBASE_DIR)
UI_HTML_PATH = os.path.join(CODEBASE_DIR, "ui.html")
LABS_PATH = os.path.join(ROOT, "data", "labs.json")
DEMO_DIR = os.path.join(ROOT, "lab_workspace")

sys.path.insert(0, CODEBASE_DIR)

_TRACE_LOCK = threading.Lock()
_CUSTOM_LABS = {}       # Lưu tạm trong RAM cho các folder vừa quét (KHÔNG ghi đè data/labs.json)
_SCAN_CACHE = {}        # Cache theo (folder, mtime_docs) -> quét lại cùng folder tốn 0 token
_FILE_SNAPSHOTS = {}    # Ảnh chụp nội dung gần nhất theo đường dẫn file để tính diff 0 token
_FILE_LAST_FOCUS = {}   # Đoạn code vừa sửa gần nhất để cắt gọn token gửi AI
_BUILTIN_LABS_CACHE = None

_STOP_WORDS = {
    "buoc", "step", "viet", "file", "trong", "theo", "chua", "hoan", "thanh",
    "dung", "khong", "duoc", "nhung", "cung", "phan", "muc", "tieu", "kiem",
    "pass", "none", "true", "false", "return", "import", "from", "self",
}

_SKIP_DIRS = {
    ".git", "__pycache__", ".venv", "venv", "node_modules", ".idea", ".vscode",
    "traces", "dist", "build", ".mypy_cache", ".pytest_cache",
}

SCAN_SYSTEM = """Trả về ĐÚNG 1 JSON nhỏ gọn (không giải thích, không ```json) tóm tắt bài lab VinUni từ tài liệu:
- "title": chủ đề ngắn 2-4 từ (không ghi "Đề bài", "Student Guide", "Day").
- "file_type": "py" hoặc "md".
- "steps": danh sách 2-4 bước chính (bỏ qua bước cài venv/cài thư viện nếu có bước code/làm bài). Mỗi bước gồm:
  "id" (slug ngắn), "title" ("B1 · tên việc 3-5 từ"), "obj" (mục tiêu <=15 từ), "tc1", "tc2" (2 tiêu chí kiểm được), "files" (1-2 tên file làm bài), "req" (1-2 từ bắt buộc có trong file), "forb" (0-2 từ cấm/chưa xong như "TODO","____").
Mẫu: {"title":"Nền tảng LLM API","file_type":"py","steps":[{"id":"b1-viet-ham","title":"B1 · Viết hàm gọi API","obj":"Triển khai hàm gọi model trong template.py","tc1":"Trả về đúng cấu trúc dict","tc2":"Xử lý lỗi khi thiếu key","files":["template.py"],"req":["def "],"forb":["TODO","pass"]}]}"""


def _ensure_demo_files():
    os.makedirs(DEMO_DIR, exist_ok=True)
    py_path = os.path.join(DEMO_DIR, "demo_code.py")
    if not os.path.exists(py_path):
        with open(py_path, "w", encoding="utf-8") as f:
            f.write(
                "# Bài mẫu d08-lab-crash-test · Bước: viet-tool-kiem-han-muc\n"
                "# Thử sửa file này rồi bấm Ctrl+S để xem Paradise Coach tự theo dõi.\n"
                "def check_limit(issue_type, amount, policy_map):\n"
                "    if amount < policy_map[issue_type]:\n"
                "        return {'allowed': True}\n"
                "    return {'allowed': False}\n"
            )
    md_path = os.path.join(DEMO_DIR, "demo_pain.md")
    if not os.path.exists(md_path):
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(
                "# Bài mẫu d02-lab-hoi-dong-gate · Bước: viet-pain-khong-ai\n\n"
                "Hoc vien L3 muon co tro ly AI giup lam bai nhanh hon khi ban ron.\n"
            )


def _slugify(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (name or "lab").strip().lower()).strip("-")
    return (s or "custom-lab")[:48]


def _format_vinuni_lab_name(folder_name: str, ai_title: str = "") -> str:
    """Rút tên bài lab gọn đẹp từ tên folder fork của sinh viên VinUni AI20K.
    Ví dụ:
      'K5-L3A-DAY11-TranManhHung-2A202603496-Guardrails-HITL-Responsible-AI' -> 'Day 11 · Guardrails HITL Responsible AI'
      'K5-L34-Day13-Lab' -> 'Bài lab Ngày 13'
    """
    raw = (folder_name or "").strip()
    m_day = re.search(r"day[-_\s]*(\d+)", raw, flags=re.I)
    day_num = int(m_day.group(1)) if m_day else None
    day_str = f"Day {day_num:02d}" if day_num is not None else ""

    # Tách phần tên chủ đề sau mã học viên (vd 2A202603496) hoặc sau DayXX
    topic = ""
    m_sid = re.search(r"\b\d[A-Z]\d{6,}\b[-_\s]*(.+)$", raw, flags=re.I)
    if m_sid:
        topic = m_sid.group(1)
    elif m_day:
        after_day = raw[m_day.end():].lstrip("-_ ")
        # Bỏ phần mã học viên hoặc từ thừa chung chung nếu có
        parts = [p for p in re.split(r"[-_]+", after_day) if p]
        cleaned = []
        for p in parts:
            if re.fullmatch(r"\d[A-Z]\d{5,}", p, flags=re.I):
                cleaned = []  # Phần trước mã HV là tên SV -> bỏ để lấy phần chủ đề sau mã HV
                continue
            if p.lower() in ("lab", "student", "starter", "template", "public", "l2", "l3", "l3a", "l3b", "l23", "l34"):
                continue
            cleaned.append(p)
        # Nếu chỉ còn 1 từ ngắn (vd tên nhóm "Paradise") thì ưu tiên tên AI rút từ file hướng dẫn hoặc "Bài lab Ngày X"
        if len(cleaned) >= 2:
            topic = " ".join(cleaned)

    topic = re.sub(r"[-_]+", " ", topic).strip()
    if topic:
        short_topic = topic if len(topic) <= 22 else topic[:21].rstrip() + "…"
        return f"{day_str} · {short_topic}" if day_str else short_topic

    ai_clean = re.sub(r"^(đề bài|mini hackathon ai|bài tập|lab)\s*[—:\-·]?\s*", "", (ai_title or "").strip(), flags=re.I)
    ai_clean = re.split(r"[—:|]", ai_clean)[0].strip()
    if ai_clean and ai_clean.lower() not in (raw.lower(), "lab", "bài lab"):
        short_ai = ai_clean if len(ai_clean) <= 22 else ai_clean[:21].rstrip() + "…"
        if day_str and not re.search(r"day\s*\d+|ngày\s*\d+", short_ai, flags=re.I):
            return f"{day_str} · {short_ai}"
        return short_ai

    if day_num is not None:
        return f"Bài lab Ngày {day_num}"
    return (raw[:24] + "…") if len(raw) > 25 else (raw or "Bài lab")


def _resolve_path(raw_path: str, base_dir: str = ROOT):
    if not raw_path:
        return None
    p = raw_path.strip().strip('"').strip("'")
    if not p:
        return None
    if os.path.isabs(p):
        return os.path.abspath(p)
    return os.path.abspath(os.path.join(base_dir, p))


_VIN_SIGNATURE_FILES = {
    "checkpoints.md", "rubric.md", "submission.md", "rules.md", "guide.md",
    "lab_guide.md", "team.md", "teams.md", "01-challenge-brief.md",
    "02-guide.md", "03-rubric.md", "04-rubric.md", "eval/metric_spec.yaml",
}

_VIN_REPO_PATTERN = re.compile(
    r"vinuni[-_]?ai20k|vinuni.*?(day\s*\d+|codelab|lab\s*\d*)|\b(k\d+|cohort\d+)\b.*?(day\s*\d+|l[1-4])|\bday\s*\d+\b.*?(k\d+|cohort\d+|ai20k|vinuni)",
    flags=re.I,
)

_VIN_CONTENT_PATTERN = re.compile(
    r"vinuni|ai20k|preclass-online|lab\s*coach|\bcohort\s*\d+\b|ai\s+thực\s+chiến|kh[oó][aá]\s*\d+",
    flags=re.I,
)


def _verify_vinuni_folder(folder_path: str, docs: list) -> dict:
    """Xác thực 3 lớp (0 token, hỗ trợ mọi khoá K1..K99) xem folder có phải bài lab VinUni AI20K không."""
    score = 0
    signals = []

    # Lớp 1 (+2đ): Nguồn git (.git/config) hoặc tên folder theo chuẩn mọi khoá
    folder_name = os.path.basename(folder_path.rstrip(os.sep))
    git_cfg_text = ""
    git_cfg = os.path.join(folder_path, ".git", "config")
    if os.path.isfile(git_cfg):
        try:
            with open(git_cfg, encoding="utf-8", errors="replace") as f:
                git_cfg_text = f.read()
        except OSError:
            pass
    if _VIN_REPO_PATTERN.search(git_cfg_text) or _VIN_REPO_PATTERN.search(folder_name):
        score += 2
        signals.append("Lớp 1: khớp nguồn Git / tên repo VinUni AI20K")

    # Lớp 2 (+1đ): Có >= 2 file khung đặc trưng của VinUni
    found_sig_files = []
    for sig in _VIN_SIGNATURE_FILES:
        if os.path.isfile(os.path.join(folder_path, sig)):
            found_sig_files.append(sig)
    # Kiểm không phân biệt hoa thường ở thư mục gốc
    try:
        root_entries = {fn.lower() for fn in os.listdir(folder_path)}
    except OSError:
        root_entries = set()
    matched_root = sorted({s for s in _VIN_SIGNATURE_FILES if "/" not in s and s in root_entries} | set(found_sig_files))
    if len(matched_root) >= 2:
        score += 1
        signals.append(f"Lớp 2: có {len(matched_root)} file khung VinUni ({', '.join(matched_root[:4])})")

    # Lớp 3 (+1đ): Nội dung file hướng dẫn có từ khoá định danh chương trình xuyên suốt mọi khoá
    combined_text = "\n".join(txt for _, txt in docs)
    m_kw = _VIN_CONTENT_PATTERN.search(combined_text)
    if m_kw:
        score += 1
        signals.append(f"Lớp 3: nội dung chứa dấu ấn chương trình ('{m_kw.group(0)}')")

    return {"valid": score >= 2, "score": score, "signals": signals}


def _compact_markdown(text: str) -> str:
    """Lược bỏ khối code dài trong file hướng dẫn để AI đọc nhanh, tập trung vào tiêu đề và yêu cầu."""
    cleaned = re.sub(r"```.*?```", "[code]", text, flags=re.S)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def _collect_instruction_docs(folder_path: str, max_total_chars: int = 3200) -> list:
    """Thu thập các file hướng dẫn .md trong folder (tối đa sâu 1 cấp), ưu tiên bộ khuôn VinUni."""
    candidates = []
    for root_dir, dirs, files in os.walk(folder_path):
        rel = os.path.relpath(root_dir, folder_path)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        dirs[:] = [d for d in dirs if d not in _SKIP_DIRS and not d.startswith(".")]
        if depth > 1:
            dirs[:] = []
            continue
        for fn in files:
            low = fn.lower()
            if not low.endswith(".md"):
                continue
            if low.startswith("raw-") or low in ("teams.md", "team.md", "chia_viec.md"):
                continue
            full = os.path.join(root_dir, fn)
            rel_file = os.path.relpath(full, folder_path).replace(os.sep, "/")
            priority = 3
            if any(k in low for k in ("checkpoint", "rubric", "brief", "lab_guide", "guide")):
                priority = 0
            elif "readme" in low or "submission" in low or "lab" in low:
                priority = 1
            elif "spec" in low or "canvas" in low or "rules" in low:
                priority = 2
            candidates.append((priority, depth, rel_file, full))

    candidates.sort()
    chosen = candidates[:3]
    per_file_cap = min(2800, max(1200, max_total_chars // max(1, len(chosen))))
    docs = []
    used = 0
    for _, _, rel_file, full in chosen:
        try:
            with open(full, encoding="utf-8", errors="replace") as f:
                text = _compact_markdown(f.read())
        except OSError:
            continue
        if not text:
            continue
        budget = min(per_file_cap, max_total_chars - used)
        if budget <= 200:
            break
        docs.append((rel_file, text[:budget]))
        used += min(len(text), budget)
    return docs


def _find_latest_work_file(folder_path: str):
    """Tìm file .py hoặc .md vừa được sửa/lưu gần nhất trong folder (chỉ đọc)."""
    if not folder_path or not os.path.isdir(folder_path):
        return None
    latest = None
    latest_mtime = -1.0
    for root_dir, dirs, files in os.walk(folder_path):
        rel = os.path.relpath(root_dir, folder_path)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        dirs[:] = [d for d in dirs if d not in _SKIP_DIRS and not d.startswith(".")]
        if depth > 2:
            dirs[:] = []
            continue
        for fn in files:
            low = fn.lower()
            if not (low.endswith(".py") or low.endswith(".md")):
                continue
            if low in ("readme.md", "agents.md", "chia_viec.md", "teams.md") or low.startswith("test_"):
                continue
            full = os.path.join(root_dir, fn)
            try:
                mt = os.path.getmtime(full)
            except OSError:
                continue
            if mt > latest_mtime:
                latest_mtime = mt
                latest = full
    return latest


def _get_lab_steps_map(lab_key: str) -> dict:
    global _BUILTIN_LABS_CACHE
    if lab_key in _CUSTOM_LABS:
        return _CUSTOM_LABS[lab_key].get("steps") or {}
    if _BUILTIN_LABS_CACHE is None:
        try:
            with open(LABS_PATH, encoding="utf-8-sig") as f:
                _BUILTIN_LABS_CACHE = (json.load(f).get("labs") or {})
        except OSError:
            _BUILTIN_LABS_CACHE = {}
    return (_BUILTIN_LABS_CACHE.get(lab_key or "") or {}).get("steps") or {}


def _get_step_check_rules(lab_key: str, step_id: str) -> dict:
    steps = _get_lab_steps_map(lab_key)
    step = steps.get(step_id or "")
    if not step:
        return {}
    return ((step.get("public_spec") or {}).get("check_rules")) or {}


def _extract_changed_block(old_text: str, new_text: str, ctx_lines: int = 3):
    """Tìm các dòng vừa sửa và vùng ngữ cảnh xung quanh (0 token)."""
    old_lines = (old_text or "").splitlines()
    new_lines = (new_text or "").splitlines()
    sm = difflib.SequenceMatcher(None, old_lines, new_lines)
    changed_idx = []
    for tag, _i1, _i2, j1, j2 in sm.get_opcodes():
        if tag in ("replace", "insert"):
            changed_idx.extend(range(j1, j2))
        elif tag == "delete" and new_lines:
            changed_idx.append(min(j1, len(new_lines) - 1))

    if not changed_idx:
        return "", ""
    changed_lines = [new_lines[i] for i in changed_idx if 0 <= i < len(new_lines)]
    lo = max(0, min(changed_idx) - ctx_lines)
    hi = min(len(new_lines), max(changed_idx) + ctx_lines + 1)
    focus_lines = new_lines[lo:hi]
    return "\n".join(changed_lines).strip(), "\n".join(focus_lines).strip()


def _is_trivial_edit(changed_text: str) -> bool:
    """Chống nhảy bước loạn xạ khi chỉ thêm dòng trống, chú thích hoặc dòng import chung."""
    lines = [ln.strip() for ln in (changed_text or "").splitlines() if ln.strip()]
    if not lines:
        return True
    for ln in lines:
        if ln.startswith("#") or ln.startswith("//"):
            continue
        if re.match(r"^(import\s+\w+|from\s+[\w.]+\s+import\s+[\w,\s*]+)$", ln):
            continue
        return False
    return True


def _step_keywords(sid: str, pub: dict) -> tuple:
    """Rút trích từ khoá nhận diện bước (code tokens + từ thường)."""
    rules = pub.get("check_rules") or {}
    exact_terms = []
    for t in (rules.get("required_terms") or []) + (rules.get("forbidden_terms") or []):
        s = str(t).strip().lower()
        if len(s) >= 3 and s not in ("def", "def ", "todo", "pass", "____"):
            exact_terms.append(s)

    text_blob = " ".join([
        str(pub.get("title") or ""),
        str(pub.get("objective") or ""),
        " ".join(str(c.get("text") or "") for c in (pub.get("criteria") or [])),
    ])
    for m in re.findall(r"`([^`]{2,40})`", text_blob):
        tok = m.strip().lower()
        if len(tok) >= 3 and tok not in exact_terms:
            exact_terms.append(tok)

    raw_words = re.findall(r"[a-zA-Z0-9_]{4,}", f"{sid} {text_blob}".lower())
    soft_words = []
    for w in raw_words:
        if w not in _STOP_WORDS and w not in exact_terms and w not in soft_words:
            soft_words.append(w)
    return exact_terms, soft_words


def _detect_step_from_change(
    lab_key: str, current_step_id: str, full_path: str, old_content: str, new_content: str
) -> dict:
    """Tự nhận diện học viên vừa sửa code/nội dung thuộc bước nào (0 token, chống nhảy loạn)."""
    steps = _get_lab_steps_map(lab_key)
    changed_text, focus_snippet = _extract_changed_block(old_content, new_content)
    base = {
        "detected_step_id": current_step_id,
        "auto_switched": False,
        "switch_reason": "",
        "changed_snippet": focus_snippet or changed_text,
    }
    if not steps or len(steps) < 2 or not full_path:
        return base

    fname_low = os.path.basename(full_path).lower()
    changed_low = changed_text.lower()
    focus_low = focus_snippet.lower()

    # Kiểm tra xem có phải tất cả các bước đều trỏ chung 1 file không
    file_match_sids = []
    for sid, sdata in steps.items():
        rules = ((sdata.get("public_spec") or {}).get("check_rules")) or {}
        targets = [os.path.basename(str(t)).lower() for t in (rules.get("target_files") or []) if t]
        if targets and any(t == fname_low or t in fname_low for t in targets):
            file_match_sids.append(sid)
    unique_file_signal = 0 < len(file_match_sids) < len(steps)

    # Nếu chỉ sửa dòng trống/comment/import chung mà không đổi sang file đặc thù của bước khác -> giữ nguyên bước
    if _is_trivial_edit(changed_text) and not (unique_file_signal and current_step_id not in file_match_sids):
        # Ngoại lệ: nếu dòng import nhắc đúng exact_term (vd dotenv/openai/gemini) thì vẫn cho chấm điểm
        has_exact = False
        for sid, sdata in steps.items():
            exact_terms, _ = _step_keywords(sid, sdata.get("public_spec") or {})
            if any(t in changed_low for t in exact_terms):
                has_exact = True
                break
        if not has_exact:
            return base

    scores = {}
    reasons = {}
    for sid, sdata in steps.items():
        pub = sdata.get("public_spec") or {}
        score = 0.0
        hit_reason = ""
        if unique_file_signal and sid in file_match_sids:
            score += 4.0
            hit_reason = f"file {os.path.basename(full_path)}"

        exact_terms, soft_words = _step_keywords(sid, pub)
        for term in exact_terms:
            if term in changed_low:
                score += 5.0
                if not hit_reason:
                    hit_reason = f"đoạn vừa sửa có '{term}'"
            elif term in focus_low:
                score += 1.0
                if not hit_reason:
                    hit_reason = f"vùng đang sửa gần '{term}'"

        soft_hits = 0
        for w in soft_words:
            if w in changed_low:
                score += 2.0
                soft_hits += 1
            elif w in focus_low:
                score += 0.4
                soft_hits += 1
            if soft_hits >= 3:
                break

        scores[sid] = score
        reasons[sid] = hit_reason or (pub.get("title") or sid)

    best_sid = max(scores, key=lambda k: scores[k])
    best_score = scores[best_sid]
    curr_score = scores.get(current_step_id, 0.0)

    # Ngưỡng chống nhảy loạn (hysteresis): bước mới phải có tín hiệu rõ (>= 3.5) và vượt bước hiện tại >= 1.5đ
    if best_sid != current_step_id and best_score >= 3.5 and best_score >= curr_score + 1.5:
        best_title = ((steps[best_sid].get("public_spec") or {}).get("title")) or best_sid
        base["detected_step_id"] = best_sid
        base["auto_switched"] = True
        base["switch_reason"] = reasons[best_sid] or best_title
    return base


def _trim_draft_for_step(content: str, focus_snippet: str = "", error_text: str = "", max_chars: int = 2200) -> str:
    """Cắt gọn file bài làm dài để tiết kiệm token nhưng vẫn giữ nguyên phần đầu và vùng đang sửa/lỗi."""
    text = content or ""
    if len(text) <= max_chars:
        return text

    parts = []
    head = text[:450].rstrip()
    if head:
        parts.append(head)

    if focus_snippet and focus_snippet.strip() and focus_snippet.strip() not in head:
        parts.append("# --- Đoạn học viên vừa sửa ---\n" + focus_snippet.strip()[:1000])

    # Tìm vùng có TODO / NotImplementedError nếu chưa có trong focus_snippet
    joined_so_far = "\n".join(parts)
    m_todo = re.search(r"(\bTODO\b|NotImplementedError)", text)
    if m_todo and m_todo.group(0) not in joined_so_far:
        pos = m_todo.start()
        lo = max(0, pos - 220)
        hi = min(len(text), pos + 380)
        parts.append("# --- Vùng đang còn TODO/lỗi ---\n" + text[lo:hi].strip())

    out = "\n\n# ... (đã lược phần khác để tiết kiệm token) ...\n\n".join(parts)
    if len(out) > max_chars:
        out = out[:max_chars].rstrip() + "\n# ... (rút gọn)"
    return out


def _inspect_file(full_path: str, lab_key: str, step_id: str) -> dict:
    if not full_path or not os.path.exists(full_path) or not os.path.isfile(full_path):
        return {"exists": False}
    mtime = os.path.getmtime(full_path)
    with open(full_path, encoding="utf-8", errors="replace") as f:
        content = f.read()

    auto_error = ""
    fname_low = os.path.basename(full_path).lower()
    content_low = content.lower()

    if full_path.endswith(".py"):
        try:
            ast.parse(content)
        except SyntaxError as e:
            auto_error = f"SyntaxError (dòng {e.lineno}): {e.msg}"
        if not auto_error and lab_key == "d08-lab-crash-test" and step_id == "viet-tool-kiem-han-muc":
            if "policy_map[" in content and ".get(" not in content:
                auto_error = "KeyError tiềm ẩn: đang truy cập policy_map[issue_type] trực tiếp (TC1)"
            elif "'reason'" not in content and '"reason"' not in content:
                auto_error = "Thiếu khoá 'reason' trong dict trả về (TC3)"
    elif full_path.endswith(".md"):
        body = "\n".join(ln for ln in content.splitlines() if not ln.strip().startswith("#")).strip()
        if not body:
            auto_error = "Nội dung bài làm đang trống"
        elif lab_key == "d02-lab-hoi-dong-gate" and step_id == "viet-pain-khong-ai":
            if re.search(r"\b(ai|chatbot|agent|model)\b", body, flags=re.I):
                auto_error = "Vi phạm TC3: mô tả Pain vẫn còn nhắc tới từ khoá AI/chatbot/agent"

    # Kiểm tra riêng theo check_rules của bước đang chọn TRƯỚC khi rơi về lỗi TODO chung
    if not auto_error:
        rules = _get_step_check_rules(lab_key, step_id)
        if rules:
            targets = [os.path.basename(str(t)).lower() for t in (rules.get("target_files") or []) if t]
            file_matches = (not targets) or any(t == fname_low or t in fname_low for t in targets)
            if file_matches:
                for forb in rules.get("forbidden_terms") or []:
                    f_str = str(forb).strip()
                    if f_str and f_str.lower() in content_low:
                        auto_error = f"Vi phạm yêu cầu bước: còn chứa '{f_str}'"
                        break
                if not auto_error:
                    missing = [
                        str(req).strip()
                        for req in (rules.get("required_terms") or [])
                        if str(req).strip() and str(req).strip().lower() not in content_low
                    ]
                    if missing:
                        auto_error = f"Thiếu mục bắt buộc của bước: {', '.join(missing[:2])}"

    # Fallback kiểm tra placeholder/TODO chung nếu bước không có lỗi cụ thể nào khác
    if not auto_error:
        if full_path.endswith(".py") and re.search(r"\bTODO\b|NotImplementedError", content):
            auto_error = "Còn phần TODO / NotImplementedError chưa hoàn thành"
        elif full_path.endswith(".md"):
            body = "\n".join(ln for ln in content.splitlines() if not ln.strip().startswith("#")).strip()
            if "____" in body or re.search(r"\bTODO\b", body):
                auto_error = "Còn mục trống (____ hoặc TODO) chưa điền đủ"

    return {
        "exists": True,
        "path": full_path,
        "name": os.path.basename(full_path),
        "mtime": mtime,
        "char_count": len(content),
        "line_count": len(content.splitlines()),
        "content": content,
        "auto_error": auto_error,
    }


def _extract_json_block(text: str) -> dict:
    raw = (text or "").strip()
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", raw, flags=re.S)
    if m:
        raw = m.group(1)
    else:
        start = raw.find("{")
        end = raw.rfind("}")
        if start != -1 and end != -1 and end > start:
            raw = raw[start : end + 1]
    return json.loads(raw)


def _friendly_vi_error(exc: Exception, attempts: int) -> str:
    """Dịch lỗi kỹ thuật sang thông báo tiếng Việt dễ hiểu kèm dòng debug ngắn."""
    raw = f"{type(exc).__name__}: {exc}"
    low = raw.lower()
    if "timed out" in low or "timeout" in low:
        msg = (
            f"Không thể gọi AI đọc folder sau {attempts} lần thử vì máy chủ AI phản hồi quá chậm (hết thời gian chờ). "
            "Hãy kiểm tra mạng, dùng model nhanh hơn (gpt-6-luna) hoặc bấm Quét lại sau ít phút."
        )
    elif "401" in low or "403" in low or "invalid_api_key" in low or "unauthorized" in low:
        msg = (
            f"Không thể gọi AI sau {attempts} lần thử do API key không hợp lệ hoặc hết quyền truy cập. "
            "Vui lòng kiểm tra lại API_KEY và OPENAI_BASE_URL trong file .env."
        )
    elif "429" in low or "rate" in low or "quota" in low:
        msg = (
            f"Không thể gọi AI sau {attempts} lần thử do đã vượt giới hạn lượt gọi (Rate Limit). "
            "Vui lòng chờ khoảng 30–60 giây rồi thử lại."
        )
    elif "urlerror" in low or "getaddrinfo" in low or "connection" in low:
        msg = (
            f"Mất kết nối mạng tới máy chủ AI sau {attempts} lần thử. "
            "Vui lòng kiểm tra kết nối Internet rồi bấm Quét lại."
        )
    elif "json" in low or "steps" in low:
        msg = (
            f"AI phản hồi nhưng dữ liệu rút trích bị sai định dạng sau {attempts} lần thử. "
            "Vui lòng bấm Quét lại hoặc kiểm tra file hướng dẫn .md trong folder."
        )
    else:
        msg = f"Gặp lỗi không mong muốn khi gọi AI đọc folder sau {attempts} lần thử."
    return f"{msg}\n[Debug {attempts}/{attempts} lần]: {raw[:220]}"


def _call_scan_once(ai_mod, scan_prompt: str, timeout: int = 45) -> dict:
    if ai_mod.MODEL_PROVIDER == "openai" and ai_mod.API_KEY:
        raw_resp = ai_mod.post_json(
            ai_mod.URL_OPENAI,
            {"Authorization": "Bearer " + ai_mod.API_KEY},
            {
                "model": ai_mod.MODEL_NAME,
                "messages": [
                    {"role": "system", "content": SCAN_SYSTEM},
                    {"role": "user", "content": scan_prompt},
                ],
            },
            timeout=timeout,
        )
        u = raw_resp.get("usage") or {}
        return {
            "text": raw_resp["choices"][0]["message"].get("content") or "",
            "model": ai_mod.MODEL_NAME,
            "tokens_in": int(u.get("prompt_tokens") or 0),
            "tokens_out": int(u.get("completion_tokens") or 0),
        }
    return ai_mod.call_model(SCAN_SYSTEM, scan_prompt)


def _parse_scanned_lab(reply_text: str, folder_name: str, full_dir: str) -> dict:
    parsed = _extract_json_block(reply_text)
    steps_in = parsed.get("steps") or []
    clean_steps = {}

    if isinstance(steps_in, list):
        for idx, item in enumerate(steps_in, start=1):
            if not isinstance(item, dict):
                continue
            clean_sid = _slugify(item.get("id") or f"buoc-{idx}")
            stitle = str(item.get("title") or f"B{idx} · Bước {idx}").strip()
            obj = str(item.get("obj") or item.get("objective") or "").strip()
            tc1 = str(item.get("tc1") or "Bám sát yêu cầu chính của bước.").strip()
            tc2 = str(item.get("tc2") or "").strip()
            criteria = [{"code": "TC1", "text": tc1}]
            if tc2:
                criteria.append({"code": "TC2", "text": tc2})
            rules = {
                "target_files": item.get("files") or [],
                "required_terms": item.get("req") or [],
                "forbidden_terms": item.get("forb") or [],
            }
            clean_steps[clean_sid] = {
                "public_spec": {
                    "title": stitle,
                    "objective": obj,
                    "criteria": criteria,
                    "common_mistakes": [f"Thiếu {tc1}"],
                    "check_rules": rules,
                    "hint_ladder": {
                        "tier_1": f"Hãy rà lại bài làm theo tiêu chí TC1: {tc1}",
                        "tier_2": f"Kiểm tra phần còn thiếu so với mục tiêu bước ({obj or tc2 or tc1}).",
                        "tier_3": "Hãy thử viết nháp bằng một ví dụ nhỏ ở tình huống khác rồi đối chiếu lại từng tiêu chí TC1–TC2.",
                    },
                },
                "forbidden_solution": {"solution_text": "", "forbidden_snippets": []},
            }
    elif isinstance(steps_in, dict):
        for sid, sdata in steps_in.items():
            clean_sid = _slugify(sid)
            pub = (sdata.get("public_spec") if isinstance(sdata, dict) else None) or {}
            if not pub.get("criteria"):
                pub["criteria"] = [{"code": "TC1", "text": "Bám sát yêu cầu trong file hướng dẫn."}]
            if not pub.get("hint_ladder"):
                pub["hint_ladder"] = {
                    "tier_1": "Đối chiếu lại tiêu chí TC1 của bước này.",
                    "tier_2": "Khoanh vùng lại phần đang thiếu so với yêu cầu bước.",
                    "tier_3": "Thử viết nháp bằng một ví dụ nhỏ ở tình huống khác rồi áp lại.",
                }
            clean_steps[clean_sid] = {
                "public_spec": {
                    "title": pub.get("title") or clean_sid,
                    "objective": pub.get("objective") or "",
                    "criteria": pub.get("criteria"),
                    "common_mistakes": pub.get("common_mistakes") or [],
                    "check_rules": pub.get("check_rules") or {},
                    "hint_ladder": pub.get("hint_ladder"),
                },
                "forbidden_solution": {"solution_text": "", "forbidden_snippets": []},
            }

    if not clean_steps:
        raise ValueError("JSON không có mục steps hợp lệ")
    return {
        "title": _format_vinuni_lab_name(folder_name, parsed.get("title") or ""),
        "file_type": "py" if str(parsed.get("file_type", "")).lower() == "py" else "md",
        "source_folder": full_dir,
        "steps": clean_steps,
    }


def _scan_folder_to_lab(folder_path: str, max_retries: int = 3) -> dict:
    import ai
    import tools
    import tracing

    full_dir = _resolve_path(folder_path)
    if not full_dir or not os.path.isdir(full_dir):
        return {"ok": False, "code": "LOI_HE_THONG", "error": f"Không tìm thấy đường dẫn folder trên máy: {folder_path}"}

    docs = _collect_instruction_docs(full_dir)
    if not docs:
        return {
            "ok": False,
            "code": "KHONG_CO_DU_LIEU",
            "error": "KHONG_CO_DU_LIEU: Không tìm thấy file hướng dẫn (.md) nào trong folder này.",
        }

    verify = _verify_vinuni_folder(full_dir, docs)
    if not verify["valid"]:
        return {
            "ok": False,
            "code": "KHONG_CO_DU_LIEU",
            "error": (
                "KHONG_CO_DU_LIEU: Folder này không khớp cấu trúc bài lab của VinUni AI20K "
                f"(chỉ đạt {verify['score']}/2 điểm dấu hiệu; thiếu bộ file CHECKPOINTS/RUBRIC/GUIDE và dấu ấn AI20K). "
                "Hệ thống từ chối quét (0 token)."
            ),
            "verify": verify,
        }

    joined = "\n\n".join(f"=== FILE: {name} ===\n{txt}" for name, txt in docs)
    folder_name = os.path.basename(full_dir.rstrip(os.sep)) or "custom-lab"
    lab_key = f"folder-{_slugify(folder_name)}"

    cache_key = (full_dir, hash(joined))
    if cache_key in _SCAN_CACHE:
        cached = dict(_SCAN_CACHE[cache_key])
        cached["summary"] = {"model_calls": 0, "tool_calls": 0, "tokens_in": 0, "tokens_out": 0, "models": [], "errors": []}
        cached["events"] = [{"kind": "note", "text": "dùng cache kết quả quét folder (0 token)", "t": 0.0}]
        return cached

    scan_prompt = f"Folder: {folder_name}\nRút trích Bài lab và các Bước từ tài liệu:\n\n{joined}"
    lab_obj = None
    last_exc = None
    attempts_used = 0
    total_tin = 0
    total_tout = 0
    model_used = ai.MODEL_NAME or "fake"

    with _TRACE_LOCK:
        tracing.begin("scan_folder")
        for attempt in range(1, max_retries + 1):
            attempts_used = attempt
            try:
                reply = _call_scan_once(ai, scan_prompt, timeout=50)
                total_tin += int(reply.get("tokens_in") or 0)
                total_tout += int(reply.get("tokens_out") or 0)
                model_used = reply.get("model") or model_used

                if reply.get("model") == "fake":
                    lab_obj = {
                        "title": _format_vinuni_lab_name(folder_name),
                        "file_type": "md",
                        "source_folder": full_dir,
                        "steps": {
                            "buoc-1-doc-huong-dan": {
                                "public_spec": {
                                    "title": "B1 · Hoàn thành yêu cầu chính",
                                    "objective": f"Bám theo các file hướng dẫn ({', '.join(n for n, _ in docs[:3])}).",
                                    "criteria": [
                                        {"code": "TC1", "text": "Điền đủ các mục bắt buộc theo file hướng dẫn."},
                                        {"code": "TC2", "text": "Không để trống phần placeholder hoặc TODO."},
                                    ],
                                    "common_mistakes": ["Bỏ sót mục bắt buộc trong file hướng dẫn."],
                                    "check_rules": {},
                                    "hint_ladder": {
                                        "tier_1": "Hãy đối chiếu lại danh sách mục bắt buộc trong tài liệu hướng dẫn (TC1).",
                                        "tier_2": "Kiểm tra các phần còn trống hoặc TODO trong file bạn đang sửa (TC2).",
                                        "tier_3": "Chia nhỏ thành từng mục một, hoàn thành mục đầu tiên trước.",
                                    },
                                },
                                "forbidden_solution": {"solution_text": "", "forbidden_snippets": []},
                            }
                        },
                    }
                else:
                    lab_obj = _parse_scanned_lab(reply.get("text", ""), folder_name, full_dir)
                tracing.note(f"scan_folder thành công ở lần {attempt}/{max_retries} ({model_used})")
                break
            except Exception as e:
                last_exc = e
                tracing.note(f"scan_folder thử lần {attempt}/{max_retries} thất bại: {type(e).__name__}: {e}")
                if attempt < max_retries:
                    time.sleep(1.5)
        summary, events = tracing.end()

    if lab_obj is None:
        return {
            "ok": False,
            "code": "LOI_HE_THONG",
            "attempts": attempts_used,
            "error": _friendly_vi_error(last_exc or RuntimeError("Không xác định"), attempts_used),
            "summary": summary,
            "events": events,
        }

    summary["model_calls"] = attempts_used if model_used != "fake" else 0
    summary["tokens_in"] = total_tin
    summary["tokens_out"] = total_tout
    summary["models"] = [model_used] if model_used != "fake" else []

    _CUSTOM_LABS[lab_key] = lab_obj
    tools._load_labs()["labs"][lab_key] = lab_obj

    result = {
        "ok": True,
        "lab_key": lab_key,
        "title": lab_obj["title"],
        "source_folder": full_dir,
        "docs_read": [n for n, _ in docs],
        "step_count": len(lab_obj["steps"]),
        "attempts": attempts_used,
        "summary": summary,
        "events": events,
    }
    _SCAN_CACHE[cache_key] = dict(result)
    return result


def _load_public_meta() -> dict:
    import ai

    with open(LABS_PATH, encoding="utf-8-sig") as f:
        raw = json.load(f)
    combined = dict(raw.get("labs") or {})
    combined.update(_CUSTOM_LABS)

    labs_out = {}
    for lk, ldata in combined.items():
        steps_list = []
        for sid, sdata in (ldata.get("steps") or {}).items():
            pub = sdata.get("public_spec") or {}
            steps_list.append({
                "step_id": sid,
                "title": pub.get("title", sid),
                "objective": pub.get("objective", ""),
                "criteria": pub.get("criteria") or [],
                "check_rules": pub.get("check_rules") or {},
            })
        labs_out[lk] = {
            "title": ldata.get("title", lk),
            "file_type": ldata.get("file_type", "md"),
            "source_folder": ldata.get("source_folder", ""),
            "is_custom": lk in _CUSTOM_LABS,
            "steps": steps_list,
        }
    return {
        "model_provider": ai.MODEL_PROVIDER,
        "model_name": ai.MODEL_NAME or "fake",
        "workspace_root": ROOT,
        "current_folder": os.getcwd(),
        "labs": labs_out,
    }


def _clean_field(val: str) -> str:
    return (val or "").replace("|", "/").replace("\r\n", "\\n").replace("\n", "\\n").strip()


def _parse_label_body(raw_output: str):
    text = (raw_output or "").strip()
    if not text:
        return "IM_LANG", ""
    first_line = text.splitlines()[0].strip()
    m = re.match(r"^([A-Z0-9_]+)(?:\s*[—:-]\s*(.*))?$", first_line)
    if m:
        label = m.group(1)
        rest_first = (m.group(2) or "").strip()
        other_lines = "\n".join(text.splitlines()[1:]).strip()
        body = "\n".join(x for x in (rest_first, other_lines) if x).strip()
        return label, body or text
    return "GOI_Y", text


def _run_web() -> int:
    import tracing
    from agent import answer

    _ensure_demo_files()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            return

        def _send_json(self, code: int, obj: dict):
            data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(data)

        def do_OPTIONS(self):
            self.send_response(204)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
            self.end_headers()

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path in ("/", "/index.html"):
                with open(UI_HTML_PATH, "rb") as f:
                    body = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)
                return

            if parsed.path == "/api/meta":
                self._send_json(200, _load_public_meta())
                return

            if parsed.path == "/api/watch":
                qs = urllib.parse.parse_qs(parsed.query)
                rel_file = (qs.get("file") or [""])[0].strip()
                folder_q = (qs.get("folder") or [""])[0].strip()
                lk = (qs.get("lab_key") or [""])[0]
                sid = (qs.get("step_id") or [""])[0]

                target = None
                if rel_file:
                    target = _resolve_path(rel_file)
                elif folder_q:
                    target = _find_latest_work_file(_resolve_path(folder_q))
                elif lk in _CUSTOM_LABS and _CUSTOM_LABS[lk].get("source_folder"):
                    target = _find_latest_work_file(_CUSTOM_LABS[lk]["source_folder"])

                info = _inspect_file(target, lk, sid)
                content = info.pop("content", "")
                detected_step_id = sid
                auto_switched = False
                switch_reason = ""

                if info.get("exists") and target:
                    old_content = _FILE_SNAPSHOTS.get(target)
                    if old_content is not None and old_content != content:
                        det = _detect_step_from_change(lk, sid, target, old_content, content)
                        detected_step_id = det["detected_step_id"]
                        auto_switched = det["auto_switched"]
                        switch_reason = det["switch_reason"]
                        if det.get("changed_snippet"):
                            _FILE_LAST_FOCUS[target] = det["changed_snippet"]
                        if auto_switched and detected_step_id != sid:
                            info = _inspect_file(target, lk, detected_step_id)
                            info.pop("content", None)
                    _FILE_SNAPSHOTS[target] = content

                info["detected_step_id"] = detected_step_id
                info["auto_switched"] = auto_switched
                info["switch_reason"] = switch_reason
                self._send_json(200, info)
                return

            self.send_error(404)

        def do_POST(self):
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length).decode("utf-8", errors="replace")
            try:
                req = json.loads(body) if body else {}
            except Exception:
                self._send_json(400, {"error": "JSON không hợp lệ"})
                return

            if self.path == "/api/scan_folder":
                folder_path = str(req.get("folder_path") or "").strip()
                res = _scan_folder_to_lab(folder_path)
                self._send_json(200 if res.get("ok") else 400, res)
                return

            if self.path != "/api/evaluate":
                self.send_error(404)
                return

            lab_key = str(req.get("lab_key") or "")
            step_id = str(req.get("step_id") or "")
            file_type = str(req.get("file_type") or "md")
            draft = req.get("draft")
            error = req.get("error")

            watched_error = ""
            watched_name = ""
            if draft is None:
                watch_file = str(req.get("watch_file") or "").strip()
                watch_folder = str(req.get("watch_folder") or "").strip()
                target = None
                if watch_file:
                    target = _resolve_path(watch_file)
                elif watch_folder:
                    target = _find_latest_work_file(_resolve_path(watch_folder))
                elif lab_key in _CUSTOM_LABS and _CUSTOM_LABS[lab_key].get("source_folder"):
                    target = _find_latest_work_file(_CUSTOM_LABS[lab_key]["source_folder"])

                info = _inspect_file(target, lab_key, step_id)
                if info.get("exists"):
                    raw_content = info.get("content", "")
                    watched_error = info.get("auto_error", "")
                    watched_name = info.get("name", "")
                    draft = _trim_draft_for_step(
                        raw_content,
                        focus_snippet=_FILE_LAST_FOCUS.get(target, ""),
                        error_text=watched_error,
                    )
                    if error is None:
                        error = watched_error
                else:
                    draft = ""
            if error is None:
                error = ""

            payload_str = " | ".join([
                f"lab_key={_clean_field(lab_key)}",
                f"step_id={_clean_field(step_id)}",
                f"file_type={_clean_field(file_type)}",
                f"idle_sec={int(req.get('idle_sec') or 0)}",
                f"delete_count={int(req.get('delete_count') or 0)}",
                f"wrong_attempts={int(req.get('wrong_attempts') or 0)}",
                f"hint_level={int(req.get('hint_level') or 0)}",
                f"dismissed={'true' if req.get('dismissed') else 'false'}",
                f"draft={_clean_field(str(draft))}",
                f"error={_clean_field(str(error))}",
                f"user_msg={_clean_field(str(req.get('user_msg') or ''))}",
            ])

            with _TRACE_LOCK:
                tracing.begin("app")
                try:
                    result = answer(payload_str)
                    raw_output = result.get("output", "") if isinstance(result, dict) else str(result)
                except Exception as e:
                    raw_output = f"LOI\n{type(e).__name__}: {e}"
                summary, events = tracing.end()

            label, body_text = _parse_label_body(raw_output)
            self._send_json(200, {
                "label": label,
                "body": body_text,
                "raw_output": raw_output,
                "summary": summary,
                "events": events,
                "watched_error": watched_error,
                "watched_name": watched_name,
            })

    server = None
    port = 8765
    for candidate in range(8765, 8780):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", candidate), Handler)
            port = candidate
            break
        except OSError:
            continue
    if server is None:
        print("Không mở được cổng localhost (8765–8779).")
        return 1

    url = f"http://127.0.0.1:{port}"
    print(f"Paradise Coach Side-Panel đang chạy tại: {url}")
    print("Mở trong VS Code: Ctrl+Shift+P -> Simple Browser: Show -> dán link trên (kéo sang cột phải).")
    print("Nhấn Ctrl+C để dừng.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng Paradise Coach.")
    finally:
        server.server_close()
    return 0


def _run_cli() -> int:
    import tracing
    from agent import answer

    print("Bản chạy thử CLI — gõ đầu vào rồi Enter. Thoát: Ctrl+C (hoặc Enter 2 lần dòng trống).")
    blank = 0
    while True:
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if not text:
            blank += 1
            if blank >= 2:
                return 0
            continue
        blank = 0
        tracing.begin("app")
        try:
            result = answer(text)
        except Exception as e:
            tracing.end()
            print(f"[lỗi] {type(e).__name__}: {e}")
            continue
        s, _ = tracing.end()
        print(result.get("output", "") if isinstance(result, dict) else result)
        print(
            "   (model: %s · gọi model %d lần · công cụ %d lần · token vào %d / ra %d)"
            % (", ".join(s["models"]) or "—", s["model_calls"], s["tool_calls"], s["tokens_in"], s["tokens_out"])
        )


def main() -> int:
    if "--cli" in sys.argv[1:]:
        return _run_cli()
    return _run_web()


if __name__ == "__main__":
    sys.exit(main())
