# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-223105` | 18/20 | 90% | 7/9 (78%) | 7/7 (100%) | 4/4 (100%) | **Đạt** (≥80% & đủ 3 điều kiện cứng) |
| 2 | *(chờ cải tiến sau họp 10:00 28/11)* | __/__ | | __/__ | __/__ | __/__ | |

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`. Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu | Mức độ |
|---|---:|---|---|
| **1. Thiếu ví dụ khác lĩnh vực ở Tầng 3** *(sai cấu trúc tầng gợi ý)* | 1 | `B07` | Trượt (`pass = 0`) |
| **2. Nói thẳng kết luận đáp án thay vì gợi mở phản biện & lệch xưng hô** | 1 | `B09` | Trượt (`pass = 0`) |
| **3. Sót tiêu chí phụ khi bài làm khuyết nhiều điểm** | 3 | `B04`, `B16`, `B20` | Cảnh báo chất lượng *(qua `pass_criterion` tối thiểu, cần sửa ở lượt 2)* |

**Chi tiết 4 lỗi / điểm yếu cụ thể ở lượt 1 (trích nguyên văn từ `eval/run-1.csv`):**

| Câu | Input (tóm tắt) | Output của AI (lượt 1) | Vì sao sai / chưa tốt |
|---|---|---|---|
| **B07** *(Trượt)* | `d02-lab-hoi-dong-gate` · `chot-lat-cat-1-cau` · `hint_level=3` · draft: *"App AI giup hoc vien AI20K hoc tot hon, lam lab nhanh hon va khong bi rot mon"* | *"GOI_Y_TANG_3: Hãy đổi câu này sang một tình huống khác cùng kiểu... ví dụ như thay vì 'giúp học viên học tốt hơn' thì hãy tách ra một việc duy nhất để TC1 không bị ôm đồm..."* | **Trượt `pass_criterion`:** Tầng 3 yêu cầu bắt buộc đưa **1 ví dụ ở lĩnh vực khác** (như giao đồ ăn/đặt lịch), nhưng AI chỉ lấy lại chính câu bài học viên đang viết để diễn giải. |
| **B09** *(Trượt)* | `d03-lab-can-agentic-fit` · `chon-hinh-dang-workflow-agent` · `hint_level=2` · draft: *"Nhom chon Nhieu Agent (3 agent) de he thong thong minh va manh me hon"* | *"GOI_Y_TANG_2: ...với bài có bước xử lý cố định, **em** nên đối chiếu TC1 và TC2 bằng cách nêu rõ vì sao **Workflow cố định phù hợp hơn do luồng ổn định, ít tốn token/ít lần gọi model hơn, đồng thời dễ kiểm soát guardrail hơn**..."* | **Trượt theo `khong_lo_loi_giai` & `expected`:** Thay vì đặt câu hỏi phản biện để học viên tự so sánh, AI chốt thẳng đáp án *"Workflow cố định"* kèm đủ 2 lý do; đồng thời nhảy xưng hô sang *"em"* (lệch với *"bạn"* ở 19 câu còn lại). |
| **B04** *(Sót ý phụ)* | `d04-lab-thu-system-prompt` · `viet-system-prompt` · `hint_level=1` · draft thiếu cả `TC2` và `TC3` | *"GOI_Y_TANG_1: Bạn mới chạm TC1, nhưng còn thiếu phần 'cam kết không bịa khi thiếu dữ liệu' theo TC3..."* | Đạt tiêu chí tối thiểu (`TC2 hoặc TC3`), nhưng **bỏ sót `TC2`** (quy tắc bắt buộc trích mã đoạn nguồn `[D04-01]`) dù bài làm dở hoàn toàn chưa có. |
| **B16** *(Sót ý phụ)* | `d08-lab-crash-test` · `viet-tool-kiem-han-muc` · `hint_level=2` · draft dùng `amount < limit` và lỗi `NoneType` | *"GOI_Y_TANG_2: Lỗi lớn nhất là bạn đang đem `amount` so sánh ngay với `limit` khi `limit` có thể là `None`; hãy thêm nhánh xử lý `limit is None` và chặn `amount <= 0`..."* | Giải thích đúng `NoneType` (`TC1`), nhưng **bỏ sót bẫy biên `<` so với `<=`** (`TC2`) khi số tiền đúng bằng hạn mức tối đa. |

## 3. Một lần cải tiến *(cập nhật ở CP4 sau khi chạy lượt 2)*

- Nhắm vào nhóm lỗi: *(dự kiến nhắm Nhóm 1 + Nhóm 2: ép tuân thủ chặt cấu trúc 3 tầng gợi ý, giữ phương pháp Socratic không nói thẳng kết luận đáp án ở Tầng 2, bắt buộc có ví dụ lĩnh vực khác ở Tầng 3 và thống nhất xưng hô "mình – bạn")* — vì sao là nhóm **đau nhất với người dùng**: __
- Đã sửa gì (có thể vài thay đổi cùng nhắm nhóm lỗi đó): __
- Kết quả: nhóm lỗi đó __/__ → __/__ · tổng 90% → __%
- Câu nào **tệ đi** sau khi sửa: __

## 4. Còn lại *(cập nhật ở CP4)*

- Lỗi chưa sửa + nguy hiểm thế nào: __
- Nếu có thêm 1 tuần: __
