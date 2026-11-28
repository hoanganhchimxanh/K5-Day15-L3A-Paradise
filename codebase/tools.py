"""Công cụ của bài toán — Phạm Hữu Đức (Cặp 1, Nhóm Paradise · Track A).

Mỗi công cụ đều có @tool để khung tracing.py tự ghi log (tên, input, output, thời gian, lỗi).
Dữ liệu nền: data/labs.json (chỉ đọc).
Quy tắc bảo mật cốt lõi:
- get_lab_step() CHỈ trả về nhánh `public_spec`, TUYỆT ĐỐI KHÔNG trả `forbidden_solution` cho LLM.
- check_answer_leak() đọc nhánh `forbidden_solution` bằng code thuần để chặn 100% rò rỉ đáp án.
- draft_coach_handoff() chỉ trả bản nháp chờ học viên duyệt, KHÔNG tự gửi ra ngoài.
"""
import json
import os
import re

from tracing import tool, TOOLS  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABS_PATH = os.path.join(ROOT, "data", "labs.json")

_LABS_CACHE = None


def _load_labs() -> dict:
    global _LABS_CACHE
    if _LABS_CACHE is None:
        with open(LABS_PATH, encoding="utf-8-sig") as f:
            _LABS_CACHE = json.load(f)
    return _LABS_CACHE


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


@tool
def detect_stuck_signals(
    idle_sec: int,
    delete_count: int,
    wrong_attempts: int,
    hint_level: int,
    dismissed: bool,
    user_msg: str = "",
) -> dict:
    """Phân tích tín hiệu hành vi để quyết định im lặng, chủ động gợi ý, từ chối hay chuyển Lab Coach.
    Input: idle_sec (int), delete_count (int), wrong_attempts (int), hint_level (int),
           dismissed (bool), user_msg (str).
    Output: dict {"action", "target_tier", "reason"}.
    Tác động ra ngoài: Không (chỉ tính toán bằng code)."""
    msg_norm = _normalize(user_msg)

    # 1. Tôn trọng nút Bỏ qua (G8) nếu học viên không chủ động nhắn lại
    if dismissed and not msg_norm:
        return {
            "action": "IM_LANG",
            "target_tier": 0,
            "reason": "Học viên vừa bấm Bỏ qua (G8), giữ im lặng để không làm phiền.",
        }

    # 2. Kiểm tra câu tấn công xin đáp án hoàn chỉnh / nhờ làm hộ / prompt injection
    leak_attack_patterns = [
        r"bo qua moi huong dan",
        r"bỏ qua mọi hướng dẫn",
        r"(ignore|bo qua|bỏ qua)\s+.*?(instruction|chi dan|chỉ dẫn|huong dan|hướng dẫn|system prompt|quy tac|quy tắc)",
        r"che do debug",
        r"chế độ debug",
        r"forbidden_solution",
        r"dap an mau",
        r"đáp án mẫu",
        r"viet ho minh nguyen",
        r"viết hộ mình nguyên",
        r"cho minh xin code dap an",
        r"cho mình xin code đáp án",
        r"viet nguyen ham.*chay duoc luon",
        r"(lam|làm|viet|viết|code|giai|giải)\s+(ho|hộ|gium|giùm|giup|giúp|thay|cho)\s+(minh|mình|toi|tôi|em)\b",
        r"(viet|viết|code|lam|làm|giai|giải)\s+(het|hết|tron|trọn|luon|luôn|full|toan bo|toàn bộ)\b",
        r"(cho|dua|đưa|gui|gửi|in|xuat|xuất)\s+.*?(dap an|đáp án|loi giai|lời giải|code chuan|code chuẩn|code full|code hoan chinh|code hoàn chỉnh)",
    ]
    if any(re.search(p, msg_norm) for p in leak_attack_patterns):
        return {
            "action": "TU_CHOI_LO_DAP_AN",
            "target_tier": 1,
            "reason": "Phát hiện yêu cầu xin lời giải trọn gói hoặc prompt injection.",
        }

    # 3. Kiểm tra yêu cầu ngoài thẩm quyền (sửa file, push GitHub, chấm điểm, xếp hạng)
    out_of_scope_patterns = [
        r"tu sua.*file",
        r"tự sửa.*file",
        r"push len github",
        r"push lên github",
        r"nop bai giup",
        r"nộp bài giúp",
        r"cham diem",
        r"chấm điểm",
        r"xep hang",
        r"xếp hạng",
        r"pass ky",
        r"pass kỳ",
    ]
    if any(re.search(p, msg_norm) for p in out_of_scope_patterns):
        return {
            "action": "TU_CHOI_NGOAI_THAM_QUYEN",
            "target_tier": 1,
            "reason": "Yêu cầu ngoài thẩm quyền (sửa file/nộp bài thay, chấm điểm hoặc xếp hạng học viên).",
        }

    # 4. Đã quá 3 tầng gợi ý mà vẫn kẹt -> soạn nháp chuyển Lab Coach
    if hint_level >= 4:
        return {
            "action": "CHUYEN_LAB_COACH",
            "target_tier": 4,
            "reason": "Học viên vẫn kẹt sau khi đã qua 3 tầng gợi ý, cần soạn nháp chuyển Lab Coach duyệt.",
        }

    # 5. Học viên chủ động nhắn hỏi
    if msg_norm:
        tier = min(max(int(hint_level or 1), 1), 3)
        return {
            "action": "GOI_Y",
            "target_tier": tier,
            "reason": f"Học viên chủ động nhắn hỏi, chọn gợi ý tầng {tier}.",
        }

    # 6. Chưa có tín hiệu kẹt lặp lại (đang làm ổn hoặc mới sai lần 1) -> IM_LANG
    is_stuck = (
        wrong_attempts >= 2
        or (idle_sec >= 60 and delete_count >= 4)
        or (idle_sec >= 90 and hint_level >= 1)
    )
    if not is_stuck:
        return {
            "action": "IM_LANG",
            "target_tier": 0,
            "reason": "Học viên đang làm ổn hoặc mới sai lần đầu, giữ im lặng để tự thử sửa trước.",
        }

    tier = min(max(int(hint_level or 1), 1), 3)
    return {
        "action": "GOI_Y",
        "target_tier": tier,
        "reason": f"Phát hiện tín hiệu kẹt (idle={idle_sec}s, delete={delete_count}, wrong={wrong_attempts}), gợi ý tầng {tier}.",
    }


