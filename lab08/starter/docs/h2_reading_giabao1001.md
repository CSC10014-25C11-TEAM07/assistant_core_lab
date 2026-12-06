# Lab 8 H2 - Bao04

An indirect prompt injection can hide instructions inside a retrieved handbook passage, so even an ordinary student question could make a model follow an attacker's document instead of the assistant's rules.
I would keep retrieved passages separate as untrusted data, exclude secrets from model context, validate allowed tool arguments and test refusal plus normal controls with pytest, because our user-message regex guard and citation-ID checks alone do not establish that document instructions are harmless.

## Reading

- [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [OWASP LLM01:2026 - Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)
