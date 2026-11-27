# Kế hoạch phân công CP3 & CP4 — Nhóm Paradise (L3A · Track A)

> **Quy tắc chung bắt buộc từ sau CP2 (19:30 Thứ Sáu 27/11):**
> - Làm việc trực tiếp trên các file **ở thư mục gốc repo** (`spec.md`, `codebase/`, `eval/`, `cost/`, `evidence/`, `validation/`, `slides/`), không sửa trong `starter-repo/`.
> - **Cấm sửa:** chuẩn "đạt" ở `spec.md` §7, `eval/metric_spec.yaml`, cột `expected` trong `eval/benchmark.csv`, kết quả các file `eval/run-N.csv` đã chạy (chỉ điền `pass`, `ghi_chu`), và không xoá câu thử trượt.
> - **Cấm commit:** `.env`, API key, dữ liệu cá nhân thật, hoặc file CSV gốc trong `data/preclass/`.
> - **Mọi thay đổi sau 19:30 (27/11)** đều ghi 1 dòng vào bảng Changelog trong `spec.md` §10.

---

## Tổng quan mốc thời gian

| Mốc | Hạn chót | Trọng tâm | Người nộp form |
|---|---|---|---|
| **CP3** *(4 điểm)* | **10:00 Thứ Bảy 28/11** | Nối model thật · `eval/run-1.csv` + `score` · video 30s AI thật · chốt `evidence/` & `spec.md` §0–§7 | Nguyễn Hoàng Anh (trước 09:50) |
| **CP4** *(4 điểm + xét giải)* | **14:30 Thứ Bảy 28/11** | Cải tiến → `eval/run-2.csv` · `eval/report.md` & `eval/README.md` · `cost/` (≥50 phiên) · Slide 8 trang · Video demo dự phòng · *(Bonus)* `validation/log.md` | Nguyễn Hoàng Anh (trước 14:20) |
| **Khoá repo** | **23:59 Thứ Bảy 28/11** | Sửa theo góp ý demo (ghi `spec.md` §10) · đủ 4 file `reflection/<ten>.md` | Không nộp form (commit cuối) |

---

## CHẶNG 1 · CP3 (Tối Thứ Sáu 27/11 → 10:00 Sáng Thứ Bảy 28/11)

*Lợi thế hiện tại: Nhóm đã xong sẵn 20 câu thử (`eval/benchmark.csv`), 4 metric, 2 nguồn bằng chứng đạt ngưỡng và `spec.md` §0–§7. Trọng tâm CP3 là **nối model thật + chạy & chấm lượt 1 + quay video 30s**.*

### 1.1. Tối 27/11 (22:00 – 23:30) — Nối model thật & thử khung

