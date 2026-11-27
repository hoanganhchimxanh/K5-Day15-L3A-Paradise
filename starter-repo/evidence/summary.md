# Tổng hợp bằng chứng pain — Nhóm Paradise (Track A)

> Cập nhật bản CP2 (27/11/2026 · 18:25). Chấm ở rubric R1.
> Nhóm đã đạt ngưỡng ở **2 nguồn độc lập kiểm chéo nhau** (Đào data thật `data/preclass/` + Khảo sát `n = 20`) và đang tiếp tục hoàn thiện **nguồn thứ 3** (Phỏng vấn sâu `P1–P3`) trước CP3.

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ Đạt (436 HV hoạt động · 107.709 events · có `count.py`) | [`evidence/data-mining.md`](data-mining.md) |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☑ Đạt (**n = 20**: 19 HV L3A + 1 Lab Coach · đủ log CSV) | [`evidence/survey/summary.md`](survey/summary.md) · [`results.csv`](survey/results.csv) |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ Đang làm (đã xong P3 · đang hỏi tiếp P1, P2) | [`evidence/interviews/P1.md`](interviews/P1.md), [`P2.md`](interviews/P2.md), [`P3.md`](interviews/P3.md) |

## 2. Số chính

- **Đào data (`data/preclass/`, 05/11–25/11/2026):**
  - **147/436 (33,7%)** học viên hoạt động mở mini lab (**602 lượt** mở vs **453 lượt** hoàn thành → chênh lệch **149/602 = 24,8%**).
  - **102/453 (22,5%)** lượt `lab_completed` bị bấm bỏ qua (`skipped = true`, trên **63/123 = 51,2%** học viên), trong đó **95/102 (93,1%)** skip ngay ở bước 0–1 (**74/102 = 72,5%** ở bước 0).
  - Chỉ **14/1.260 (1,1%)** lượt `chat_sent` gắn `lab_key` (rất ít chủ động hỏi trong lab).
  - **13.975 lượt** AI tự xen vào (`agent_message_shown`) nhưng chỉ có **144–151 phản hồi (~1,1%)** → ~98,9% bị lờ đi.
  - Tín hiệu kẹt gõ chữ tồn tại rõ: **510/806 (63,3%)** lượt `text_submitted` có xoá sửa ≥3 lần (`text_deleted`: 1.691 lượt), `typing_paused`: 97 lượt (TB dừng 79,3s), `paste_count >= 1`: **189/806 (23,4%)**.
- **Khảo sát (`n = 20` ngoài nhóm: 19 Học viên L3A + 1 Lab Coach · mẫu số HV L3A `n = 19`):**
  - **16/19 (84,2%)** bị kẹt ≥1 lần/tuần (**8/19 = 42,1%** kẹt ≥3 lần/tuần).
  - **9/19 (47,4%)** tốn ≥15 phút mỗi lần bị kẹt (**5/19** tốn >30 phút).
  - **14/19 (73,7%)** dán sang công cụ ngoài; **7/19 (36,8%)** bấm bỏ qua/đóng bài.
  - **13/19 (68,4%)** chịu hậu quả xấu: **9/19 (47,4%)** *chép đáp án nhưng chưa hiểu sai ở đâu* + **4/19 (21,1%)** *bỏ qua luôn không quay lại*.
  - **11/17 (64,7%)** HV từng thấy khung gợi ý tự bật đã không tương tác (**7/17** chưa trúng chỗ bí + **4/17** tắt vì bị làm phiền).
- **Phỏng vấn (đang thực hiện 3 ca tại lớp chiều 27/11):** sẽ cập nhật số liệu vào bảng dưới trước CP3.

| | Vai | Gặp pain? | Số lần / 1 tháng qua | Lần gần nhất mất | Đang xoay xở bằng |
|---|---|---|---|---|---|
| P1 | Học viên L3A | *(đang phỏng vấn)* | | | |
| P2 | Học viên L3A | *(đang phỏng vấn)* | | | |
| P3 | Học viên L3 | Có (lỗi nộp sai tên file LMS & nghẽn hỗ trợ buổi tối muộn) | Lặp lại ở khâu nộp bài | ~10p (trong giờ) hoặc qua đêm (buổi tối muộn) | Hỏi Lab Coach trên Discord / tạo ticket |

## 3. ≥5 trích dẫn nguyên văn (có nguồn, bỏ tên)

