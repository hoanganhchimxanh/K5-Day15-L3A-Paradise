# Đào data — cách đếm và kết quả

> Người phụ trách: **Nguyễn Hoàng Anh** (Cặp 1) · Nguồn dữ liệu: bộ `data/preclass/` do BTC cấp (05/11/2026 → 25/11/2026, Day01 → Day13, đã ẩn danh).
> Script chạy lại để kiểm chứng: [`evidence/count.py`](count.py) (`python evidence/count.py --data-dir ../data/preclass`).
> Không commit nguyên file CSV dữ liệu gốc; file này chỉ chứa số liệu tổng hợp và 7 dòng trích ẩn danh làm ví dụ.

## 1. Cách đếm — viết TRƯỚC khi chạy

- **Data dùng:** `data/preclass/learners.csv` (721 dòng), `events.csv` (107.709 dòng), `answers.csv` (3.776 dòng), `chat.csv` (1.260 dòng), ghi từ **05/11/2026 đến 25/11/2026** (Day01 → Day13).
- **Đếm gì · lọc thế nào:**
  1. **Mở và hoàn thành mini lab:** lọc `events.csv` theo `type = lab_opened` và `type = lab_completed`; đọc trường JSON `data.skipped`, `data.steps_done`, `data.steps`, `data.lab_key`.
  2. **Chủ động hỏi AI khi làm lab:** lọc `events.csv` theo `type = chat_sent` có `data.lab_key` không rỗng.
  3. **Bài nộp thực hành và tỷ lệ làm lại:** lọc `answers.csv` theo `nguon = thuc_hanh`, đếm `was_correct = False` và `lan_thu > 1`.
  4. **Tín hiệu hành vi khi gõ bài:** lọc `events.csv` theo `text_deleted`, `typing_paused` (`pause_ms`), `text_submitted` (`delete_count >= 3`, `paste_count >= 1`).
  5. **Hiệu quả can thiệp tự động (xen vào dày đặc):** đối chiếu `events.csv` (`type = agent_message_shown`) với số phản hồi trong `chat.csv` (`intervention_id` không rỗng và `channel = video_discussion_reply`).
- **Mẫu số dùng cho từng chỉ số (tránh lỗi sai mẫu số):**
  - Tỷ lệ học viên mở lab: mẫu số = **436 học viên có hoạt động** trong `events.csv` (không chia cho 721 tài khoản tạo).
  - Tỷ lệ bỏ qua (`skipped = true`): mẫu số = **453 lượt `lab_completed`** (và trên **123 học viên** có ít nhất 1 `lab_completed`).
  - Tỷ lệ skip sớm ở bước `0–1`: mẫu số = **102 lượt bị skip**.
  - Tỷ lệ chủ động hỏi lab: mẫu số = **1.260 lượt `chat_sent`** (và đối chiếu trên **602 lượt `lab_opened`**).
  - Tỷ lệ phản hồi can thiệp tự động: mẫu số = **13.975 lượt `agent_message_shown`**.
- **Script:** `python evidence/count.py --data-dir ../data/preclass` (chỉ dùng thư viện chuẩn Python).

## 2. Đọc trước, đếm sau

Đã đọc `data/preclass/README.md`, `column_dictionary.csv`, `event_types.csv` và kiểm tra mẫu các dòng JSON đầu tiên trong `events.csv`. Các kiểu hành vi quan sát được trước khi tổng hợp:
- Nhiều học viên mở mini lab nhưng bỏ dở hoặc bấm `skipped = true` ngay khi `steps_done = 0` hoặc `1` (đặc biệt ở các bài lab yêu cầu tư duy nhiều bước như `d02-lab-hoi-dong-gate`, `d08-lab-crash-test`, `d06-lab-ba-ban-chinh-sach`).
- Dù trang pre-class có khung chat với trợ giảng AI, rất hiếm lượt `chat_sent` gắn với ngữ cảnh `lab_key` / `lab_step_id`.
- Hệ thống hiện tại hiển thị tin nhắn tự động của AI (`agent_message_shown`) với tần suất rất lớn, nhưng phần lớn bị học viên lờ đi không phản hồi.
- Hệ thống đã có sẵn các sự kiện đo thao tác gõ (`text_deleted`, `typing_paused`, `text_submitted`), cho thấy tín hiệu xoá sửa và dừng gõ lâu xuất hiện khá phổ biến.

## 3. Kết quả

| Đếm gì | x / N | % | Ghi chú |
|---|---:|---:|---|
| Học viên có hoạt động trên pre-class | 436 / 721 | 60,5% | Mẫu số học viên hoạt động cho các phép đếm dưới |
| Học viên đã mở ít nhất 1 mini lab (`lab_opened`) | 147 / 436 | 33,7% | Tổng cộng **602 lượt** mở mini lab |
| Chênh lệch lượt mở lab nhưng chưa tới `lab_completed` | 149 / 602 | 24,8% | 602 `lab_opened` so với 453 `lab_completed` |
| Lượt `lab_completed` bị bấm bỏ qua (`skipped = true`) | **102 / 453** | **22,5%** | Trên **63 / 123 học viên (51,2%)** có hoàn thành lab |
| Lượt skip ngay từ `steps_done = 0` (chưa xong bước nào) | **74 / 102** | **72,5%** | Phân bố `(steps_done, steps)`: `(0,1)`: 62 · `(0,2)`: 12 |
| Lượt skip sớm ở bước 0–1 (`steps_done <= 1`) | **95 / 102** | **93,1%** | Gần như mọi ca skip đều xảy ra rất sớm |
| Chủ động hỏi AI gắn `lab_key` trên tổng lượt `chat_sent` | **14 / 1.260** | **1,1%** | Chỉ **9 học viên** (tương đương **14 / 602 = 2,3%** lượt mở lab) |
| Bài nộp thực hành sai (`answers.csv`, `nguon = thuc_hanh`) | 23 / 519 | 4,4% | 16 / 519 (3,1%) có `lan_thu > 1` (ít thử sai lại, dễ skip) |
| Phản hồi trực tiếp lượt AI tự xen vào (`intervention_id`) | **144 / 13.975** | **1,03%** | Tổng `video_discussion_reply`: 151 / 13.975 (1,08%) → ~98,9% bị lờ đi |
| Lượt gửi chữ (`text_submitted`) có xoá sửa ≥3 lần | 510 / 806 | 63,3% | `text_deleted`: 1.691 lượt · `typing_paused`: 97 lượt (TB dừng **79,3s**) |
| Lượt gửi chữ (`text_submitted`) có dán chữ (`paste_count >= 1`) | 189 / 806 | 23,4% | Dấu hiệu mang nội dung từ bên ngoài dán vào |

