# Chi phí khi dùng thật — Nhóm Paradise (L3A · Track A)

> Người phụ trách: **Phạm Hữu Đức** (Cặp 1) · Chấm ở rubric R6.
> Mọi con số dưới đây được sinh trực tiếp từ `python run.py simulate --rate-from eval/run-2.csv` (xem file gốc không sửa tay tại [`cost/simulate-1-summary.md`](simulate-1-summary.md) và [`cost/simulate-1.csv`](simulate-1.csv)).

---

## 1. Đầu vào

- **Persona** ([`cost/personas.yaml`](personas.yaml) — tổng `share = 1.0`, nguồn từ [`spec.md`](../spec.md) §2 & khảo sát [`evidence/survey/summary.md`](../evidence/survey/summary.md) `n = 19` HV L3A):
  - `dung_it` (**45%**): `4` phiên / người / tháng · `1` lượt / phiên *(nhóm kẹt 1–2 lần/tuần chiếm 8/19 = 42,1% khảo sát)*.
  - `dung_vua` (**35%**): `10` phiên / người / tháng · `2` lượt / phiên *(tần suất kẹt trung bình ~2,5 lần/tuần)*.
  - `dung_nhieu` (**20%**): `20` phiên / người / tháng · `3` lượt / phiên *(nhóm kẹt thường xuyên ≥3 lần/tuần chiếm 8/19 = 42,1%, đi qua đủ 3 tầng gợi ý)*.
- **Số người dùng thật (3 kịch bản quy mô Track A):**
  - **Thấp:** `300` người *(quy mô 1 lớp nhỏ / nhóm học viên mở mini lab thường xuyên — tự ước tính)*.
  - **Cơ sở:** `700` người *(quy mô khoá L3 ~700 học viên; đối chiếu `data/preclass/learners.csv` có 721 tài khoản, 436 HV hoạt động trong `evidence/data-mining.md`)*.
  - **Cao:** `1.000` người *(quy mô mở rộng toàn khoá AI20K >1.000 học viên — tự ước tính)*.
- **Giá 3 mức model trả phí** (lấy từ `further-reading/model-prices.md`, kiểm ngày `25/11/2026`):
  - **Model rẻ (`gemini-3.1-flash-lite`):** `$0.25` / 1M token vào · `$1.50` / 1M token ra — Nguồn: https://ai.google.dev/gemini-api/docs/pricing (xem 25/11/2026).
  - **Model cơ sở đang chạy (`gpt-5.4-mini`):** `$0.75` / 1M token vào · `$4.50` / 1M token ra — Nguồn: https://developers.openai.com/api/docs/pricing (xem 25/11/2026).
  - **Model mạnh (`gpt-6.2-sol`):** `$2.00` / 1M token vào · `$10.00` / 1M token ra — Nguồn: https://developers.openai.com/api/docs/pricing (xem 25/11/2026).
- **Tỉ lệ đạt dùng để tính:** **19/20 (95%)** — lấy từ lượt 2 ([`eval/run-2.csv`](../eval/run-2.csv), Run ID `run-2@20261128-092037`, chạy cùng model `gpt-5.4-mini-2026-03-17`).
- **Lưu ý đo & quy đổi model:** Đo token thực tế trên model `gpt-5.4-mini-2026-03-17`, sau đó tính chi phí đối chiếu theo bảng giá trả phí của cả 3 mức model (`gemini-3.1-flash-lite`, `gpt-5.4-mini`, `gpt-6.2-sol`). Do bộ tách token giữa các hãng có thể chênh nhẹ, số tiền của hai model còn lại là ước tính quy chiếu trên cùng lượng token đo thật.

---

## 2. Kết quả mô phỏng (50 phiên thật)

