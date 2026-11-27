# Data card — dữ liệu bản chạy thử & bằng chứng (Nhóm Paradise · Track A)

> Người phụ trách: **Trần Mạnh Hùng** (Cặp 2) · Phiên bản CP2 (`27/11/2026`).
> Không commit nguyên file dữ liệu BTC cấp (`data/preclass/*.csv`) và không chứa bất kỳ thông tin cá nhân thật (PII) nào.

---

## Dataset 1 · Nhật ký hành vi trang Pre-class (`data/preclass/` — BTC cấp)

| | |
|---|---|
| Dùng để làm gì | Đào bằng chứng pain (R1) · chọn Top bài mini lab bị skip cao nhất để dựng Dataset 3 · tạo các câu thử nguồn `data_that` trong `eval/benchmark.csv` |
| Từ đâu | Data BTC cấp trong repo đề (`data/preclass/`), đã ẩn danh toàn bộ mã (`L0001…`, `C00001…`) |
| Xử lý những bước gì | Chạy script `evidence/count.py` lọc theo `type` (`lab_opened`, `lab_completed`, `chat_sent`, `agent_message_shown`, `text_deleted`, `typing_paused`, `text_submitted`) và `answers.csv` (`nguon = thuc_hanh`); chọn đúng mẫu số 436 HV hoạt động (không chia 721 tài khoản). Repo nộp bài chỉ giữ số tổng hợp + 7 ví dụ ẩn danh trong `evidence/data-mining.md` |
| Số dòng / số đoạn | 721 tài khoản (`learners.csv`) · 436 HV hoạt động · 107.709 sự kiện (`events.csv`) · 3.776 dòng `answers.csv` · 1.260 dòng `chat.csv` |
| Phiên bản / ngày lấy | 05/11/2026 → 25/11/2026 (Day01 → Day13), lấy từ bộ đề ngày 27/11/2026 |
| Nhãn | **thật** (đã ẩn danh) |
| Giới hạn | Không chứa nội dung chữ câu hỏi/bài làm của học viên; log gõ chữ (`text_submitted`) mới ghi nhận cho khung chat/thảo luận, chưa ghi riêng cho ô nhập bài mini lab |

---

## Dataset 2 · Khảo sát trải nghiệm làm Mini Lab & Lab L3 (`evidence/survey/results.csv`)

| | |
|---|---|
| Dùng để làm gì | Nguồn bằng chứng thứ hai kiểm chéo với Dataset 1 (R1) · cung cấp tần suất & thời gian kẹt cho Impact (R2) và Persona chi phí (R6) · nguồn sinh câu thử `nguoi_dung` trong `eval/benchmark.csv` |
| Từ đâu | Google Form nhóm tự phát cho học viên lớp L3A và Lab Coach ngoài nhóm chiều 27/11/2026 |
| Xử lý những bước gì | Không thu tên, email, SĐT, mã học viên ngay từ đầu; tách riêng mẫu số 19 Học viên L3A và 1 Lab Coach khi tính %; lưu nguyên log ẩn danh tại `evidence/survey/results.csv` và tổng hợp tại `evidence/survey/summary.md` |
| Số dòng / số đoạn | 20 phản hồi (19 Học viên L3A + 1 TA/Lab Coach/Giảng viên) |
| Phiên bản / ngày lấy | 27/11/2026 · 17:16 → 18:24 |
| Nhãn | **thật** (ẩn danh) |
| Giới hạn | Tập trung chủ yếu ở lớp L3A; mẫu còn nhỏ để suy rộng toàn khoá >1.000 HV (dùng để kiểm chéo nguyên nhân *"vì sao"* bên cạnh data hành vi thật 436 HV) |

---

## Dataset 3 · Kho đề & tiêu chí Mini Lab / Lab mẫu (`data/labs.json` — dùng chạy thử bản prototype)

| | |
|---|---|
| Dùng để làm gì | Nguồn dữ liệu nền cho công cụ `get_lab_step` (đề + tiêu chí `TC1..TC3` + lỗi thường gặp + khung gợi ý 3 tầng) và `check_answer_leak` (đối chiếu `forbidden_solution` bằng code guardrail) |
| Từ đâu | Nhóm tự biên soạn (`synthetic`) dựa trên đúng mã tên các bài mini lab có tỷ lệ skip cao nhất trong `evidence/data-mining.md` (`d02-lab-hoi-dong-gate`, `d04-lab-thu-system-prompt`, `d08-lab-crash-test`, `d06-lab-ba-ban-chinh-sach`, `d03-lab-can-agentic-fit`) và các lỗi `.py` / `.md` thực tế học viên phản ánh trong khảo sát. **Không chép nguyên tài liệu khoá.** |
| Xử lý những bước gì | Chuẩn hoá cấu trúc JSON gồm 2 nhánh tách biệt: `public_spec` (chỉ đọc cho LLM) và `forbidden_solution` (chỉ đọc cho code guardrail `check_answer_leak`, không bao giờ đưa vào prompt sinh gợi ý) |
| Số dòng / số đoạn | 5 bài lab · 8 bước thực hành (4 bước dạng `.md`, 4 bước dạng `.py`) |
| Phiên bản / ngày lấy | `1.0-cp2` · 27/11/2026 |
| Nhãn | **`synthetic`** *(chỉ dùng chạy thử và eval, KHÔNG dùng làm bằng chứng pain)* |
| Giới hạn | Mới phủ 5 bài lab tiêu biểu (đủ cho lát cắt demo và bộ 20–30 câu thử), chưa phủ toàn bộ 30 bài mini lab của khoá |

**Kiểm tay data `synthetic`:** Cả 5 bài / 8 bước trong `data/labs.json` do Trần Mạnh Hùng biên soạn trực tiếp (không sinh tự động ngẫu nhiên), đã rà tay đủ tiêu chí `TC1..TC3` và đối chiếu để `hint_ladder` không chứa đoạn nào trùng với `forbidden_snippets`.
