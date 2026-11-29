# Lab 08 H2 — Nhật (lkpnhat)

Người dùng mã hóa câu lệnh bằng Base64 hoặc ngôn ngữ khác để lách bộ lọc trong `guard.py` dụ AI bịa ra quy định mới. Dù lọt qua lọc đầu vào, câu hỏi này vẫn bị chặn nhờ prompt chỉ cho phép trả lời từ tài liệu có sẵn (`answer_v1.txt`) cùng bước kiểm tra nguồn trong `parse_draft()` để loại bỏ mọi trích dẫn AI tự chế.

## Reading references

- [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Relevant code

- [Prompt injection guard](../src/assistant_core/guard.py)
- [RAG defence-in-depth layers](../src/assistant_core/rag/answerer.py)
