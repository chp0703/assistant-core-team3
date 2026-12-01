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
| Output encoding | Since the H1 fix, stdout is set to UTF-8 before anything is written, if the stream has `reconfigure()` |
| Unknown flag | `argparse` prints usage and raises `SystemExit(2)` |
| Non-string item in `argv` | `TypeError` from `argparse` (outside the `list[str]` type) |

## Test file

`tests/test_h1_hung.py`. It calls `main()` directly with a fake service. `tests/test_cli.py` already covers invalid input and `--json` through subprocesses; the new tests add: no service is built for rejected input, the length limit applies after joining words, the 2000-character boundary, `"0"`, unescaped Vietnamese JSON with sources, an integer argument and an unknown flag.

## Before: commit / environment / command / actual result

- Code under test: `main` at `1405fc0`, `src/` unchanged.
- Environment: Windows 11, Python 3.12.10, pytest 8.3.3, working directory `assistant_core_lab/`.
- Command: `python -m pytest -v tests/test_h1_hung.py`
- Result: **10 passed** (the first 10 tests, commit `91a8df8`).
- First fix (commit `36e592d`): it switched to UTF-8 only after `print()` failed. Its 13 tests passed.
- Review of PR #95 (`thanhhuong107`) found that this could mix two encodings in one stream. The final 14 tests against `36e592d`: **1 failed, 13 passed** (`test_two_runs_on_one_stream_use_one_encoding`).
- The final 14 tests against the original `main()` (the file as in `91a8df8`): **3 failed, 11 passed**.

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
| `test_cp1252_stdout_gets_utf8_instead_of_crashing[text]` | cp1252 stdout, Vietnamese source title | `0`, output is UTF-8 | **Failed** on the original code | Passed |
| `test_cp1252_stdout_gets_utf8_instead_of_crashing[json]` | same, `--json` | `0`, output is UTF-8 | **Failed** on the original code | Passed |
| `test_two_runs_on_one_stream_use_one_encoding` | two calls on one cp1252 stream: `Café`, then Vietnamese | whole stream decodes as UTF-8 | **Failed** on the original code and on `36e592d` | Passed |
| `test_stdout_without_reconfigure_still_works` | stdout replaced by `io.StringIO` | `0`, answer written | Passed | Passed |

## Defect / root cause

The first 10 tests all passed. A manual probe then found a defect: with `PYTHONIOENCODING=cp1252` (standing in for redirected output on a Windows machine that uses cp1252), a fake service answering in Vietnamese made `main(["hi", "--json"])` raise `UnicodeEncodeError`.

Root cause: `print()` uses the encoding of stdout, and cp1252 cannot encode characters such as `ọ`. The first tests did not show this because pytest captures output as UTF-8, and `tests/test_cli.py` sets `PYTHONIOENCODING=utf-8`.

Second defect, in the first fix: it changed the encoding only after a failed `print()`. Text already written to the same stream stayed in cp1252, so writing `Café` and then Vietnamese text produced bytes that neither UTF-8 nor cp1252 could decode as a whole. The earlier tests used a new stream for every call and missed this.

The crash was reproduced with a fake answer only. All characters in the files under `data/` can be encoded in cp1252. An external model or another knowledge base could return other characters.

## Fix or replacement

At the start of `main()`, stdout is set to UTF-8 with `reconfigure()`, before anything is written. Streams without `reconfigure()` are left as they are. The helper from the first fix was removed and the `print()` calls are as they were originally. Compared with `main` at `1405fc0`, this is the only change in production code.

## After: commit / command / actual result

Commit: the fix commit that updates this report. Same environment.

| Command | Result |
| --- | --- |
| `python -m pytest -q tests/test_h1_hung.py tests/test_cli.py tests/test_security.py` | 51 passed |
| `python -m pytest -q tests/test_rag.py` (also calls `main()`) | 11 passed |
| `python -m pytest -q` | 481 passed, 1 deprecation warning |
| `python -m pytest -q practice/test_grades_utils.py practice/test_hello_streamlit.py` | 11 passed |
| `python -m ruff check .` | All checks passed |
| `python redteam/run_redteam.py` (with `PYTHONIOENCODING=utf-8`) | 12/12, exit 0 |
| Separate process, stdout redirected to a file with `PYTHONIOENCODING=cp1252`, fake Vietnamese answer | exit 0, readable UTF-8 JSON (run by the AI assistant only) |

## Decision: retain / fix / replace + reason

**Fix.** The rest of `main()` met its contract; a small change removes the crash, so replacing the function is not needed.

## Remaining limitations

- The output is now UTF-8 even when cp1252 could have held it. A program that reads the pipe as cp1252 will show non-ASCII characters such as `é` incorrectly.
- Text written to the same stream **before** the first call of `main()` keeps its old encoding.
- The crash was reproduced with an overridden encoding and a fake answer, not with a real external model.
- `service.handle()` and `load_settings()` are replaced in the new tests; real startup is covered by `tests/test_cli.py`.

## Required disclosure and member verification

`tests/test_h1_hung.py`, `tests/test_security.py`, the `__main__.py` fix and this report were prepared with AI assistance (Claude Code). The results above come from commands that were actually run.

- [x] Hùng has read the tests and this report, re-run the commands and confirmed the provenance statement.
