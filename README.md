# Paradise (L3A · Track A) — Trợ lý chủ động gỡ kẹt Mini Lab theo từng bước

**Thành viên, lớp, track:** xem [TEAMS.md](TEAMS.md).  
**Lát cắt 1 câu:** *Một học viên L3 đang làm dở một bước mini lab · hệ thống ghi nhận bài làm dở kèm tín hiệu hành vi (dừng gõ lâu, xoá sửa nhiều lần, nộp sai liên tiếp) · AI kết hợp code kiểm tín hiệu và tra yêu cầu bước lab để quyết định im lặng khi học viên đang làm ổn hay chủ động bật đúng 1 gợi ý định hướng đúng chỗ vướng theo cấp độ (tối đa 3 tầng, từ chối lộ lời giải trọn gói) · học viên tự gỡ được khúc mắc và hoàn thành bước lab mà không bị làm phiền hay bấm bỏ qua.*

---

## Chạy bản chạy thử trong 3 phút

Bộ khung chỉ dùng **thư viện chuẩn của Python 3.10+** — **không cần `pip install`**.

1. Tạo file `.env` từ `.env.example` và điền `MODEL_PROVIDER`, `MODEL_NAME`, `API_KEY` (không commit `.env`):
   ```powershell
   copy .env.example .env
   ```
2. Chạy các lệnh chính từ thư mục gốc repo:

| Lệnh | Mục đích |
|---|---|
| `python run.py` | Mở giao diện **Web Side-Panel** tại `http://127.0.0.1:8765` (dùng trực tiếp trong VS Code Simple Browser hoặc trình duyệt, tự theo dõi file lưu `Ctrl+S` trong `lab_workspace/`) |
| `python run.py --cli` | Chạy bản chạy thử chế độ dòng lệnh (nhập đầu vào → `codebase/agent.py` → in kết quả & token) |
| `python run.py check` | Kiểm `eval/benchmark.csv`, `eval/metric_spec.yaml` và `TEAMS.md` |
| `python run.py eval --try 5` | Thử nối model thật trên 5 câu đầu (`B01–B03` im lặng, `B04–B05` gọi model) |
| `python run.py eval` | Chạy trọn bộ 20 câu → `eval/run-N.csv` + `traces/run-N.jsonl` |
| `python run.py score eval/run-1.csv` | Tính % đạt sau khi điền cột `pass` (`1`/`0`) |
| `python run.py simulate --try` | Thử mô phỏng chi phí 10 phiên |
| `python run.py simulate --rate-from eval/run-2.csv` | Mô phỏng chi phí ≥50 phiên → `cost/simulate-N.csv` + bảng tóm tắt |
| `python evidence/count.py` | Chạy lại script đào số liệu hành vi từ `data/preclass/` *(nếu có bản local)* |

*(Nếu dùng gói miễn phí bị giới hạn lượt/phút, thêm `--wait 4` sau `eval` hoặc `simulate`.)*

---

## Phần nào thật, phần nào giả

| Thành phần | Thật / Giả | Ghi chú |
|---|---|---|
| Lời gọi AI ở quyết định trung tâm (`codebase/ai.py`) | **Thật** (từ CP3) | Gọi API trực tiếp qua `urllib`, đo token thật từ `usage` |
| Bộ lọc tín hiệu & chống lộ đáp án (`codebase/tools.py`) | **Thật** (code thuần) | `detect_stuck_signals`, `get_lab_step`, `check_answer_leak`, `draft_coach_handoff` |
| Kho bài lab mẫu (`data/labs.json`) | **Giả lập (`synthetic`)** | 5 bài / 8 bước viết mới mô phỏng cấu trúc mini lab AI20K, không nối thẳng vào hệ thống pre-class thật |
| Tín hiệu hành vi đầu vào (`idle_sec`, `delete_count`…) | **Giả lập qua chuỗi input** | Mô phỏng sự kiện DOM trên trình duyệt để chạy đánh giá và mô phỏng chi phí tái lập được |

## Dùng AI vào việc gì

Nhóm dùng công cụ AI hỗ trợ viết script kiểm đếm dữ liệu (`evidence/count.py`), dựng khung mã nguồn `codebase/`, rà soát tính nhất quán giữa `spec.md`, `eval/benchmark.csv` và `eval/metric_spec.yaml`. Mọi quyết định chọn lát cắt, ngưỡng chuẩn "đạt", phỏng vấn/khảo sát người dùng thật và kiểm chứng số liệu đều do 4 thành viên trực tiếp thực hiện và kiểm tra tay. Chi tiết xem [docs/ai-usage.md](docs/ai-usage.md).

---

## Bảy hạng mục bắt buộc — nằm ở file nào

| # | Hạng mục | File |
|---|---|---|
| 1 | Bằng chứng pain | [`evidence/summary.md`](evidence/summary.md) (`data-mining.md`, `survey/`, `interviews/`) |
| 2 | Impact có số | [`spec.md`](spec.md) §2 |
| 3 | Thiết kế giải pháp | [`spec.md`](spec.md) §4 |
| 4 | Bản chạy thử làm trọn lát cắt | [`codebase/`](codebase/) (`agent.py`, `tools.py`, `ai.py`) |
| 5 | Định nghĩa "tốt" + bộ câu thử | [`data/DATA_CARD.md`](data/DATA_CARD.md) · [`eval/`](eval/) (`benchmark.csv`, `metric_spec.yaml`, `README.md`, `report.md`) |
| 6 | Mô phỏng chi phí khi dùng thật | [`cost/`](cost/) (`personas.yaml`, `cost-estimate.md`, `simulate-N.csv`) |
| 7 | Slide + demo + video dự phòng | `demo-slides.pdf` / [`slides/outline.md`](slides/outline.md) |
| + | *Bonus:* người dùng thử | [`validation/log.md`](validation/log.md) |