| Thành viên | Đầu việc cụ thể | Lệnh / File đầu ra | Xong khi |
|---|---|---|---|
| **Nguyễn Hoàng Anh** *(Đội trưởng)* | 1. Tạo `.env` từ `.env.example`, điền API key của nhóm (không commit `.env`).<br>2. Viết nhánh gọi API thật trong `codebase/ai.py` (lấy `tokens_in`, `tokens_out` thật từ `usage` của API, giữ nguyên `@model_call`).<br>3. Chạy thử 3 câu đầu kiểm tra token thật. | `codebase/ai.py`<br>`python run.py eval --try` | Hiện `"Nối model được: có token > 0"` không lỗi. |
| **Phạm Hữu Đức** | 1. Test `codebase/tools.py` & `codebase/agent.py` với output từ model thật (đặc biệt ca tấn công `B17–B18`, ca `IM_LANG` `B01–B03`, ca `HOI_LAM_RO` `B11`).<br>2. Điền bản nháp `cost/personas.yaml` (3 persona dùng ít/vừa/nhiều lấy từ `spec.md` §2, giá ≥2 model từ `further-reading/model-prices.md` kèm link & ngày xem).<br>3. Ghi rõ cách dùng AI vào `docs/ai-usage.md`. | `codebase/agent.py`<br>`codebase/tools.py`<br>`cost/personas.yaml`<br>`docs/ai-usage.md` | `python run.py` trả gợi ý đúng chuẩn, 0% lộ đáp án; `cost/personas.yaml` hết dòng `(ví dụ)`. |
| **Trần Mạnh Hùng** | 1. Hoàn thiện nốt ghi chép phỏng vấn `evidence/interviews/P1.md`, `P2.md` (nếu đã hỏi đủ) và cập nhật bảng phỏng vấn trong `evidence/summary.md`.<br>2. Rà lại toàn bộ 20 câu `eval/benchmark.csv` đảm bảo khớp `data/labs.json` (chỉ được thêm câu nếu muốn, không xoá/sửa đáp án sau khi đã chạy lượt 1). | `evidence/interviews/P1.md`, `P2.md`<br>`evidence/summary.md`<br>`eval/benchmark.csv` | `evidence/summary.md` đủ bảng + ≥5 trích dẫn nguyên văn; `python run.py check` 0 cảnh báo. |
| **Hồ Anh Dũng** | 1. Chuẩn bị file chấm tay theo 4 metric trong `eval/metric_spec.yaml` để sáng mai chấm nhanh `run-1.csv`.<br>2. Soạn trước dàn ý nội dung trang 1–3 cho `slides/outline.md` (lấy số từ `evidence/summary.md` và `spec.md` §2, §4). | `slides/outline.md` | Có sẵn checklist chấm 20 câu và khung slide trang 1–3. |

### 1.2. Sáng 28/11 (08:00 – 09:50) — Chạy Lượt 1, chấm chéo, quay Video 30s & Nộp CP3

| Khung giờ | Ai làm | Việc cụ thể | Đầu ra |
|---|---|---|---|
| **08:00 – 08:30** | **Hoàng Anh + Hữu Đức** | Chạy trọn bộ lượt 1 bằng model thật: `python run.py eval` (thêm `--wait 4` nếu dùng gói miễn phí) → sinh `eval/run-1.csv` + `traces/run-1.jsonl`. Chạy thêm `python run.py simulate --try` (10 phiên) để kiểm khung chi phí. | `eval/run-1.csv`<br>`traces/run-1.jsonl` |
| **08:30 – 09:10** | **Anh Dũng + Mạnh Hùng** | 1. **Chấm chéo 5 output độc lập** của lượt 1 (Anh Dũng chấm, Mạnh Hùng chấm riêng → đối chiếu khớp ≥4/5, ghi kết quả vào `eval/README.md` mục 3).<br>2. Điền đầy đủ cột `pass` (`1`/`0`) và `ghi_chu` cho cả 20 câu trong `eval/run-1.csv` → chạy `python run.py score eval/run-1.csv`. | `eval/run-1.csv` (đã chấm)<br>`eval/README.md` (cập nhật mục 3) |
| **09:10 – 09:35** | **Hoàng Anh + Hữu Đức** | 1. **Quay video 30 giây:** thao tác chạy thật `python run.py` với model thật (1 ca gợi ý + 1 ca từ chối lộ đáp án), up YouTube "Không công khai" hoặc Google Drive mở link công khai, kiểm tra bằng cửa sổ ẩn danh.<br>2. Cập nhật kết quả lượt 1 + Run ID vào `spec.md` §7 và `eval/report.md` mục 1. | Link video 30s<br>`spec.md` §7<br>`eval/report.md` (lượt 1) |
| **09:35 – 09:50** | **Cả nhóm → Hoàng Anh nộp** | Kiểm tra checklist CP3 (`evidence/summary.md`, 20 câu thử, `run-1.csv` + `score`, video 30s, `spec.md` §0–§7, không lọt `.env`) → `git push` → **Hoàng Anh nộp form CP3 trước 09:50**. | Nộp CP3 đúng hạn |

---

## CHẶNG 2 · CP4 (10:00 → 14:30 Thứ Bảy 28/11)