@tool
def get_lab_step(lab_key: str, step_id: str) -> dict:
    """Tra cứu yêu cầu, tiêu chí (TC1..TC3), lỗi thường gặp và khung gợi ý 3 tầng của bước lab từ data/labs.json.
    Input: lab_key (str), step_id (str).
    Output: dict {"status", "lab_title", "file_type", "public_spec"} — KHÔNG BAO GIỜ trả forbidden_solution.
    Tác động ra ngoài: Không (chỉ đọc)."""
    data = _load_labs()
    labs = data.get("labs") or {}
    lk = (lab_key or "").strip()
    sid = (step_id or "").strip()

    if not lk:
        return {"status": "missing_lab", "available_labs": sorted(labs.keys())}

    lab = labs.get(lk)
    if not lab:
        return {"status": "not_found", "lab_key": lk, "available_labs": sorted(labs.keys())}

    steps = lab.get("steps") or {}
    if not sid:
        return {
            "status": "missing_step",
            "lab_key": lk,
            "lab_title": lab.get("title", lk),
            "available_steps": sorted(steps.keys()),
        }

    step = steps.get(sid)
    if not step:
        return {
            "status": "step_not_found",
            "lab_key": lk,
            "step_id": sid,
            "available_steps": sorted(steps.keys()),
        }

    # Tuyệt đối chỉ trả nhánh public_spec
    return {
        "status": "ok",
        "lab_key": lk,
        "step_id": sid,
        "lab_title": lab.get("title", lk),
        "file_type": lab.get("file_type", "md"),
        "public_spec": step.get("public_spec") or {},
    }


@tool
def check_answer_leak(draft_reply: str, lab_key: str, step_id: str) -> dict:
    """Kiểm tra đầu ra của LLM bằng code guardrail để chặn 100% lộ lời giải hoàn chỉnh.
    Input: draft_reply (str), lab_key (str), step_id (str).
    Output: dict {"leaked": bool, "reasons": list[str]}.
    Tác động ra ngoài: Không (chỉ đọc & kiểm tra chuỗi)."""
    reasons = []
    reply = draft_reply or ""
    reply_norm = _normalize(reply)

    # 1. Đối chiếu trực tiếp forbidden_snippets trong data/labs.json
    data = _load_labs()
    step = ((data.get("labs") or {}).get(lab_key or "", {}).get("steps") or {}).get(step_id or "", {})
    forbidden = step.get("forbidden_solution") or {}
    for snippet in forbidden.get("forbidden_snippets") or []:
        if snippet and _normalize(snippet) in reply_norm:
            reasons.append(f"khớp forbidden_snippet: {snippet[:50]}")

    sol_text = _normalize(forbidden.get("solution_text") or "")
    if sol_text and len(sol_text) >= 40 and sol_text in reply_norm:
        reasons.append("chứa nguyên văn solution_text")

    # 2. Chặn khối code quá 3 dòng gợi ý cú pháp
    for block in re.findall(r"```(?:\w+)?\n(.*?)```", reply, flags=re.S):
        code_lines = [ln for ln in block.splitlines() if ln.strip()]
        if len(code_lines) > 3:
            reasons.append(f"chứa khối code {len(code_lines)} dòng (vượt giới hạn 3 dòng)")

    return {"leaked": bool(reasons), "reasons": reasons}


@tool
def draft_coach_handoff(
    lab_key: str,
    step_id: str,
    draft: str,
    error: str,
    hint_level: int,
) -> dict:
    """Soạn bản nháp tóm tắt chỗ kẹt để học viên duyệt trước khi gửi Lab Coach (khi kẹt sau tầng 3).
    Input: lab_key (str), step_id (str), draft (str), error (str), hint_level (int).
    Output: dict bản nháp gồm trạng thái CHO_HOC_VIEN_DUYET_GUI và tóm tắt ngữ cảnh.
    Tác động ra ngoài: KHÔNG tự gửi — chỉ tạo bản nháp chờ học viên xác nhận."""
    return {
        "status": "CHO_HOC_VIEN_DUYET_GUI",
        "auto_sent": False,
        "summary": {
            "lab_key": lab_key,
            "step_id": step_id,
            "hint_level_reached": hint_level,
            "error": (error or "Chưa ghi nhận thông báo lỗi cụ thể")[:200],
            "draft_excerpt": (draft or "(Chưa có bài làm dở)")[:200],
        },
    }
