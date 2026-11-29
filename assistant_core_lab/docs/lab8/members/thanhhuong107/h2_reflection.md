# H2 - Reading reflection

I would watch for an indirect prompt injection in a retrieved campus notice that leads the assistant to give incorrect policy advice with a citation it never retrieved ([OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).
The assistant's grounding check in `parse_draft()` rejects citations outside the retrieved set, and I would verify that boundary with pytest because an allowed citation alone provides no guarantee that the advice follows the cited text ([pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)).