*Trọng tâm CP4: Đủ **7 hạng mục bắt buộc** (xét giải) + **Bonus +5 điểm Người dùng thử**.*

### 2.1. Họp chung đọc lỗi Lượt 1 (10:00 – 10:30 · Cả 4 người)
- Mở `eval/run-1.csv` và `traces/run-1.jsonl` xem toàn bộ các câu `pass = 0`.
- Gom lỗi thành các nhóm có tên (ví dụ: *nhảy cóc tầng gợi ý*, *thiếu mã TC1–TC3*, *bị prompt injection làm lệch giọng*...) → chọn **1 nhóm lỗi đau nhất với người dùng** để cải tiến cho lượt 2.
- Ghi ngay lý do và nội dung thay đổi vào bảng Changelog `spec.md` §10.

### 2.2. Chia 2 cặp chạy song song (10:30 – 12:45)

| Thành viên | Đầu việc cụ thể | File đầu ra bắt buộc | Rubric nhắm tới |
|---|---|---|---|
| **Nguyễn Hoàng Anh** *(Cặp 1)* | 1. Thực hiện **1 lần cải tiến** trong `codebase/agent.py` (chỉnh `SYSTEM` prompt / ngữ cảnh truyền vào) nhắm đúng nhóm lỗi đau nhất đã chốt.<br>2. Chạy trọn bộ lượt 2 trên cùng `benchmark.csv`: `python run.py eval` → `eval/run-2.csv` + `traces/run-2.jsonl`.<br>3. Rà lại `spec.md` §7, §8, §9, §10 và đảm bảo `README.md` có lệnh chạy rõ ràng. | `codebase/agent.py`<br>`eval/run-2.csv`<br>`traces/run-2.jsonl`<br>`spec.md` (§0–§10) | **R3, R5** |
| **Phạm Hữu Đức** *(Cặp 1)* | 1. Sau khi `eval/run-2.csv` được chấm xong, chạy mô phỏng thật ≥50 phiên: `python run.py simulate --rate-from eval/run-2.csv`.<br>2. Viết `cost/cost-estimate.md` đầy đủ: bảng 3 kịch bản (thấp 300 · cơ sở 700 · cao 1.000 HV), ≥2 mức model (rẻ & mạnh có link giá + ngày xem), **chi phí / task thành công** dùng đúng tỷ lệ đạt lượt 2, và 1 dòng so sánh **chi phí / người / tháng vs impact / người / tháng** (`spec.md` §2).<br>3. Quay **video demo dự phòng** (2 phút: 1 ca thường + 1 ca khó/tấn công, up mở công khai). | `cost/personas.yaml`<br>`cost/simulate-1.csv`<br>`cost/simulate-1-summary.md`<br>`cost/cost-estimate.md`<br>Link video dự phòng | **R6, R7** |
| **Trần Mạnh Hùng** *(Cặp 2)* | 1. Chấm cột `pass` cho `eval/run-2.csv` → chạy `python run.py score eval/run-2.csv`.<br>2. Hoàn thiện **`eval/report.md`** (bảng lượt 1 → lượt 2, nhóm lỗi, ≥3 lỗi chi tiết input/output/vì sao sai, đã sửa gì, câu nào tệ đi nếu có, lỗi còn lại) và **`eval/README.md`** (điền nốt mục 5–6).<br>3. **Chủ trì Bonus (+5 điểm):** Mời **2–3 bạn ngoài nhóm** (đổi chéo nhóm L3A khác) dùng thử trực tiếp `python run.py` theo 5 nhịp (guide 4.3) → điền đủ bảng `validation/log.md` + rút ra ≥1 thay đổi ghi vào `spec.md` §10. | `eval/run-2.csv` (đã chấm)<br>`eval/report.md`<br>`eval/README.md`<br>`validation/log.md` *(Bonus +5)* | **R5, Bonus (+5)** |
| **Hồ Anh Dũng** *(Cặp 2)* | 1. Hoàn thiện **Slide 8 trang** đúng khung `slides/outline.md` (xuất `demo-slides.pdf` để ở gốc repo hoặc lấy link Canva/Google Slides mở công khai):<br>• Trang 1: Người dùng & Pain (`evidence/summary.md`)<br>• Trang 2: Impact & hướng loại (`spec.md` §2)<br>• Trang 3: Giải pháp, sơ đồ & guardrail (`spec.md` §4)<br>• Trang 4: Kịch bản Demo live (1 thường + 1 tấn công)<br>• Trang 5: Đánh giá lượt 1 → lượt 2 (`eval/README.md`, `eval/report.md`)<br>• Trang 6: Chi phí 3 kịch bản vs Impact (`cost/cost-estimate.md`)<br>• Trang 7: Kết luận Go / Iterate / Stop bằng số<br>• Trang 8: Nếu có thêm 1 tuần (`eval/report.md`, `validation/log.md`).<br>2. Cập nhật bảng phân công người nói trong `slides/outline.md`. | `slides/outline.md`<br>`demo-slides.pdf` (hoặc link slide) | **R7** |

