## Lab08 H1 — Verify the Lab07 credit approval rule

- **Source:** Lab07 U4 in PR #113. AI helped write the `credits > 30` rule in `lab07/practice/hello_streamlit.py`, which requires advisor approval for credit loads above 30.
- **Original UI coverage:** I added `test_u4_approval_boundary_in_original_ui()` to `lab07/practice/test_hello_streamlit.py`. The test runs the original Streamlit app and verifies that 30 credits shows the normal-load message and 31 credits shows the advisor-approval error.
- **Extracted helper coverage:** For Lab08, I extracted the rule into `requires_advisor_approval()` in `lab08/starter/ui/credit_rules.py` and added explicit validation for non-integer inputs. The helper tests cover 0, 30, 31, a very large integer, an empty string, Vietnamese text, and `None`.
- **Verification:**
  - From `lab07/practice`, `python -m pytest -q test_hello_streamlit.py` — **5 passed in 2.75s**.
  - From `lab08/starter`, `python -m pytest -q tests/test_credit_rules.py` — **7 passed in 0.12s**.

## Lab 08 H1 — Đào Hồng Đăng
Em kiểm thử hàm `search()` của Mini Search Lab 06. Cả 5 ca H1 đều đạt và bộ test Mini Search chạy chung đạt 9 test. Chi tiết các ca và kết quả nằm trong [nhật ký AI của Đăng](ai_use_log_sumin05092020-lab.md).