- **Lượt mô phỏng:** [`cost/simulate-1.csv`](simulate-1.csv) · **Run ID:** `simulate-1@20261128-134643` · **Số phiên:** `50` phiên · **Seed:** `42` · **Lỗi kỹ thuật:** `0/50` phiên · Trace: [`traces/simulate-1.jsonl`](../traces/simulate-1.jsonl).

### 2.1. Mức tiêu thụ token & công cụ thực đo theo từng Persona

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| `dung_it` | 18 | 1 | 599 | 97 | 0.6 | 2.5 |
| `dung_vua` | 22 | 2 | 1038 | 163 | 1.1 | 4.8 |
| `dung_nhieu` | 10 | 3 | 2130 | 326 | 2.2 | 8.2 |

*(Nhận xét từ log thật: Nhờ bước 1 `detect_stuck_signals` và bước 2 `get_lab_step` chặn sớm các ca `IM_LANG` / `HOI_LAM_RO` / `KHONG_CO_DU_LIEU` / `CHUYEN_LAB_COACH` bằng code thuần tốn 0 token, số lần gọi model thực tế chỉ bằng **~60%** số lượt kiểm tra — ví dụ `dung_vua` 2 lượt nhưng trung bình chỉ gọi model `1.1` lần!)*

### 2.2. Bảng chi phí khi dùng thật (tỉ lệ đạt Lượt 2 = 19/20 = 95%, tỷ giá tham khảo 1 USD = 25.400 ₫)

