# Giả thuyết — viết TRƯỚC khi tổng hợp bằng chứng

> Điền ở guide bước 1.1 · Nhóm Paradise (Track A).

- **Ngày giờ viết:** 27/11/2026 · 16:40 (trước khi phỏng vấn & khảo sát người dùng)
- **Người dùng chính (một vai cụ thể):** Học viên lớp L3 (AI20K khoá 5) tự làm mini lab trên trang pre-class trước giờ học, bị kẹt ở một bước thực hành nhưng ngại chủ động nhắn hỏi hoặc không biết diễn đạt câu hỏi ra sao.
- **Mình nghĩ:** Học viên L3 gặp khó khi tự hoàn thành các bước mini lab vì không biết mình vướng ở tiêu chí nào và ngại chủ động nhắn hỏi, trong khi dán sang công cụ ngoài lại nhận ngay đáp án trọn gói làm mất cơ hội tự hiểu; hậu quả là học viên bấm bỏ qua ngay các bước đầu (skip) hoặc bỏ dở bài thực hành. Đồng thời, nếu hệ thống bật gợi ý dày đặc khi học viên đang làm ổn thì sẽ gây phiền và bị lờ đi.
- **Có thể còn cách giải thích khác:** Học viên bấm skip không phải vì bị kẹt mà vì thiếu thời gian trước buổi học, hoặc đã hiểu lý thuyết nên muốn lướt nhanh qua mini lab.
- **Mình đúng nếu thấy:**
  1. Trong `data/preclass/events.csv`: ≥20% lượt `lab_completed` bị bấm `skipped = true` (phần lớn ở bước 0–1), tỷ lệ chủ động nhắn hỏi gắn `lab_key` rất thấp (<5% lượt mở lab), và tỷ lệ phản hồi tin nhắn AI tự bật (`agent_message_shown`) rất thấp (<5%).
  2. Trong khảo sát (≥20 học viên L3) và phỏng vấn (≥3 học viên L3A ngoài nhóm): ≥50% người trả lời xác nhận từng bị kẹt khi làm mini lab trong 2–3 tuần qua và chọn bấm skip hoặc mang ra công cụ ngoài thay vì nhắn hỏi tại chỗ; đồng thời đa số từng lờ đi hoặc thấy phiền khi khung gợi ý tự bật không đúng lúc.
- **Nguồn sẽ dùng:** [x] đào data (`data/preclass/`) · [x] phỏng vấn ≥3 · [x] khảo sát ≥20 — **nguồn chính:** đào data `data/preclass/` · **nguồn để kiểm lại:** khảo sát ≥20 học viên L3 & phỏng vấn ≥3 học viên L3A ngoài nhóm.