1. *"Ở lần gần nhất, mình bị kẹt ở bước chuyển từ lý thuyết sang thực hành/xử lý tình huống cụ thể (cụ thể là khâu phân tích đề bài và xác định hướng giải quyết đúng ngay từ đầu). Mình biết công cụ và kiến thức nền, nhưng khi ghép vào bài lab thì kết quả không ra như mong đợi."* — Phiếu khảo sát #10 (Học viên L3A, `17:29:07`)
2. *"về các phần mà agent kêu đã ổn nhưng tôi chưa hiểu"* — Phiếu khảo sát #13 (Học viên L3A, `17:37:49`)
3. *"ngại hỏi nhất có lẽ là khi thấy lớp đã làm xong và chuyển sang phần khác."* / *"mình ở trong vai trò LC. Phần mini đó là Optional. Không phải phần chính trong công việc, nên cũng ko đc báo trước để chuẩn bị."* — Phiếu khảo sát #2 (Lab Coach, `17:18:13`)
4. *"đọc không hiểu nội dung bài để làm"* — Phiếu khảo sát #17 (Học viên L3A, `18:14:40`)
5. *"ngay khi đọc yêu cầu"* — Phiếu khảo sát #19 (Học viên L3A, `18:23:56`)
6. *"Trong lab 14, cần đẩy sản phẩm và đoạn này mình mù tịt nên mò cần ai hỗ trợ nhiều"* — Phiếu khảo sát #9 (Học viên L3A, `17:27:41`)
7. *"nếu lab mà lúc đó trễ quá rồi thì có lúc phải sáng hôm sau hoặc t phải tạo ticket để hỏi"* — Phỏng vấn P3 (Học viên L3, `17:04`)

## 4. Các nguồn có khớp nhau không

- **Khớp rất chặt:** Data `preclass` cho thấy học viên bỏ qua mini lab ngay bước 0–1 (**93,1%** ca skip) và cực ít chủ động hỏi trong khung chat lab (**1,1%**); khảo sát giải thích trực tiếp nguyên nhân: học viên vướng ngay khâu đọc hiểu yêu cầu và ghép lý thuyết vào bài (**Phiếu #10, #17, #19**), **73,7%** mang ra công cụ ngoài dẫn đến **47,4%** chép cho xong nhưng không hiểu (**Phiếu #13**: *"agent kêu đã ổn nhưng tôi chưa hiểu"*), còn **21,1%** bỏ luôn.
- **Khớp về bài toán chống spam:** Data ghi nhận **~98,9%** lượt AI tự bật bị lờ đi; khảo sát xác nhận **64,7%** học viên từng thấy gợi ý tự bật đã tắt vì bị làm phiền hoặc lướt qua vì nội dung không trúng chỗ đang bí.
- **Điểm cần kiểm thêm ở phỏng vấn (`P1–P3`):** Làm rõ thêm sự khác biệt giữa kẹt trên web pre-class và kẹt khi làm lab code/markdown trong VS Code.

## 5. Kết luận

Giả thuyết ở [`evidence/hypothesis.md`](hypothesis.md): **ĐÚNG** — cả hai ngưỡng định lượng trong giả thuyết đều vượt xa kỳ vọng (skip 22,5% ≥ 20%, chủ động hỏi lab 1,1% < 5%, phản hồi tự bật 1,1% < 5%; khảo sát 84,2% bị kẹt, 68,4% chịu hậu quả xấu, 64,7% không tương tác với gợi ý tự bật). Điều vẫn chưa biết: ngưỡng thời gian dừng/lặp lỗi cụ thể bao nhiêu giây/lần là "vừa đủ, không gây phiền" đối với từng kiểu học viên → sẽ kiểm tiếp qua phỏng vấn `P1–P3` và người dùng thử (bonus).

## Lịch hẹn phỏng vấn (dùng cho CP2 — chỉ ghi vai và giờ, không tên)

| Vai | Giờ hẹn | Đã xong? |
|---|---|---|
| Học viên L3A (P1) | 18:30 – 19:00 · 27/11 (tại lớp) | ☐ |
| Học viên L3A (P2) | 18:30 – 19:00 · 27/11 (tại lớp) | ☐ |
| Học viên L3 (P3) | 17:04 · 27/11 (tin nhắn — Hồ Anh Dũng) | ☑ Đã xong |