**Top 5 bài mini lab có tỷ lệ bấm Skip cao nhất** (trên tổng lượt `lab_completed` của bài đó):
1. `d02-lab-hoi-dong-gate`: **10 / 17 (58,8%)**
2. `d08-lab-crash-test`: **9 / 19 (47,4%)**
3. `d06-lab-ba-ban-chinh-sach`: **9 / 23 (39,1%)**
4. `d01-lab-ban-la-llm`: **15 / 57 (26,3%)**
5. `d03-lab-can-agentic-fit`: **6 / 31 (19,4%)**

## 4. 7 ví dụ cụ thể (mã đã ẩn danh từ `events.csv`, không đoán ai là ai)

1. **Skip ngay bước 0/2 (`d01-lab-xep-ban-context`):** `hv=L0578` · `2026-11-09T15:13:11Z` · `lesson=program-day01:ai-llm-foundation` · `data={"lab_key": "d01-lab-xep-ban-context", "skipped": true, "steps": 2, "steps_done": 0}`
2. **Skip ngay bước 0/1 (`d04-lab-thu-system-prompt`):** `hv=L0094` · `2026-11-10T05:36:43Z` · `lesson=program-day04:prompt-engineering-tool-calling` · `data={"lab_key": "d04-lab-thu-system-prompt", "skipped": true, "steps": 1, "steps_done": 0}`
3. **Skip sau khi làm dở bước 1/2 (`d01-lab-ban-la-llm`):** `hv=L0287` · `2026-11-05T18:16:40Z` · `lesson=program-day01:ai-llm-foundation` · `data={"lab_key": "d01-lab-ban-la-llm", "skipped": true, "steps": 2, "steps_done": 1}`
4. **Skip sau khi làm dở bước 1/2 (`d01-lab-ban-la-llm`):** `hv=L0665` · `2026-11-05T23:50:22Z` · `lesson=program-day01:ai-llm-foundation` · `data={"lab_key": "d01-lab-ban-la-llm", "skipped": true, "steps": 2, "steps_done": 1}`
5. **Ca hiếm hoi chủ động hỏi AI khi đang làm lab:** `hv=L0342` · `ref=C00462` · `2026-11-10T07:32:01Z` · `data={"agent_id": "teaching_assistant", "ask_count": 0, "channel": "video_question", "coach_state": "lab_chua_nop", "lab_key": "d04-lab-thu-system-prompt", "lab_step_id": "chay-bo-test"}`
6. **Tín hiệu dừng gõ rất lâu (`typing_paused`):** `hv=L0577` · `2026-11-16T07:39:07Z` · `data={"pause_ms": 938865}` (~15,6 phút dừng giữa chừng)
7. **Tín hiệu xoá sửa liên tục khi gõ (`text_submitted`):** `hv=L0638` · `2026-11-09T15:32:33Z` · `data={"delete_count": 376, "field": "video_discussion_reply", "final_length": 267, "longest_pause_ms": 13712, "paste_count": 0, "total_ms": 166596}`

## 5. Giới hạn của data

- **Data chỉ cho biết học viên *làm gì*, không cho biết *vì sao*:** Chưa biết học viên bấm skip vì bài khó/bí bước, vì vội trước giờ học, hay vì đã làm ngoài rồi bấm bỏ qua.
- **Không có nội dung câu chữ học viên viết:** Data đã ẩn nội dung văn bản (chỉ giữ độ dài ký tự), nên không biết chính xác lỗi hay câu hỏi cụ thể từ CSV.
- **Phạm vi log gõ chữ (`text_submitted`):** Hiện tại cột `field` trong `events.csv` mới ghi cho `video_question` (650), `video_discussion_reply` (151), `session_question` (4), `feedback_comment` (1) — chưa có `field` riêng cho ô nhập bài mini lab; số liệu `text_deleted`/`typing_paused` dùng để chứng minh tín hiệu hành vi gõ tồn tại và đo được trên nền tảng, không suy diễn là 100% xảy ra trong mini lab.
- **→ Kiểm lại bằng nguồn thứ hai:** Đối chiếu trực tiếp với **khảo sát ≥20 học viên L3** (`evidence/survey/`) và **phỏng vấn ≥3 học viên L3A ngoài nhóm** (`evidence/interviews/P1.md`–`P3.md`) để xác nhận nguyên nhân skip, hành vi dùng công cụ ngoài, cảm nhận khi gợi ý tự bật lên và thu ≥5 trích dẫn nguyên văn.
