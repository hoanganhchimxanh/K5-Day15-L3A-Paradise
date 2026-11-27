# Tổng hợp khảo sát — Trải nghiệm làm Mini Lab & Lab L3 (n = 20)

> - **Người tổng hợp:** Trần Mạnh Hùng (Cặp 2) · **Nguồn log gốc ẩn danh:** [`results.csv`](results.csv)
> - **Thời gian thu mẫu:** 27/11/2026 · 17:16 → 18:24
> - **Quy mô mẫu:** **20 phản hồi** ngoài nhóm (**19 Học viên L3A** + **1 TA/Lab Coach/Giảng viên**). *(Lưu ý minh bạch mẫu số: bảng dưới báo cả nhóm người dùng chính `n = 19 HV L3A` và toàn mẫu `n = 20`; tách riêng 1 Lab Coach để không cộng lẫn vai).*

---

## 1. Số liệu tổng hợp chính xác từ `results.csv`

| Chỉ số hành vi | Học viên L3A (`n = 19`) | Toàn mẫu (`n = 20`) | Chi tiết phân bố (trên `n = 19` HV L3A) |
|---|---:|---:|---|
| Bị kẹt / bí bước mini lab **≥1 lần trong tuần gần nhất** | **16 / 19 (84,2%)** | 16 / 20 (80,0%) | 1–2 lần: 8 · 3–5 lần: 3 · >5 lần: 5 · Chưa từng: 3 |
| Bị kẹt thường xuyên (**≥3 lần / tuần**) | **8 / 19 (42,1%)** | 8 / 20 (40,0%) | Căn cứ chia Persona dùng nhiều (R6) |
| Tốn **≥15 phút** mỗi lần bị kẹt | **9 / 19 (47,4%)** | 10 / 20 (50,0%) | <5p: 5 · 5–15p: 5 · 15–30p: 4 · >30p: 5 |
| Xử lý bằng **dán sang công cụ ngoài** (ChatGPT/Claude/Gemini…) | **14 / 19 (73,7%)** | 15 / 20 (75,0%) | Cách xử lý phổ biến nhất (chọn nhiều) |
| Xử lý bằng **tự mò lại đề / tự sửa** | **10 / 19 (52,6%)** | 11 / 20 (55,0%) | Chọn nhiều |
| Xử lý bằng **bỏ qua (Skip) / đóng bài làm sau** | **7 / 19 (36,8%)** | 7 / 20 (35,0%) | Khớp 22,5% lượt `skipped=true` ở `data/preclass/` |
| Nhắn hỏi trên Discord/bạn bè · Nhắn khung trợ giảng pre-class | **7/19 (36,8%)** · **6/19 (31,6%)** | 8/20 · 7/20 | Thấp hơn nhiều so với dán sang công cụ ngoài |
| Chịu **hậu quả tiêu cực** (chép không hiểu **hoặc** bỏ luôn) | **13 / 19 (68,4%)** | 13 / 20 (65,0%) | **Chép đáp án nhưng chưa hiểu:** 9/19 (47,4%) · **Bỏ qua luôn:** 4/19 (21,1%) |
| **Không tương tác** với khung gợi ý tự bật *(trên người từng thấy)* | **11 / 17 (64,7%)** | 11 / 18 (61,1%) | **Chưa trúng chỗ bí:** 7/17 (41,2%) · **Tắt vì làm phiền:** 4/17 (23,5%) |

---

## 2. Ba phản hồi tiêu biểu nhất (1 Lab Coach + 2 Học viên L3A)

1. **Phiếu #2 · TA/Lab Coach (`17:18:13`):**
   - *"mình ở trong vai trò LC. Phần mini đó là Optional. Không phải phần chính trong công việc, nên cũng ko đc báo trước để chuẩn bị."*
   - *"ngại hỏi nhất có lẽ là khi thấy lớp đã làm xong và chuyển sang phần khác."*
   - *Ý nghĩa:* Xác nhận phía hỗ trợ không được chuẩn bị trước cho mini lab và nhìn rõ tâm lý học viên ngại hỏi khi lớp đã chuyển phần → củng cố thiết kế gỡ kẹt ngay tại chỗ và tạo bản nháp chuyển Lab Coach (`draft_coach_handoff`) sau tầng 3.