| Model (giá trả phí) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (300 người) | Chi phí / tháng — cơ sở (700 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gemini-3.1-flash-lite` (vào 0.25 · ra 1.5 $/1M) | `$0.00053` (≈ 14 ₫) | **`$0.00056` (≈ 14 ₫)** | `$0.00030` (≈ 8 ₫) | `$1.91` (≈ 48.640 ₫) | **`$4.47` (≈ 113.494 ₫)** | `$6.38` (≈ 162.135 ₫) | **`$0.0064` (≈ 162 ₫)** |
| **`gpt-5.4-mini`** (vào 0.75 · ra 4.5 $/1M) *(đang dùng)* | `$0.0016` (≈ 41 ₫) | **`$0.0017` (≈ 43 ₫)** | `$0.00091` (≈ 23 ₫) | `$5.74` (≈ 145.921 ₫) | **`$13.40` (≈ 340.483 ₫)** | `$19.15` (≈ 486.405 ₫) | **`$0.0191` (≈ 486 ₫)** |
| `gpt-6.2-sol` (vào 2.0 · ra 10.0 $/1M) | `$0.0039` (≈ 99 ₫) | **`$0.0041` (≈ 105 ₫)** | `$0.0022` (≈ 57 ₫) | `$14.09` (≈ 357.880 ₫) | **`$32.88` (≈ 835.054 ₫)** | `$46.97` (≈ 1.192.934 ₫) | **`$0.0470` (≈ 1.193 ₫)** |

- **Công thức:** `Chi phí / task thành công = Chi phí trung bình mỗi phiên ÷ 0.95` (không coi như đạt 100%).

---

## 3. So với Impact

- **Impact / người / tháng (`spec.md` §2):** Mỗi học viên bị kẹt mini lab đang mất trung bình **`10 lần/tháng × 15 phút = 150 phút (~2,5 giờ/tháng)`** tự mò mẫm hoặc dẫn tới chép đáp án không hiểu bài (`47,4%`) / bấm bỏ qua (`22,5%`). *(Nếu tính bình quân gia quyền theo tỷ lệ 3 persona trong mô phỏng: `0.45×4 + 0.35×10 + 0.20×20 = 9,3 phiên/người/tháng × 15 phút ≈ 139,5 phút ≈ 2,3 giờ/người/tháng`).*
- **Chi phí / người / tháng (kịch bản cơ sở 700 HV, model `gpt-5.4-mini`):** **`$0.0191` (≈ `486 ₫` / người / tháng)** — tổng chi phí toàn khoá 700 học viên chỉ **`$13.40` / tháng (≈ `340.483 ₫` / tháng)**.
- **Kết luận một dòng — Đáng làm không:** **RẤT ĐÁNG LÀM (GO)** — chi phí chỉ `~486 ₫/học viên/tháng` (`~340 nghìn ₫/tháng` cho cả khoá 700 người, rẻ hơn 2 giờ công trợ giảng) để gỡ điểm nghẽn tiêu tốn `~150 phút/học viên/tháng` và giảm tỷ lệ `22,5%` bỏ qua bài thực hành.

---

## 4. Phân tích sâu hơn: Độ nhạy & Chi phí ngoài model

### 4.1. Bảng độ nhạy theo 4 cần gạt tối ưu

| Cần gạt kỹ thuật | Tác động lên chi phí tháng (cơ sở 700 HV) | Đánh đổi / Ghi chú |
|---|---|---|
| **1. Lọc tín hiệu bằng code trước khi gọi LLM** *(đã cài sẵn)* | Đã tiết kiệm **~39%** số lượt gọi model (`1.8` lượt hỏi/phiên → chỉ `~1.1` lượt gọi LLM/phiên) | 0 rủi ro chất lượng — vừa giảm tiền vừa chống làm phiền 100% ca `IM_LANG`. |
| **2. Chuyển sang model rẻ (`gemini-3.1-flash-lite`)** | Giảm **66,6%**: từ `$13.40` xuống **`$4.47`/tháng** (`~113.500 ₫`) | Cần chạy lại `eval` 20 câu trên model rẻ để kiểm xem tỷ lệ đạt Tầng 2–3 có giữ được ≥80% không. |
| **3. Prompt Caching cho `SYSTEM` + `public_spec`** | Giảm khoảng **30–40%** chi phí `tokens_in` (~`$13.40` → ~`$10.20`/tháng) | `SYSTEM` và `public_spec` (~650/950 token vào) cố định theo từng bước lab, rất hợp cached input. |
| **4. Cắt gọn ngữ cảnh quanh diff `Ctrl+S`** *(đã cài trong `app.py`)* | Giữ `tokens_in` cố định `< 1.050` token/lượt ngay cả khi file `.py` dài hàng trăm dòng | Tránh phình chi phí tuyến tính theo độ dài bài lab của học viên. |

### 4.2. Chi phí ngoài model & Ngưỡng quy mô đáng làm
- **Hạ tầng / Hosting:** Nếu chạy dạng Side-Panel cục bộ cạnh VS Code (`codebase/app.py`) thì chi phí server = **`$0`**. Nếu nhúng thẳng vào web `preclass-online.com`, các hàm `detect_stuck_signals` và `check_answer_leak` chỉ là regex/JSON nhẹ nên dùng chung backend hiện có, chi phí hạ tầng tăng thêm không đáng kể (`< $5/tháng`).
- **Giờ công người duyệt (Lab Coach):** Chỉ phát sinh khi học viên kẹt qua cả 3 tầng và chủ động bấm gửi bản nháp `CHUYEN_LAB_COACH` (ước tính `< 5–10%` tổng số phiên). Nhờ bản nháp đã tóm sẵn mã bài, bước, lỗi và đoạn code dở, thời gian Lab Coach đọc hiểu giảm từ ~10–15 phút xuống còn ~3 phút/ca.
- **Quy mô nào vẫn đáng làm:** Do kiến trúc không tốn chi phí cố định lớn và có chốt chặn `IM_LANG` 0 token, bài toán hiệu quả kinh tế ngay từ quy mô **1 lớp nhỏ (50–300 học viên, `< 150.000 ₫/tháng`)** cho tới mở rộng **10.000 học viên (`~$191 ≈ 4,85 triệu ₫/tháng` với `gpt-5.4-mini`, hoặc `~$64 ≈ 1,62 triệu ₫/tháng` với `gemini-3.1-flash-lite`)**.
