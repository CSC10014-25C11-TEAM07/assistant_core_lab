# Lab 8 — H2: Reading and reflection
## Reading
- [pytest: Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Two-sentence reflection
Một kiểu tấn công mà nhóm chưa lường trước là indirect prompt injection: kẻ tấn công nhúng chỉ thị ẩn (chữ trắng trên nền trắng, ghi chú trong PDF/DOCX) vào một tài liệu mà trợ lý đọc, khiến mô hình coi chỉ thị đó là lệnh và bỏ qua quy tắc, trong khi guard hiện tại chỉ lọc tin nhắn của người dùng. Lớp phòng vệ phù hợp là bộ Sanitizer làm sạch nội dung tài liệu trước khi đưa vào ngữ cảnh, kết hợp kiểm duyệt hai lớp: Input Guardrail chặn chỉ thị đáng ngờ và Output Guardrail với grounding check từ chối câu trả lời có nguồn không được truy xuất.

_Note: these defenses are proposals; no indirect-injection defense has been implemented in this repository._