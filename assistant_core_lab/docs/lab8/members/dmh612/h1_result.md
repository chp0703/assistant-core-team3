# Lab 08 — H1: `main()`

## Member

Đặng Minh Hùng (`dmh612`)

## Source file / signature

`src/assistant_core/__main__.py`: `main(argv: list[str] | None = None) -> int`

## Earlier AI-use log entry / PR / commit

- `docs/ai-use-log.md`, entry "2026-10-23 — Hùng (dmh612), member 6: CI, service integration, CLI JSON" (tool: OpenAI Codex).
- `docs/lab3/members/dmh612/ai_extension_review.md`: Codex chose and implemented the CLI `--json` feature.
- Commit `de93825` (2026-10-23).

## What was originally generated or modified

With Codex assistance, `de93825` added these parts of `main()`: the `--json` flag and its output branch, handling of `KnowledgeError` at startup, and turning an invalid `LOG_LEVEL` into a controlled `ConfigError`.

Scope of the evidence: the signature and the base flow come from commit `5a25a52`. The log says earlier member-6 CLI work was restored from another branch. These records do **not** show that AI wrote the whole function. A later commit by another member (`82c3cdc`) added `DataError` handling.

## Current contract

| Situation | Behavior |
| --- | --- |
| Words in `argv` | Joined with spaces into one message of 1–2000 non-whitespace characters |
| Invalid message | Message on stderr, returns `2`, the service is not built |
| Startup error (config, data, knowledge) | Message on stderr, returns `1` |
| Valid message | Answer and source lines, or the `Response` as JSON with `--json`; returns `0` |
| Output the stdout encoding cannot hold | Since the H1 fix, written as UTF-8 |
| Unknown flag | `argparse` prints usage and raises `SystemExit(2)` |
| Non-string item in `argv` | `TypeError` from `argparse` (outside the `list[str]` type) |

## Test file

`tests/test_h1_hung.py`. It calls `main()` directly with a fake service. `tests/test_cli.py` already covers invalid input and `--json` through subprocesses; the new tests add: no service is built for rejected input, the length limit applies after joining words, the 2000-character boundary, `"0"`, unescaped Vietnamese JSON with sources, an integer argument and an unknown flag.

## Before: commit / environment / command / actual result

- Code under test: `main` at `1405fc0`, `src/` unchanged.
- Environment: Windows 11, Python 3.12.10, pytest 8.3.3, working directory `assistant_core_lab/`.
- Command: `python -m pytest -v tests/test_h1_hung.py`
- Result: **10 passed** (the first 10 tests, commit `91a8df8`).
- After adding 3 output-encoding tests, still with `src/` unchanged: **2 failed, 11 passed**. Both failures were `UnicodeEncodeError`.

## Tests

| Test name | Input / setup | Expected | Actual before | Actual after |
| --- | --- | --- | --- | --- |
| `test_invalid_message_...[empty]` | `["   "]` | `2`, error on stderr, no service | Passed | Passed |
| `test_invalid_message_...[large]` | `["x"*2001]` | `2`, error on stderr, no service | Passed | Passed |
| `test_invalid_message_...[large-after-joining-words]` | two words of 1000 characters | `2` (2001 after joining) | Passed | Passed |
| `test_exactly_2000_characters_reaches_the_service` | `["x"*2000]` | `0`, service gets 2000 characters | Passed | Passed |
| `test_zero_is_a_normal_message` | `["0"]` | `0`, routed as a normal message | Passed | Passed |
| `test_vietnamese_json_keeps_unicode_and_the_response_schema` | Vietnamese text, `--json`, fake Vietnamese answer | `Response` JSON with real characters | Passed | Passed |
| `test_integer_argument_raises_type_error` | `[123]` | `TypeError`, no service | Passed | Passed |
| `test_unknown_flag_exits_2_with_usage` | `["hi", "--bogus"]` | `SystemExit(2)`, usage on stderr | Passed | Passed |
| `test_normal_message_..._no_secrets[text]` | normal text | `0`, answer and source, no fake secrets | Passed | Passed |
| `test_normal_message_..._no_secrets[json]` | normal text, `--json` | `0`, JSON, no fake secrets | Passed | Passed |
| `test_text_outside_cp1252_..._instead_of_crashing[text]` | cp1252 stdout, Vietnamese source title | `0`, whole output is UTF-8 | **Failed** (`UnicodeEncodeError`) | Passed |
| `test_text_outside_cp1252_..._instead_of_crashing[json]` | same, `--json` | `0`, whole output is UTF-8 | **Failed** (`UnicodeEncodeError`) | Passed |
| `test_text_that_fits_cp1252_keeps_the_console_encoding` | cp1252 stdout, text that cp1252 can hold | same cp1252 bytes as before | Passed | Passed |

## Defect / root cause

The first 10 tests all passed. A manual probe then found a defect: with `PYTHONIOENCODING=cp1252` (standing in for redirected output on a Windows machine that uses cp1252), a fake service answering in Vietnamese made `main(["hi", "--json"])` raise `UnicodeEncodeError`.

Root cause: `print()` uses the encoding of stdout, and cp1252 cannot encode characters such as `ọ`. The first tests did not show this because pytest captures output as UTF-8, and `tests/test_cli.py` sets `PYTHONIOENCODING=utf-8`.

The crash was reproduced with a fake answer only. All characters in the files under `data/` can be encoded in cp1252. An external model or another knowledge base could return other characters.

## Fix or replacement

`main()` now writes its answer through `_write()`. It prints as before; only when that raises `UnicodeEncodeError` does it switch stdout to UTF-8 and print again. The text-mode answer and sources are printed in one call, so one output never mixes two encodings. Output that already worked is unchanged. Only `src/assistant_core/__main__.py` changed in production code.

## After: commit / command / actual result

Commit: the fix commit that updates this report. Same environment.

| Command | Result |
| --- | --- |
| `python -m pytest -q tests/test_h1_hung.py tests/test_cli.py tests/test_security.py` | 50 passed |
| `python -m pytest -q tests/test_rag.py` (also calls `main()`) | 11 passed |
| `python -m pytest -q` | 480 passed, 1 deprecation warning |
| `python -m pytest -q practice/test_grades_utils.py practice/test_hello_streamlit.py` | 11 passed |
| `python -m ruff check .` | All checks passed |
| `python redteam/run_redteam.py` (with `PYTHONIOENCODING=utf-8`) | 12/12, exit 0 |
| Separate process, stdout redirected to a file with `PYTHONIOENCODING=cp1252`, fake Vietnamese answer | exit 0, readable UTF-8 JSON (run by the AI assistant only) |

## Decision: retain / fix / replace + reason

**Fix.** The rest of `main()` met its contract; a small change removes the crash, so replacing the function is not needed.

## Remaining limitations

- When the fallback is used, the output is UTF-8. A program that reads the pipe as cp1252 will show the non-ASCII characters incorrectly instead of receiving a traceback.
- The crash was reproduced with an overridden encoding and a fake answer, not with a real external model.
- `service.handle()` and `load_settings()` are replaced in the new tests; real startup is covered by `tests/test_cli.py`.

## Required disclosure and member verification

`tests/test_h1_hung.py`, `tests/test_security.py`, the `__main__.py` fix and this report were prepared with AI assistance (Claude Code). The results above come from commands that were actually run.

- [x] Hùng has read the tests and this report, re-run the commands and confirmed the provenance statement.
