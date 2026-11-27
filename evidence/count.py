"""Script đào dữ liệu hành vi Mini Lab & can thiệp AI trên bộ data/preclass/.

Chạy:
    python evidence/count.py --data-dir ../data/preclass
(Mặc định tự tìm thư mục data/preclass từ gốc bộ đề.)

Chỉ dùng thư viện chuẩn Python — người chấm chạy lại sẽ ra đúng cùng con số.
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def find_data_dir(cli_dir: str | None) -> str:
    if cli_dir and os.path.isdir(cli_dir):
        return cli_dir
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "..", "..", "data", "preclass"),
        os.path.join(here, "..", "data", "preclass"),
        os.path.join(os.getcwd(), "data", "preclass"),
    ]
    for p in candidates:
        if os.path.isdir(p) and os.path.exists(os.path.join(p, "events.csv")):
            return os.path.abspath(p)
    sys.exit("Không tìm thấy thư mục data/preclass. Truyền thêm --data-dir <đường dẫn>.")


def read_csv(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def parse_json(raw: str) -> dict:
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except ValueError:
        return {}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=None, help="Đường dẫn tới thư mục data/preclass")
    args = ap.parse_args()
    data_dir = find_data_dir(args.data_dir)

    learners = read_csv(os.path.join(data_dir, "learners.csv"))
    events = read_csv(os.path.join(data_dir, "events.csv"))
    answers = read_csv(os.path.join(data_dir, "answers.csv"))
    chats = read_csv(os.path.join(data_dir, "chat.csv"))

    active_hv = {e["hv"] for e in events if e.get("hv")}
    print(f"=== TỔNG QUAN ({data_dir}) ===")
    print(f"Tổng tài khoản learners.csv: {len(learners)}")
    print(f"Học viên có hoạt động (events.csv): {len(active_hv)}/{len(learners)} ({len(active_hv)/len(learners)*100:.1f}%)")
    print(f"Tổng dòng events.csv: {len(events)} · answers.csv: {len(answers)} · chat.csv: {len(chats)}")
    print()

    # 1. Mini Lab: lab_opened vs lab_completed & skipped
    lab_opened = [e for e in events if e["type"] == "lab_opened"]
    lab_completed = [e for e in events if e["type"] == "lab_completed"]
    hv_lab_open = {e["hv"] for e in lab_opened}
    hv_lab_comp = {e["hv"] for e in lab_completed}

    skipped_events = []
    completed_not_skipped = []
    skip_step_dist = Counter()
    lab_skip_by_key = Counter()
    lab_total_by_key = Counter()
    for e in lab_completed:
        d = parse_json(e["data"])
        lk = d.get("lab_key", "unknown")
        lab_total_by_key[lk] += 1
        if d.get("skipped") is True:
            skipped_events.append((e, d))
            skip_step_dist[(d.get("steps_done"), d.get("steps"))] += 1
            lab_skip_by_key[lk] += 1
        else:
            completed_not_skipped.append((e, d))

    hv_skipped = {e["hv"] for e, _ in skipped_events}
    skip_early_0_1 = sum(1 for _, d in skipped_events if (d.get("steps_done") or 0) <= 1)
    skip_step_0 = sum(1 for _, d in skipped_events if (d.get("steps_done") or 0) == 0)

    print("=== 1. HÀNH VI LÀM MINI LAB (events.csv) ===")
    print(f"lab_opened: {len(lab_opened)} lượt ({len(hv_lab_open)}/{len(active_hv)} HV hoạt động = {len(hv_lab_open)/len(active_hv)*100:.1f}%)")
    print(f"lab_completed: {len(lab_completed)} lượt ({len(hv_lab_comp)} HV)")
    uncompleted = len(lab_opened) - len(lab_completed)
    print(f"Chênh lệch mở nhưng chưa có lab_completed: {uncompleted}/{len(lab_opened)} ({uncompleted/len(lab_opened)*100:.1f}%)")
    print(f"Bấm bỏ qua (skipped=true) trong lab_completed: {len(skipped_events)}/{len(lab_completed)} ({len(skipped_events)/len(lab_completed)*100:.1f}%) — trên {len(hv_skipped)}/{len(hv_lab_comp)} HV ({len(hv_skipped)/len(hv_lab_comp)*100:.1f}%)")
    print(f"  - Skip ngay khi steps_done = 0: {skip_step_0}/{len(skipped_events)} ({skip_step_0/len(skipped_events)*100:.1f}%)")
    print(f"  - Skip sớm ở bước 0–1 (steps_done <= 1): {skip_early_0_1}/{len(skipped_events)} ({skip_early_0_1/len(skipped_events)*100:.1f}%)")
    print(f"  - Phân bố (steps_done, steps) khi skip: {dict(skip_step_dist.most_common())}")
    print("  - Top 5 bài lab bị skip nhiều nhất:")
    for lk, cnt in lab_skip_by_key.most_common(5):
        tot = lab_total_by_key[lk]
        print(f"      {lk}: {cnt}/{tot} ({cnt/tot*100:.1f}%)")
    print()

    # 2. Chủ động hỏi AI khi làm lab (chat_sent có lab_key)
    chat_sent = [e for e in events if e["type"] == "chat_sent"]
    lab_chats = [(e, parse_json(e["data"])) for e in chat_sent if parse_json(e["data"]).get("lab_key")]
    hv_lab_chats = {e["hv"] for e, _ in lab_chats}
    print("=== 2. CHỦ ĐỘNG HỎI AI KHI LÀM LAB (chat_sent) ===")
    print(f"chat_sent có lab_key: {len(lab_chats)}/{len(chat_sent)} lượt ({len(lab_chats)/len(chat_sent)*100:.1f}%), bởi {len(hv_lab_chats)} HV")
    print(f"Tỷ lệ lượt hỏi lab trên tổng lượt mở lab: {len(lab_chats)}/{len(lab_opened)} ({len(lab_chats)/len(lab_opened)*100:.1f}%)")
    print()

    # 3. Thực hành trong answers.csv
    th = [a for a in answers if a["nguon"] == "thuc_hanh"]
    th_false = [a for a in th if a["was_correct"] == "False"]
    th_retry = [a for a in th if int(a["lan_thu"] or 0) > 1]
    print("=== 3. BÀI NỘP THỰC HÀNH (answers.csv, nguon=thuc_hanh) ===")
    print(f"Tổng dòng thuc_hanh: {len(th)} · Sai (was_correct=False): {len(th_false)}/{len(th)} ({len(th_false)/len(th)*100:.1f}%) · Làm lại (lan_thu>1): {len(th_retry)}/{len(th)} ({len(th_retry)/len(th)*100:.1f}%)")
    print()

    # 4. Tín hiệu hành vi khi gõ (text_deleted, typing_paused, text_submitted)
    ev_types = Counter(e["type"] for e in events)
    typing_paused = [(e, parse_json(e["data"])) for e in events if e["type"] == "typing_paused"]
    text_submitted = [(e, parse_json(e["data"])) for e in events if e["type"] == "text_submitted"]
    sub_fields = Counter(d.get("field") for _, d in text_submitted)
    sub_with_del = sum(1 for _, d in text_submitted if (d.get("delete_count") or 0) >= 3)
    sub_with_paste = sum(1 for _, d in text_submitted if (d.get("paste_count") or 0) >= 1)
    pause_ms = [d.get("pause_ms", 0) for _, d in typing_paused if isinstance(d.get("pause_ms"), (int, float))]
    avg_pause = sum(pause_ms) / len(pause_ms) / 1000 if pause_ms else 0

    print("=== 4. TÍN HIỆU HÀNH VI KHI GÕ BÀI (events.csv) ===")
    print(f"text_deleted: {ev_types['text_deleted']} lượt · typing_paused: {ev_types['typing_paused']} lượt (trung bình dừng {avg_pause:.1f}s)")
    print(f"text_submitted: {len(text_submitted)} lượt · fields: {dict(sub_fields)}")
    print(f"  - Có delete_count >= 3: {sub_with_del}/{len(text_submitted)} ({sub_with_del/len(text_submitted)*100:.1f}%)")
    print(f"  - Có paste_count >= 1: {sub_with_paste}/{len(text_submitted)} ({sub_with_paste/len(text_submitted)*100:.1f}%)")
    print()

    # 5. Can thiệp tự động của AI vs tỷ lệ học viên phản hồi
    shown = [e for e in events if e["type"] == "agent_message_shown"]
    discussion_replies = [c for c in chats if c["channel"] == "video_discussion_reply"]
    with_interv = [c for c in chats if c.get("intervention_id")]
    print("=== 5. CAN THIỆP TỰ ĐỘNG (agent_message_shown) VS PHẢN HỒI ===")
    print(f"agent_message_shown: {len(shown)} lượt")
    print(f"chat.csv channel=video_discussion_reply: {len(discussion_replies)}/{len(shown)} ({len(discussion_replies)/len(shown)*100:.2f}%)")
    print(f"chat.csv có intervention_id (trả lời trực tiếp lượt AI xen vào): {len(with_interv)}/{len(shown)} ({len(with_interv)/len(shown)*100:.2f}%)")
    print()

    # 6. Trích 6 ví dụ cụ thể (đã ẩn danh hoàn toàn theo mã của BTC)
    print("=== 6. VÍ DỤ CỤ THỂ (ĐÃ ẨN DANH) ===")
    print("[Skip ngay bước 0/1]")
    for e, d in [x for x in skipped_events if x[1].get("steps_done") == 0][:2]:
        print(f"  hv={e['hv']} | lesson={e['lesson_id']} | time={e['occurred_at']} | data={e['data']}")
    print("[Skip sau khi làm dở bước 1/2]")
    for e, d in [x for x in skipped_events if x[1].get("steps_done") == 1 and x[1].get("steps") == 2][:2]:
        print(f"  hv={e['hv']} | lesson={e['lesson_id']} | time={e['occurred_at']} | data={e['data']}")
    print("[Chủ động hỏi AI lúc làm lab (hiếm)]")
    for e, d in lab_chats[:1]:
        print(f"  hv={e['hv']} | ref={e['ref_id']} | time={e['occurred_at']} | data={e['data']}")
    print("[Tín hiệu kẹt khi gõ: dừng lâu / xoá sửa nhiều]")
    long_pauses = sorted(typing_paused, key=lambda x: x[1].get("pause_ms", 0), reverse=True)
    for e, d in long_pauses[:1]:
        print(f"  hv={e['hv']} | lesson={e['lesson_id']} | time={e['occurred_at']} | data={e['data']}")
    heavy_edit = sorted(text_submitted, key=lambda x: x[1].get("delete_count", 0), reverse=True)
    for e, d in heavy_edit[:1]:
        print(f"  hv={e['hv']} | lesson={e['lesson_id']} | time={e['occurred_at']} | data={e['data']}")


if __name__ == "__main__":
    main()