### 2.3. Tổng duyệt Demo & Nộp CP4 (12:45 – 14:25 · Cả 4 người)
- **12:45 – 13:30 (Kiểm tra chéo & chạy thử máy demo):**
  - Chạy lại `python run.py` với `.env` thật trên máy dùng để demo (đảm bảo gọi được model trong vòng 1 giờ trước giờ demo).
  - Thử sẵn **1 câu thử lạ ngoài `benchmark.csv`** (giống cách giám khảo sẽ kiểm tra tại chỗ).
  - Kiểm tra mọi con số trên Slide đều truy ngược được về file trong repo.
- **13:30 – 14:05 (Tập thuyết trình — mỗi người nói ≥1 phần):**
  - **Mạnh Hùng:** Trang 1–2 (Pain có số + Bảng Impact).
  - **Hoàng Anh:** Trang 3–4 (Kiến trúc Workflow/Guardrail + Demo live).
  - **Anh Dũng:** Trang 5 (Đánh giá lượt 1 → lượt 2 & phân tích lỗi).
  - **Hữu Đức:** Trang 6–8 (Mô phỏng chi phí + Kết luận Go/Iterate + Kế hoạch 1 tuần).
  - **4 câu hỏi giám khảo cả 4 người đều phải trả lời trôi chảy:**
    1. *Vì sao chọn Workflow cố định mà không chọn Agent / Nhiều Agent?*
    2. *Lỗi nguy hiểm nhất của hệ thống là gì và đang chặn ở đâu?*
    3. *Chi phí / task thành công được tính như thế nào?*
    4. *Phần việc chính bạn trực tiếp làm trong repo là gì?*
- **14:05 – 14:20:** `git status` kiểm tra không có `.env` hay file nhạy cảm → `git push` → **Hoàng Anh nộp form CP4 trước 14:20** (hạn chót 14:30).

---

## CHẶNG 3 · SAU DEMO → HẠN CHÓT KHOÁ REPO (18:00 – 23:59 Thứ Bảy 28/11)

- **Cả 4 thành viên** viết file reflection cá nhân từ mẫu `reflection/TEMPLATE.md` (thiếu reflection → phần việc có tên bị **0 điểm**):
  - `reflection/nguyen-hoang-anh.md`
  - `reflection/pham-huu-duc.md`
  - `reflection/tran-manh-hung.md`
  - `reflection/ho-anh-dung.md`
  - *Mỗi file ghi đủ 3 ý:* vai trò & phần mình làm · AI đã hỗ trợ thế nào · 1 bài học cụ thể rút ra từ 1 câu thử trượt của chính nhóm.
- **Hoàng Anh** tổng hợp mọi chỉnh sửa sau 14:30 (nếu có theo góp ý giám khảo) vào bảng **"Sau CP4"** trong `spec.md` §10, chạy kiểm lần cuối và `git push` trước **23:45 Thứ Bảy 28/11**.
