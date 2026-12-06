## Lab08 H1 — Verify the Lab07 credit approval rule

- **Source:** Lab07 U4 in PR #113. AI helped write the `credits > 30` rule in `lab07/practice/hello_streamlit.py`, which requires advisor approval for credit loads above 30.
- **Original UI coverage:** I added `test_u4_approval_boundary_in_original_ui()` to `lab07/practice/test_hello_streamlit.py`. The test runs the original Streamlit app and verifies that 30 credits shows the normal-load message and 31 credits shows the advisor-approval error.
- **Extracted helper coverage:** For Lab08, I extracted the rule into `requires_advisor_approval()` in `lab08/starter/ui/credit_rules.py` and added explicit validation for non-integer inputs. The helper tests cover 0, 30, 31, a very large integer, an empty string, Vietnamese text, and `None`.
- **Verification:**
  - From `lab07/practice`, `python -m pytest -q test_hello_streamlit.py` — **5 passed in 2.75s**.
  - From `lab08/starter`, `python -m pytest -q tests/test_credit_rules.py` — **7 passed in 0.12s**.

## Lab 08 H1 — Đào Hồng Đăng
Em kiểm thử hàm `search()` của Mini Search Lab 06. Cả 5 ca H1 đều đạt và bộ test Mini Search chạy chung đạt 9 test. Chi tiết các ca và kết quả nằm trong [nhật ký AI của Đăng](ai_use_log_sumin05092020-lab.md).

## Lab 08 H1 — Rouinz

- **Function reviewed:** search() in lab06/practice/mini_search.py. Codex helped implement and check this function for Rouinz's Lab 6 work in PR #78 (commit 353131f). This H1 checks the group's current implementation on main 082b4dd.
- **Tests:** lab06/practice/test_h1_mini_search_rouinz.py contains eleven cases covering an empty query, k=0, an extremely large k, Vietnamese text, a wrong query type, a wrong limit type, a negative limit, and ranking with zero-score exclusion.
- **Initial eight-case run before the fix:** 6 passed and 2 failed. A None query raised AttributeError, and k=-1 returned a result due to negative slicing.
- **Changes:** reject non-string queries with a clear TypeError and clamp negative result limits to zero.
- **After the fix:** all 11 personal H1 tests passed. Running them with the original 4 Mini Search tests and Đăng's 5 H1 tests produced 20 passed. Ruff passed on both changed Python files.
- **Reproduce:** from lab06/practice, run python -m pytest -q test_h1_mini_search_rouinz.py test_mini_search.py test_h1_mini_search_dang.py.
