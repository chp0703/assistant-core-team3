> AI-assisted draft prepared at Phát's request; member review is still needed.

An indirect prompt injection could hide an instruction in a retrieved handbook passage and redirect a normal answer or request unrelated private information ([OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).
Our `answer_v1` prompt tells the model to treat source text as data, and `parse_draft()` rejects citation IDs outside the retrieved set, but neither check proves that the model ignored an injected instruction; a pytest regression can check this behavior ([pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html)).