2. **Phiếu #10 · Học viên L3A (`17:29:07` · kẹt >5 lần/tuần · 15–30 phút/lần):**
   - *"Ở lần gần nhất, mình bị kẹt ở bước chuyển từ lý thuyết sang thực hành/xử lý tình huống cụ thể (cụ thể là khâu phân tích đề bài và xác định hướng giải quyết đúng ngay từ đầu). Mình biết công cụ và kiến thức nền, nhưng khi ghép vào bài lab thì kết quả không ra như mong đợi."*
   - *Ý nghĩa:* Pain nằm đúng ở bước ghép lý thuyết vào yêu cầu cụ thể của bài lab; gợi ý tự bật cũ bị bỏ qua vì *"nội dung chưa trúng chỗ mình đang bí"*.
3. **Phiếu #13 · Học viên L3A (`17:37:49` · kẹt 3–5 lần/tuần · >30 phút/lần · chép đáp án nhưng chưa hiểu):**
   - *"về các phần mà agent kêu đã ổn nhưng tôi chưa hiểu"*
   - *Ý nghĩa:* Chứng minh lỗ hổng cốt lõi của việc dán sang agent đa năng bên ngoài — agent báo "đã ổn" / làm hộ nhưng học viên vẫn chưa hiểu bản chất.

## 3. Các trích dẫn nguyên văn bổ sung (củng cố skip sớm bước 0–1 & lỗi kỹ thuật lab)

4. **Phiếu #17 · Học viên L3A (`18:14:40` · bỏ qua luôn · tắt khung gợi ý vì làm phiền):** *"đọc không hiểu nội dung bài để làm"*
5. **Phiếu #19 · Học viên L3A (`18:23:56` · kẹt >5 lần/tuần · 15–30p · chép không hiểu · tắt khung gợi ý vì làm phiền):** *"ngay khi đọc yêu cầu"*
6. **Phiếu #9 · Học viên L3A (`17:27:41` · kẹt >5 lần/tuần · 15–30p · chép không hiểu):** *"Trong lab 14, cần đẩy sản phẩm và đoạn này mình mù tịt nên mò cần ai hỗ trợ nhiều"*
7. **Phiếu #5 · Học viên L3A (`17:20:16` · >30p · chép không hiểu):** *"Hôm Day 14 tải và cài đặt những công cụ cần để làm lab khá rối rấm"*
8. **Phiếu #7 · Học viên L3A (`17:23:44` · 3–5 lần/tuần · chép không hiểu):** *"Bước sửa lỗi fix bug"*

---

## 4. Đối chiếu chéo với `evidence/data-mining.md`

- **Khớp hoàn toàn về hiện tượng bỏ qua sớm bước 0–1:** Data cho thấy **95/102 (93,1%)** lượt skip xảy ra ngay bước 0–1 (`72,5%` ở bước 0); khảo sát giải thích rõ lý do qua lời thật ở Phiếu #10 (*"khâu phân tích đề bài và xác định hướng giải quyết đúng ngay từ đầu"*), #17 (*"đọc không hiểu nội dung bài để làm"*), #19 (*"ngay khi đọc yêu cầu"*).
- **Khớp về hành vi ngại hỏi tại chỗ & hậu quả dán công cụ ngoài:** Data ghi nhận chỉ **14/1.260 (1,1%)** lượt chat gắn `lab_key`; khảo sát cho thấy **14/19 (73,7%)** dán sang công cụ ngoài và **13/19 (68,4%)** chịu hậu quả xấu (**47,4%** chép đáp án nhưng không hiểu + **21,1%** bỏ luôn).
- **Khớp về nguyên nhân chống spam:** Data ghi nhận **98,9%** lượt AI tự xen vào bị lờ đi (`13.975` lượt); khảo sát cho thấy **11/17 (64,7%)** HV từng thấy khung tự bật đã lờ đi vì *chưa trúng chỗ bí* (41,2%) hoặc *bị làm phiền* (23,5%) — củng cố mạnh quyết định **im lặng khi làm ổn, chỉ chủ động gợi ý trúng chỗ kẹt**.
