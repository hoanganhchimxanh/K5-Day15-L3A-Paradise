# Canvas — Paradise · Track A

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".
> Track F: chép thêm thẻ đề của nhóm (khung trong file track F) xuống dưới bảng này.

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track A · A1 / A6 (Trợ lý gỡ kẹt Mini Lab theo từng bước) · hỗ trợ học viên L3 gỡ kẹt lỗi hoặc bí bước trong mini lab bằng gợi ý định hướng theo cấp độ, không đưa lời giải hoàn chỉnh. |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Học viên lớp L3 (AI20K khoá 5) đang tự làm bài thực hành mini lab trên trang pre-class trước giờ học (hoặc bài lab tại lớp) và bị kẹt lỗi code / không biết bắt đầu bước tiếp theo. |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Học viên L3 đang tự làm bài thực hành mini lab gặp lỗi hoặc bí bước tiếp theo, ngại hỏi trên kênh Discord đông người còn dán sang công cụ ngoài thì ra ngay đáp án trọn gói làm mất cơ hội tự hiểu bản chất, dẫn đến chép máy móc hoặc nản bấm bỏ qua bài thực hành. |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | Giả thuyết: Đáng kể học viên mở mini lab bị kẹt ngay từ các bước đầu và chọn bấm bỏ qua (skip) hoặc mang ra công cụ ngoài thay vì được gỡ kẹt từng bước tại chỗ. Nguồn kiểm chứng: (1) Đào `data/preclass/events.csv`: đối chiếu `lab_opened` (602 lượt / 147 HV), `lab_completed` (453 lượt, sơ bộ 102/453 = 22,5% lượt `skipped=true`, 62 lượt skip ngay bước 0/1) và `chat_sent` gắn `lab_key` (chỉ 14/1.260 lượt); (2) Phỏng vấn ≥3 học viên L3A ngoài nhóm tại lớp chiều 27/11 để xác nhận nguyên nhân và lấy trích dẫn nguyên văn trước CP2. |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Một học viên L3 đang làm mini lab · dán mô tả bước đang kẹt hoặc đoạn code lỗi kèm số lần đã thử · AI tra yêu cầu của bước lab đó để quyết định đưa đúng 1 gợi ý định hướng kế tiếp (tối đa 3 cấp độ) và từ chối đưa lời giải trọn gói kể cả khi học viên năn nỉ · học viên tự sửa được lỗi và hoàn thành bước thực hành. |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | AI chỉ đọc yêu cầu bước lab để tự động đưa 1 gợi ý định hướng kèm chốt chặn lọc bỏ code đáp án hoàn chỉnh (ngoài kho bài lab hoặc mơ hồ thì báo rõ giới hạn / hỏi lại 1 câu theo G10, không chấm điểm thay); vì nếu lộ đáp án trọn gói thì học viên mất cơ hội tự rèn kỹ năng, còn gợi ý sai căn cứ khiến học viên mất thời gian gỡ lỗi oan. |
| 7 | Phân công có tên | Cả nhóm cùng phỏng vấn người dùng L3A tại lớp; Cặp 1 (Nguyễn Hoàng Anh — Đội trưởng, Phạm Hữu Đức): đào & viết script kiểm chứng `data/preclass/` + dựng khung `codebase/` (`get_lab_step`, chốt chặn chống lộ code); Cặp 2 (Trần Mạnh Hùng, Hồ Anh Dũng): phỏng vấn ≥3 học viên ngoài nhóm + soạn `DATA_CARD.md`, `metric_spec.yaml` và bộ câu thử `benchmark.csv`. |
| — | *(CP2)* Đã đổi gì so với CP1 | Bản nộp CP1 (17:00 27/11). Sẽ cập nhật kết quả kiểm chứng chéo, trích dẫn phỏng vấn ẩn danh (P1–P3) và tinh chỉnh lát cắt tại CP2 (19:30). |
