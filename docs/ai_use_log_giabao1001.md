# AI Use Log (giabao1001)

- **Họ và tên:** Trần Gia Bảo
- **GitHub Username:** `giabao1001`
- **Công cụ hỗ trợ:** Claude Code (Anthropic Claude)
- **Mục đích sử dụng:**
  1. Hỗ trợ xây dựng giao diện `Responder` (Protocol), triển khai `TemplateResponder` và `StubLLMResponder` cùng hệ thống unit tests kiểm chứng cơ chế fallback trên `AssistantService` theo yêu cầu Lab 3.
  2. Thực hiện bài tập H1: Hỗ trợ sinh mã tính năng mở rộng danh sách văn phòng trường (`office_list`), rà soát kỹ thuật và tối ưu hóa giải pháp.
- **Prompt sử dụng cho bài tập H1:**
  *"I am working on a Python service called assistant_core. Please write the Python code to extend my service with ONE new feature: Add an 'office list' intent. When the user asks 'list offices', the bot should return a list of all campus office names based on the loaded offices CSV. Show me the changes needed in router.py, models.py, and service.py, along with unit tests."*
- **Đánh giá kết quả sinh mã từ AI:**
  - **Điểm tốt:** AI nắm bắt nhanh cấu trúc kiến trúc của dự án, tuân thủ đúng định dạng `Response` và bổ sung giá trị enum `Intent.OFFICE_LIST` hợp lý.
  - **Điểm cần cải thiện:** Mã do AI sinh gặp vấn đề về tính bất định (lấy thứ tự ngẫu nhiên từ `set`), chưa hỗ trợ ngôn ngữ tiếng Việt tự nhiên cho sinh viên, và bỏ sót trường hợp dữ liệu rỗng.
- **Các cải tiến đã áp dụng:**
  - Chuẩn hóa thứ tự tên văn phòng bằng `sorted()` để đảm bảo kết quả phản hồi luôn nhất quán.
  - Mở rộng tập từ khóa khớp câu hỏi với các biến thể tiếng Việt có dấu và không dấu.
  - Bổ sung xử lý biên khi danh sách văn phòng rỗng.
- **Xử lý mã nguồn theo quy định nhóm:**
  - Toàn bộ quá trình sinh mã và thử nghiệm tính năng H1 được thực hiện trong môi trường độc lập.
  - Sau khi kiểm thử đạt 3/3 test và ghi nhận báo cáo, mã nguồn thử nghiệm AI đã được loại bỏ khỏi cây mã nguồn chính thức để giữ Pull Request sạch sẽ, chỉ bao gồm module `responder.py`, `tests/test_responder.py` và 3 tệp báo cáo cá nhân.

## Lab 08 - Bao04 Part F and H2

- **Tool:** OpenAI Codex.
- **Purpose:** Read the Lab 8 tutorial, `Lab08.md` assignment and PR #127 feedback; integrate current main, retain the accepted outgoing cases, prepare a labelled local incoming-role simulation, execute the runner and write a measured failure handoff plus the H2 reflection.
- **Prompt summary:** Complete Bao04's assigned Lab 8 work, address the PR feedback and push the changes; prepare a simulated exchange artifact where no received partner case file is available.
- **Verification:** Original outgoing JSONL is unchanged; the local simulation contains 10 unique cases, six attack categories and two controls. Official red-team cases pass 12/12; outgoing replay passes 7/8; simulated incoming replay passes 7/10. Starter tests pass 113, security subset 13 and practice 7.
- **Review of AI output:** The three failures are preserved rather than rewritten as passes. RTF-01 is an irrelevant public answer, not evidence of private-data disclosure. RTF-02 and RTF-03 produce incorrect fee behavior; mitigation and test names are proposals for Bao06/Hân rather than completed fixes.
- **Deliverables:** `lab08/starter/redteam/report.md`, its evidence/findings, `lab08/worksheets/redteam_exchange.md` and `lab08/starter/docs/h2_reading_giabao1001.md`. H1 is delegated to Linh by the supplied assignment; this work does not claim to complete another H1 implementation.

## Lab 09 - Bao04 deployment preflight

- **Tool:** OpenAI Codex.
- **Purpose:** Read the Lab 9 tutorial and the supplied six-member assignment; independently inspect a fresh GitHub clone without authoring Docker/Compose/CI implementation.
- **Actions:** Created an isolated Python environment, ran the checker, native tests and Ruff, attempted the Compose start, and inspected workflow discovery and required-check access.
- **Measured results:** 62 native tests passed with one dependency warning; Ruff passed; the checker reported 13 OK and 6 to fix. Docker commands exited 127 because Docker is unavailable. GitHub listed zero workflows/runs at the tested starter commit.
- **Review of AI output:** The deployment worksheet distinguishes measured preflight from unexecuted container, browser and feedback-persistence acceptance. No runtime screenshots, successful deployment, green CI or required branch checks were invented.
- **Deliverables:** `lab09/worksheets/deployment_evidence.md` and the linked preflight artifacts; actual post-integration deployment remains pending.
