# Lab08 H2 Reading Reflection

One risk I had overlooked is that untrusted text in a retrieved document could influence a model to present an incorrect tuition amount. For requests routed to tuition calculation, the assistant limits that risk by using the configured rates and validated credit inputs in a deterministic fee calculator, without relying on a model-generated amount.

## Reading

- [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Relevant code

- [Tuition calculation in the Lab08 service](../src/assistant_core/service.py)
