In a multilingual or obfuscated prompt injection, an attacker writes instructions in another language or hides them with encoding like Base64 to bypass filters and push the model into unwanted behavior.


In this project, service.py stops and returns a refusal when guard.py matches input against its fixed English regex patterns, so the guard can miss instructions in other languages or obfuscated text.
