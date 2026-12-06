# AI Use Log (sumin05092020-lab)
- **Công cụ sử dụng:** GitHub Copilot Chat
- **Mục đích:** Hỗ trợ viết tính năng thông báo hạn nộp đơn vắng thi (exam absence) cho bài tập H1, bao gồm việc chỉnh sửa router, models và service.
- **Prompt đã dùng:** "I am working on a Python service called assistant_core. Please write the Python code to extend my service with ONE new feature: Add an 'exam absence' intent. When the user asks about being absent from an exam, the bot should tell students the deadline to submit the absence form based on the handbook. Show me the changes needed in router.py, models.py, and service.py."
- **Đánh giá:** Copilot làm rất tốt việc đọc hiểu ngữ cảnh, tự động tìm thấy luật "3 working days" trong sổ tay và thêm được 5 files (+98 -3 lines) giúp pass 23 tests. Tuy nhiên, vẫn cần tinh chỉnh thủ công để tránh hardcode logic.

## Lab 08 H1 — Đào Hồng Đăng

- **Hàm được kiểm thử:** `search()` trong `lab06/practice/mini_search.py`. Hàm tính điểm theo từ khóa, sắp xếp tài liệu theo điểm và trả tối đa `k` kết quả.
- **Nguồn:** Lab 06, PR #84, commit `e13133e`. Em dùng Codex để hỗ trợ hoàn thiện và kiểm tra phần tìm kiếm S2–S3.
- **Test bổ sung:** `lab06/practice/test_h1_mini_search_dang.py` gồm 5 ca: truy vấn rỗng, `k=0`, `k` rất lớn, truy vấn tiếng Việt có dấu và `k` sai kiểu.
- **Kết quả:** Chạy từ `lab06/practice`, `pytest -q test_h1_mini_search_dang.py` đạt **5 passed**. Chạy chung với `test_mini_search.py` đạt **9 passed**.
- **Kết luận:** Hàm xử lý đúng cả 5 trường hợp đã kiểm thử, nên em giữ nguyên phần triển khai.