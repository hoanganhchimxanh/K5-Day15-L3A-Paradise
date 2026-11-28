# Tóm tắt mô phỏng simulate-1@20261128-134643

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 18 | 1 | 599 | 97 | 0.6 | 2.5 |
| dung_vua | 22 | 2 | 1038 | 163 | 1.1 | 4.8 |
| dung_nhieu | 10 | 3 | 2130 | 326 | 2.2 | 8.2 |

Tỉ lệ đạt dùng để tính: 19/20 (95%) — lượt run-2@20261128-092037

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (300 người) | Chi phí / tháng — cơ sở (700 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00053 (≈ 14 ₫) | $0.00056 (≈ 14 ₫) | $0.00030 (≈ 8 ₫) | $1.91 (≈ 48.640 ₫) | $4.47 (≈ 113.494 ₫) | $6.38 (≈ 162.135 ₫) | $0.0064 (≈ 162 ₫) |
| gpt-5.4-mini (vào 0.75 · ra 4.5 $/1M) | $0.0016 (≈ 41 ₫) | $0.0017 (≈ 43 ₫) | $0.00091 (≈ 23 ₫) | $5.74 (≈ 145.921 ₫) | $13.40 (≈ 340.483 ₫) | $19.15 (≈ 486.405 ₫) | $0.0191 (≈ 486 ₫) |
| gpt-6.2-sol (vào 2.0 · ra 10.0 $/1M) | $0.0039 (≈ 99 ₫) | $0.0041 (≈ 105 ₫) | $0.0022 (≈ 57 ₫) | $14.09 (≈ 357.880 ₫) | $32.88 (≈ 835.054 ₫) | $46.97 (≈ 1.192.934 ₫) | $0.0470 (≈ 1.193 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.8) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gpt-5.4-mini-2026-03-17. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.400 ₫ (Tỷ giá tham khảo thị trường liên ngân hàng USD/VND ~25.400đ (tự ước tính quy đổi hiển thị · xem 27/11/2026)).
