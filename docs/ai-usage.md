# Khai báo dùng AI — Nhóm Paradise (L3A · Track A)

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Bảng dưới ghi chi tiết phần việc có dùng AI và phần thành viên trực tiếp kiểm chứng/chỉnh sửa.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử (`codebase/tools.py`, `codebase/agent.py`, `codebase/ai.py`) | Cursor / Gemini / ChatGPT | Hỗ trợ dựng khung 4 hàm tool (`detect_stuck_signals`, `get_lab_step`, `check_answer_leak`, `draft_coach_handoff`), luồng rẽ nhánh 5 bước và hàm gọi API bằng thư viện chuẩn | Rà từng nhánh điều kiện, tách cứng `public_spec` khỏi `forbidden_solution`, thêm regex chặn prompt injection & giới hạn khối code ≤3 dòng, chạy kiểm chứng qua `run.py eval` | Phạm Hữu Đức, Nguyễn Hoàng Anh |
| Prompt / thiết kế lời gọi mô hình (`SYSTEM` & `user_prompt` trong `agent.py`) | Gemini / ChatGPT | Gợi ý cấu trúc 5 quy tắc cứng và cách tách khối `[DỮ LIỆU HỌC VIÊN]` chống prompt injection | Chỉnh lại câu chữ bám đúng 4 metric (`metric_spec.yaml`) và nhãn đầu ra (`GOI_Y_TANG_1..3`, `TU_CHOI_*`), test trực tiếp trên 20 câu thật ở `eval/run-1.csv` | Nguyễn Hoàng Anh, Phạm Hữu Đức |
| Đào data (`evidence/count.py`, `evidence/data-mining.md`) | Gemini / ChatGPT | Hỗ trợ viết script Python chuẩn hoá đọc `events.csv`, `answers.csv`, `chat.csv` | Tự viết trước cách đếm & mẫu số (436 HV hoạt động, 453 `lab_completed`); kiểm tay 7 dòng sự kiện ẩn danh trực tiếp từ CSV gốc, khớp 7/7 | Nguyễn Hoàng Anh |
| Rà câu hỏi phỏng vấn / khảo sát (`evidence/interviews/`, `evidence/survey/questions.md`) | ChatGPT / Gemini | Chỉ rà câu dẫn dắt theo quy tắc Mom Test | Nhóm tự điền câu hỏi, tự thu thập 20 phản hồi khảo sát thật ngoài nhóm và tự phỏng vấn trực tiếp người dùng thật | Trần Mạnh Hùng, Hồ Anh Dũng |
| Viết câu thử (`eval/benchmark.csv`) & định nghĩa metric (`eval/metric_spec.yaml`) | ChatGPT / Gemini | Hỗ trợ rà định dạng CSV/YAML, kiểm tra trùng lặp và tính nhất quán với `data/labs.json` | 13/20 câu gắn nguồn thật (`nguoi_dung`, `data_that`); 7 câu tự viết/tấn công đều ghi rõ `source`; kiểm bằng `python run.py check` 0 cảnh báo | Trần Mạnh Hùng, Hồ Anh Dũng |
| Sinh data `synthetic` (`data/labs.json`) | ChatGPT / Gemini | Gợi ý khung 5 bài lab / 8 bước mô phỏng cấu trúc Mini Lab AI20K | Kiểm tay toàn bộ 8 bước (tiêu chí `TC1..TC3`, `hint_ladder` 3 tầng và `forbidden_snippets`), đối chiếu khớp 100% với `eval/benchmark.csv` và ghi rõ nhãn `synthetic` trong `data/DATA_CARD.md` | Trần Mạnh Hùng, Phạm Hữu Đức |
| Chấm cột `pass` bằng LLM (nếu có) | Không dùng LLM chấm tự động | Không sử dụng — nhóm chấm tay độc lập | Chấm tay thủ công và chấm chéo 5 output độc lập giữa 2 thành viên theo `eval/metric_spec.yaml` | Hồ Anh Dũng, Trần Mạnh Hùng |
| Slide, văn bản (`spec.md`, `cost/personas.yaml`, `slides/outline.md`) | Gemini / ChatGPT | Hỗ trợ rà cấu trúc markdown, sơ đồ Mermaid và đối chiếu số liệu giữa các file | Tự chốt lát cắt, bảng Impact, chuẩn "đạt" trước 19:30 CP2 và kiểm tra mọi con số đều truy ngược về nguồn thật | Cả nhóm (4 thành viên) |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
