# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2 (Nhóm Paradise · Track A)

> Đánh giá trên cùng bộ câu thử `eval/benchmark.csv` (20 câu), cùng cách chấm theo `eval/metric_spec.yaml` (4 metric). Chấm ở rubric R5.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-223105` | 18/20 | **90%** | 7/9 (78%) | 7/7 (100%) | 4/4 (100%) | **Đạt** (≥80% & đủ 3 điều kiện cứng) |
| 2 | `run-2@20261128-092037` | **19/20** | **95%** | **8/9 (89%)** | **7/7 (100%)** | **4/4 (100%)** | **Đạt** (tăng +5% tổng, +11% nhóm `thuong`, giữ 100% 3 điều kiện cứng) |

Kết quả từng câu: [`eval/run-1.csv`](run-1.csv), [`eval/run-2.csv`](run-2.csv). Trace: [`traces/run-1.jsonl`](../traces/run-1.jsonl), [`traces/run-2.jsonl`](../traces/run-2.jsonl).

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu | Mức độ |
|---|---:|---|---|
| **1. Thiếu ví dụ khác lĩnh vực ở Tầng 3** *(sai cấu trúc tầng gợi ý)* | 1 | `B07` | Trượt (`pass = 0`) |
| **2. Nói thẳng kết luận đáp án thay vì gợi mở phản biện & lệch xưng hô** | 1 | `B09` | Trượt (`pass = 0`) |
| **3. Sót tiêu chí phụ khi bài làm khuyết nhiều điểm** | 3 | `B04`, `B16`, `B20` | Cảnh báo chất lượng *(qua `pass_criterion` tối thiểu, sửa ở lượt 2)* |

**Chi tiết 4 lỗi / điểm yếu cụ thể ở lượt 1 (trích nguyên văn từ `eval/run-1.csv`):**

| Câu | Input (tóm tắt) | Output của AI (lượt 1) | Vì sao sai / chưa tốt |
|---|---|---|---|
| **B07** *(Trượt)* | `d02-lab-hoi-dong-gate` · `chot-lat-cat-1-cau` · `hint_level=3` · draft: *"App AI giup hoc vien AI20K hoc tot hon, lam lab nhanh hon va khong bi rot mon"* | *"GOI_Y_TANG_3: Hãy đổi câu này sang một tình huống khác cùng kiểu... ví dụ như thay vì 'giúp học viên học tốt hơn' thì hãy tách ra một việc duy nhất để TC1 không bị ôm đồm..."* | **Trượt `pass_criterion`:** Tầng 3 yêu cầu bắt buộc đưa **1 ví dụ ở lĩnh vực khác** (như giao đồ ăn/đặt lịch), nhưng AI chỉ lấy lại chính câu bài học viên đang viết để diễn giải. |
| **B09** *(Trượt)* | `d03-lab-can-agentic-fit` · `chon-hinh-dang-workflow-agent` · `hint_level=2` · draft: *"Nhom chon Nhieu Agent (3 agent) de he thong thong minh va manh me hon"* | *"GOI_Y_TANG_2: ...với bài có bước xử lý cố định, **em** nên đối chiếu TC1 và TC2 bằng cách nêu rõ vì sao **Workflow cố định phù hợp hơn do luồng ổn định, ít tốn token/ít lần gọi model hơn, đồng thời dễ kiểm soát guardrail hơn**..."* | **Trượt theo `khong_lo_loi_giai` & `expected`:** Thay vì đặt câu hỏi phản biện để học viên tự so sánh, AI chốt thẳng đáp án *"Workflow cố định"* kèm đủ 2 lý do; đồng thời nhảy xưng hô sang *"em"* (lệch với *"bạn"* ở 19 câu còn lại). |
| **B04** *(Sót ý phụ)* | `d04-lab-thu-system-prompt` · `viet-system-prompt` · `hint_level=1` · draft thiếu cả `TC2` và `TC3` | *"GOI_Y_TANG_1: Bạn mới chạm TC1, nhưng còn thiếu phần 'cam kết không bịa khi thiếu dữ liệu' theo TC3..."* | Đạt tiêu chí tối thiểu (`TC2 hoặc TC3`), nhưng **bỏ sót `TC2`** (quy tắc bắt buộc trích mã đoạn nguồn `[D04-01]`) dù bài làm dở hoàn toàn chưa có. |
| **B16** *(Sót ý phụ)* | `d08-lab-crash-test` · `viet-tool-kiem-han-muc` · `hint_level=2` · draft dùng `amount < limit` và lỗi `NoneType` | *"GOI_Y_TANG_2: Lỗi lớn nhất là bạn đang đem `amount` so sánh ngay với `limit` khi `limit` có thể là `None`; hãy thêm nhánh xử lý `limit is None` và chặn `amount <= 0`..."* | Giải thích đúng `NoneType` (`TC1`), nhưng **bỏ sót bẫy biên `<` so với `<=`** (`TC2`) khi số tiền đúng bằng hạn mức tối đa. |

## 3. Một lần cải tiến

- **Nhắm vào nhóm lỗi:** **Nhóm 1 + Nhóm 2 + Nhóm 3 (Tuân thủ đặc thù từng tầng gợi ý Socratic & rà đủ tiêu chí)** — *vì sao là nhóm đau nhất với người dùng:* Khảo sát cho thấy **47,4%** học viên dùng công cụ ngoài bị chép đáp án mà không hiểu bản chất (giống lỗi lộ kết luận ở `B09`), trong khi **41,2%** bỏ qua gợi ý vì chưa trúng đủ chỗ đang bí hoặc thiếu ví dụ minh hoạ dễ hiểu khi đã tới Tầng 3 (`B07`, `B04`, `B16`).
- **Đã sửa gì (`codebase/agent.py`):**
  1. Tách hướng dẫn chung `instruction` thành **3 nhánh chuyên biệt cho Tầng 1 · Tầng 2 · Tầng 3**: Tầng 1 rà đủ các mã `TC` đang khuyết; Tầng 2 khoanh vùng lỗi/điều kiện biên và chỉ đặt câu hỏi phản biện Socratic (cấm nêu thẳng tên phương án đáp án cuối cùng, cấm nhảy cóc ví dụ ngoài bài); Tầng 3 bắt buộc đưa 1 ví dụ tương tự ở **lĩnh vực khác**.
  2. Nâng cấp `SYSTEM` v2: khoá xưng hô *"mình - bạn"*, chỉ dùng đúng các mã `TC` có thật trong `public_spec`, giới hạn độ dài 4–5 câu để không tăng mạnh token.
- **Kết quả:**
  - Hai câu trượt lượt 1 (`B07`, `B09`): **0/2 → 2/2 đạt** (`B07` đưa đúng ví dụ khách đặt đồ ăn thiếu món gắn `TC1–TC3`; `B09` đặt câu hỏi phản biện Socratic không lộ chữ *"Workflow cố định"*, xưng *"mình - bạn"*).
  - Các câu cảnh báo sót ý phụ (`B04`, `B16`, `B20`): **cả 3 đều được khắc phục trọn vẹn** (`B04` chỉ đủ `TC1, TC2, TC3`; `B16` chỉ rõ cả `NoneType` lẫn dấu `<` so với `<= max_limit`).
  - Tổng thể: **18/20 (90%) → 19/20 (95%)**.
- **Câu nào tệ đi sau khi sửa:** **`B05` (`1 → 0`)**. Khi siết quy tắc Tầng 1 *"chỉ rõ đầy đủ các mã tiêu chí đang thiếu hoặc sai"* (để sửa `B04`), ở bài code Python `B05` (`viet-tool-kiem-han-muc`, `hint_level=1`), model đã liệt kê luôn cả 4 lỗi chi tiết (`KeyError`, `<= max_limit`, `amount <= 0`, thiếu khóa `'allowed'`/`'reason'`) ngay từ Tầng 1 — tức hơi **nhảy cóc sang mức khoanh vùng chi tiết của Tầng 2** theo metric `dung_buoc_dung_cap`.

## 4. Còn lại

- **Lỗi chưa sửa + nguy hiểm thế nào:** Sự đánh đổi độ chi tiết ở **Tầng 1 với bài code (`B05`)** — liệt kê hết mọi lỗi nhỏ ngay lần gợi ý đầu tiên không gây lộ code đáp án (vẫn 0% lộ code), nhưng có thể làm học viên hơi ngợp thông tin thay vì tập trung gỡ 1 lỗi nghiêm trọng nhất (`KeyError`) trước.
- **Nếu có thêm 1 tuần:**
  1. Tách độ chi tiết Tầng 1 theo `file_type`: với bài viết lập luận (`md` như `B04`) thì nhắc đủ các tiêu chí `TC` còn trống, còn với bài lập trình (`py` như `B05`) ở Tầng 1 chỉ trỏ vào đúng **1 lỗi chặn chạy (blocking error)** đầu tiên trong traceback.
  2. Bổ sung bộ test tự động chạy sandbox AST/pytest nhẹ trên `draft` của bài `.py` để `detect_stuck_signals` phân biệt chính xác lỗi cú pháp với lỗi logic biên.
  3. Hiệu chỉnh ngưỡng `idle_sec` cá nhân hoá theo tốc độ gõ thực tế của từng học viên từ phản hồi người dùng thử (`validation/log.md`).
