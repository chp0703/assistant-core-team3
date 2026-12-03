# Lab 08 — H1: `route()`

- Member: `chp0703`
- Source: `src/assistant_core/router.py`, `route(text: str, office_names: set[str]) -> Intent`
- Provenance: The Lab 03 AI-use log records Codex assistance on `router.py` and Help routing. Git history shows Phát introduced routing policy in `f9c841c`; Khang later extended normalization and Vietnamese tuition detection in `c65f996` and `51a0735`. This supports an inference that the original `route()` implementation was AI-assisted, but the original prompt and function-level attribution were not retained. Later Khang-authored changes are not attributed to Phát.
- Current contract: normalize request text and return a deterministic greeting, fee, office, or fallback rule intent. Input length validation belongs to the message/API boundary; a non-string value raises `TypeError` during normalization.
- Tests: `tests/test_h1_phat.py`
- Baseline: branch `feat/lab08-integration-phat` at commit `97ea26c`; source was unchanged during this H1 review. Python 3.12.2. The H1 test command completed with **7 passed**, seeded practice completed with **7 passed**, and the full suite completed with **493 passed** and one existing Starlette/AnyIO deprecation warning.

| Case | Input | Expected | Actual |
|---|---|---|---|
| Empty | `route("", set())` | `Intent.RULE` | Pass |
| Zero | `route("tuition for 0 credits", set())` | `Intent.FEE`; numeric validation stays in the fee tool | Pass |
| Large | 5,000 `x` characters | `Intent.RULE`; boundary validation stays outside the router | Pass |
| Vietnamese | `route("HỌC PHÍ 18 tín chỉ", set())` | `Intent.FEE` | Pass |
| Wrong type | `route(None, set())` | `TypeError` | Pass |
| Controls | padded greeting and matching office name | `GREETING` and `OFFICE` | Pass (2 cases) |

- Defect / root cause: None found in these cases.
- Fix or replacement: No production change was justified.
- Actual commands from `assistant_core_lab/`: `\.venv\Scripts\python.exe -m pytest -q tests/test_h1_phat.py` — **7 passed**; `\.venv\Scripts\python.exe -m pytest -q -ra` — **493 passed**, one deprecation warning; global Ruff 0.6.9 `ruff check .` — passed.
- Decision: retain the current behavior. The H1 candidate follows the assignment and available file-level AI-use evidence; the exact prompt is unavailable, so provenance remains an evidence-based inference rather than direct proof.
- Limitations: router tests do not prove public API length validation or fee calculation; those belong to their respective layers.
