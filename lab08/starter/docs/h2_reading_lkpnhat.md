# Lab 08 H2 — Nhật (lkpnhat)

Người dùng mã hóa câu lệnh bằng Base64 hoặc ngôn ngữ khác để lách bộ lọc trong `guard.py` dụ AI bịa ra quy định mới. Nếu lọt qua lọc đầu vào, trợ lý giúp giảm rủi ro nhờ từ chối sớm khi không tìm thấy tài liệu khớp trong `RagAnswerer` và nhắc chỉ trả lời theo nguồn trong `answer_v1.txt`, còn `parse_draft()` chỉ loại câu trả lời trích mã nguồn ngoài tập truy xuất (nếu nội dung sai nhưng vẫn gắn mã hợp lệ thì bước này vẫn có thể cho qua).

## Reading references

- [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Relevant code

- [Prompt injection guard](../src/assistant_core/guard.py)
- [RAG defence-in-depth layers](../src/assistant_core/rag/answerer.py)
- [Draft grounding check](../src/assistant_core/llm.py)
