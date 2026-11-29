# Lab08 H2 Reading Reflection

One attack I had not considered is indirect prompt injection, where hidden instructions (for example white-on-white text or a note inside an uploaded PDF) are retrieved as document content and treated by the model as commands, bypassing the guard that only inspects the user's message. The matching defence is to sanitise retrieved text and treat it as untrusted data, backed by an input guardrail that flags instruction-like content and an output guardrail whose grounding check rejects answers that cite sources which were not retrieved.

## Reading

- [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Relevant code

- [Input guard patterns](../src/assistant_core/guard.py) (the existing first layer; it checks only the user's message)
- [Grounded answering](../src/assistant_core/rag/answerer.py) (the existing output-side layer)

Sanitising retrieved documents is a proposal and is not implemented in this repository.