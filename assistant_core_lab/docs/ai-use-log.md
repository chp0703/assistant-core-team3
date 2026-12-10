# AI Use Log

## H1 - AI Extension Review

- Member: `chp0703`
- Tool: Codex
- Feature: Help / Supported Capabilities
- Purpose: Implement a deterministic Help flow and prepare the individual H1 review report.
- Files generated or modified: `models.py`, `router.py`, `service.py`, `responder.py`, and their
  corresponding Help tests; `docs/lab3/members/chp0703/ai_extension_review.md`.
- Review and refinement: restricted Help recognition to exact normalized requests, removed
  unsupported capability claims, separated routing from response text, and added regression tests
  for unrelated messages.
- Verification: `python -m pytest -v tests/test_models.py tests/test_router.py
  tests/test_responder.py tests/test_service.py` passed (12 tests). The full pytest run is blocked
  during collection because `python-dotenv` is not installed; Ruff is unavailable in this Python
  environment.
- Remaining personal verification: review the report wording and the implementation diff before
  submission; the wider tuition, office, and handbook features are not implemented in this
  skeleton.

## 2026-10-23 - Hiển: Models, Errors and H1 Message Normalization

- Member: `AIVIETNAM-AIO-TheHien`.
- Tool: Codex.
- Tasks: implement the shared models/errors assignment, resolve test import/type
  diagnostics, then add the owner-authorized H1 message-normalization feature.
- Prompt summary: use the Lab 3 interfaces; strip only `Message.text`, reject
  blank normalized input, enforce 1-2000 characters after normalization and
  preserve Unicode/internal whitespace and unrelated fields. Add tests and
  prepare the individual worksheets for owner review before committing or pushing.
- Generated or modified code: `src/assistant_core/models.py`,
  `src/assistant_core/errors.py`, `tests/test_models.py`, `tests/test_errors.py`
  and root `pyrightconfig.json` across the refactor and H1 work. Only the model
  and model tests require further Python changes for H1.
- Review evidence: an after-validator prototype accepted empty normalized text
  and rejected padded 2000-character content; an unguarded before-validator
  prototype raised `AttributeError` for integer/`None` input. The final code
  uses field-scoped Pydantic `StringConstraints` and adds 15 regression cases.
- Checks in the current local environment: **50 pytest cases passed**; Ruff and
  changed-file formatting checks passed from `assistant_core_lab`; Pyright
  reported **0 errors and 0 warnings** on the four models/errors Python files.
- Documents: `docs/lab3/members/AIVIETNAM_AIO_TheHien/before_after.md`,
  `docs/lab3/members/AIVIETNAM_AIO_TheHien/ai_extension_review.md` and the updated
  `docs/lab3/models_errors.md` contract note.
- Publication: the earlier refactor was published in PR #13; the owner has now
  authorized a local H1 commit in English. No H1 push or PR is claimed.
- Personal review: Hiển must inspect the implementation diff and confirm the
  documented review decisions before submission. Codex's technical review is
  not represented as an already completed student manual review.

## 2026-10-23 - phkhoiit-1508: Knowledge Layer

- Member: `phkhoiit-1508`.
- Tool: Codex.
- Tasks: implement the knowledge layer for `offices.csv` and `handbook.json`, add deterministic office lookup and handbook-rule ranking, and write tests.
- Prompt summary: load and validate the local CSV/JSON sources, raise a domain-specific error for malformed data, avoid external APIs and secrets, and cover normal and invalid-data paths with tests.
- Generated or modified code: `src/assistant_core/knowledge.py` and `tests/test_knowledge.py`.
- Manual review and refinement: added `KnowledgeError`; validated required CSV columns, non-empty values, JSON shape, and rule fields; used frozen dataclasses and tuples; corrected the ranking assertion to allow all valid matches; and fixed Ruff import ordering.
- Security/dependency review: no new dependency, API call, credential, or user data logging was introduced.
- Verification: `ruff check .` passed and `pytest -q` passed with 13 tests.
- Documents: `docs/lab3/members/phkhoiit-1508/ai_extension_review.md` and `docs/lab3/members/phkhoiit-1508/before_after.md`.

## 2026-10-23 — Nguyễn Trần Minh Khang: Vietnamese Tuition Request Support

- **Student:** Nguyễn Trần Minh Khang
- **GitHub:** `kentlatoi`
- **AI tool:** OpenAI Codex
- **Feature:** Vietnamese Tuition Request Support

### AI Usage

I used Codex to implement Vietnamese tuition request recognition and credit parsing while preserving existing English functionality and the tuition calculation.

The prompt focused on reusing `Intent`, `InvalidRequest`, and `tuition()`, keeping module responsibilities separate, and avoiding unnecessary dependencies or logging of user data.

### Code Review and Improvements

The AI-assisted development and review included three main improvements:

1. **Vietnamese text recognition:** Added Unicode NFC normalization, case-insensitive matching, whitespace handling, and word boundaries to improve intent detection and reduce false positives.
2. **Credit parsing:** Replaced loose number extraction with label-based parsing, supporting reversed credit order and rejecting duplicate labels, extra numbers, and ambiguous input.
3. **Validation and regression:** Improved English credit parsing, handled uppercase input, rejected negative retake credits, and added regression tests.

### Files Modified

- `src/assistant_core/router.py`
- `src/assistant_core/tools.py`
- `tests/test_router.py`
- `tests/test_tools.py`

### Testing Results

| Verification | Result |
|---|---|
| H1-focused unit tests | 27 passed |
| Full test suite before team integration | 77 passed |
| Full test suite after knowledge-module integration | 80 passed |
| Ruff lint | All checks passed |
| Ruff format check | 4 files already formatted |

The additional three tests in the integrated suite belong to the knowledge module.

## 2026-10-23 - Hương (`thanhhuong107`): Responder and JSON Logging

- Tool: OpenAI Codex.
- Tasks: implement the `Responder` protocol with template/stub adapters and
  configure safe JSON logging for the assistant.
- Prompt summary: add deterministic responder adapters; emit one-line JSON with
  only approved fields; exclude API keys and user questions; make logger setup
  idempotent and allow an injectable stream for tests. This summary is
  reconstructed from the assignment and checked-in code; no verbatim prompt or
  raw first draft was saved.
- Files generated or modified: `src/assistant_core/responder.py`,
  `src/assistant_core/logging_setup.py`, `tests/test_responder.py`, and
  `tests/test_logging_setup.py`.
- Review notes: checked the JSON allowlist, repeated setup behavior, stream
  injection, deterministic responder output, and simulated provider failure.
  The formatter does not include arbitrary extra fields such as `api_key` or
  `question`.
- Verification: `python -m pytest -q tests/test_responder.py
  tests/test_logging_setup.py` — **5 passed**; full package `python -m pytest -q`
  after team integration — **85 passed**. Ruff was unavailable locally.
- Documents: `docs/lab3/members/thanhhuong107/before_after.md` and
  `docs/lab3/members/thanhhuong107/ai_extension_review.md`.
- Personal review: Codex prepared this technical review; Hương should verify the
  reconstructed prompt and review decisions before submitting them as her own
  manual review.

## 2026-10-23 — Hùng (dmh612), member 6: CI, service integration, CLI JSON

- Tool: OpenAI Codex. User requested CI diagnosis, test execution and member 6 documentation.
- Work: restored prior member-6 service/CLI/tests from origin/refactor/assistant-core-dmh612 into the existing integration checkout; adapted OfficeDirectory/Handbook to KnowledgeBase/load_knowledge and actual KnowledgeError.
- H1: added --json output of Response only, preserving text mode and stderr logs; no new dependencies.
- Review refinements: use model serializer and early return; restrict serialized fields; add schema/source/input/Unicode/canary subprocess checks; capture actual JSON logger stream; handle invalid LOG_LEVEL at CLI startup.
- Files: service.py, __main__.py, test_service.py, test_cli.py, architecture.md, both docs/lab3/members/dmh612 worksheets and this log.
- Evidence: old member branch 6b51fbb passes Ruff but pytest collection fails on missing DataError. Repaired integration: 121 pytest tests pass; full Ruff passes, using pinned requirements and Python 3.12.14.
- Publication at verification time: local edits only. The owner subsequently authorized updating existing PR #9 / issue #6. The PR branch was synchronized with main; the architecture conflict was resolved using member 6's saved document. Remote CI success is not claimed in this entry.
- Authorship: Codex prepared the technical review. Hùng must inspect the diff and confirm the review before submitting it as personal manual review. Historical prompts/actions not supplied by Hùng are not invented.

## 2026-11-27 - Hương (`thanhhuong107`): Lab 08 Part B and H1/H2

- Tool: OpenAI Codex. Assisted with the three grade-utility fixes and their
  regression tests, seven H1 cases for `setup_logging()`, and the H2 draft.
- Part B: each added regression failed before its fix. The completed suite
  passed 7/7, and temporarily removing the BUG-1 fix reproduced the failure.
- H1: the Lab 03 entry above and the logging review record the earlier
  Codex-assisted implementation. The seven H1 cases cover default setup,
  reconfiguration, zero, a large integer, Vietnamese text, an empty level and
  a wrong type. All passed on Python 3.12. See
  [H1 results](lab8/members/thanhhuong107/h1_result.md).
- H2: Codex consulted pytest Get Started and OWASP LLM01 and revised the two
  English sentences to reference the existing citation check in `parse_draft()`
  and its limits. Hương confirmed that she personally read both sources and
  that the two sentences reflect her understanding. See
  [H2 reflection](lab8/members/thanhhuong107/h2_reflection.md).

## 2026-11-30 — Hiển (`AIVIETNAM-AIO-TheHien`): Lab 08 H1/H2

- AI provenance: Gemini 4 Hydrogen generated the Lab 07 implementation of
  `format_sources()` in `ui/logic.py` through Antigravity CLI. The function was
  introduced in [commit `e9d1814`](https://github.com/chp0703/assistant-core-team3/commit/e9d1814b294f5e63f6d9a2d1d1d4af01d8a64110)
  in [PR #70](https://github.com/chp0703/assistant-core-team3/pull/70).
- Lab 08 assistance: Antigravity generated test examples from a generic
  specification. Codex adapted them into `tests/test_h1_hien.py` and ran the
  checks.
- Verification: on Python 3.13.14, `python -m pytest -q -p no:cacheprovider tests/test_h1_hien.py`
  passed all six tests both before and after G1. The cases covered empty entries,
  the string ID `"0"`, 1,000 records, Vietnamese text and two invalid input types.
  The Lab 07 implementation was retained. See the
  [H1 report](lab8/members/AIVIETNAM-AIO-TheHien/h1_result.md).
- H2: The reflection describes an indirect prompt injection in a retrieved
  handbook passage and explains how the citation validator rejects a draft
  that cites a source outside the retrieved set. [H2 reflection](lab8/members/AIVIETNAM-AIO-TheHien/h2_reflection.md)
  matches the wording introduced in `d3dc6de` and cherry-picked in `1d2bb30`.
## 2026-11-30 — Khang (`kentlatoi`): Lab 08 Part E and H1/H2

- Tool: OpenAI Codex. Assisted with Week-7 regression tests (`tests/test_my_regressions.py`),
  thesis eligibility validation in `src/assistant_core/rag/answerer.py` and
  `tests/test_rag_answerer.py` (PR #91, PR #93), nine H1 cases for `parse_credits()`,
  and the H2 draft.
- H1: the Lab 03 AI-use log and `docs/lab3/members/kentlatoi/ai_extension_review.md`
  record Codex assistance on `parse_credits()` in commit `51a0735`. The nine H1
  cases in `tests/test_h1_kent.py` cover empty input, zero, a large integer,
  Vietnamese text, wrong types, ambiguous credits, and a normal control — **9 passed**
  on Python 3.12 without modifying `parse_credits()`. See
  [H1 results](lab8/members/kentlatoi/h1_result.md); Khang review is noted in that report.
- H2: two English sentences on prompt-injection fee manipulation and the project's
  guard/fixed-rate defenses. See [H2 reflection](lab8/members/kentlatoi/h2_reflection.md).

## 2026-12-01 — Hùng (`dmh612`): Lab 08 Part D Security Tests and H1/H2

- Tool: Claude Code. Assisted with `tests/test_security.py` (15 passed, covering the
  13 starter security cases plus service-refusal and log-capture checks), 14 H1 cases
  for `main()` in `tests/test_h1_hung.py`, and the stdout UTF-8 fix in
  `src/assistant_core/__main__.py` (PR #95).
- H1: `docs/ai-use-log.md` and `docs/lab3/members/dmh612/ai_extension_review.md`
  document Codex assistance on CLI `--json` and startup error handling in `de93825`.
  Three H1 tests failed on the original code under a `cp1252` stdout (`UnicodeEncodeError`
  on Vietnamese text and mixed stream encoding). Calling `sys.stdout.reconfigure(encoding="utf-8")`
  at the start of `main()` resolved all failures (**14 passed**). Hùng confirmed
  the tests, report, and provenance in [H1 results](lab8/members/dmh612/h1_result.md).
- H2: two English sentences on multilingual/obfuscated prompt injection and the
  limits of English regex matching in `guard.py`. See
  [H2 reflection](lab8/members/dmh612/h2_reflection.md).

## 2026-12-02 — Khôi (`phkhoiit-1508`): Lab 08 Part F and H1/H2

- Tool: documented in Lab 03 and Lab 08 records (`docs/lab3/members/phkhoiit-1508/ai_extension_review.md`).
  Lab 08 Part F added 10 internal red-team cases (`redteam/cases_internal.jsonl`),
  `redteam/report.md` (12/12 official), `redteam/report_internal.md` (10/10 internal),
  and `worksheets/failure_catalogue.md` (5 tested mitigations; no external partner
  team was assigned) in PR #96.
- H1: the 2026-10-23 entry above records Codex assistance on `src/assistant_core/knowledge.py`.
  Thirteen H1 cases for `KnowledgeBase.find_office()` in `tests/test_h1_khoi.py`
  cover empty/blank/zero, 100,000-character strings, Vietnamese casefold and unaccented
  inputs, wrong types, multiple office names, and empty office lists — **13 passed**
  without modifying `find_office()`. See [H1 results](lab8/members/phkhoiit-1508/h1_result.md).
- H2: two English sentences on indirect prompt injection in retrieved handbook
  passages and the limits of input-only guards alongside grounding/code-only fee
  calculation. See [H2 reflection](lab8/members/phkhoiit-1508/h2_reflection.md).

## 2026-12-03 — Phát (`chp0703`): Lab 08 Foundation, Integration and H1/H2

- Tool: Codex. Assisted with Lab 08 Foundation setup (`foundation_contract.md`,
  `tests/conftest.py`, `redteam/run_redteam.py`), H1 tests/report for `route()`,
  and drafted H2 from the assigned readings and current project code.
- Provenance: Existing Lab 03 notes and Git history suggest AI assistance on the
  original router; the exact prompt was not retained. No production change was
  made for H1.
- H2 is an AI-assisted draft at Phát's request and is not represented as his
  personally reviewed reflection. See
  [H1 results](lab8/members/chp0703/h1_result.md) and
  [H2 reflection](lab8/members/chp0703/h2_reflection.md).
- Verification on `97ea26c`: H1 tests **7 passed** (`tests/test_h1_phat.py`);
  integrated full pytest suite **493 passed**; seeded practice **7 passed**;
  Lab 07 warm-up **4 passed**; official red-team **12/12 passed**; internal
  red-team **10/10 passed**; Ruff **passed**.

## 2026-12-09 — Phát (`chp0703`): Lab 09 Final Integration

- Codex assisted with the Lab 09 README, architecture and release-verification
  updates, and checked the merged PRs and main CI run. The integration report
  records the verified results, H2 status and remaining release steps.
- The branch was pushed and PR #112 opened. This workstation could not connect
  to the Docker daemon; no local image run, release tag or LMS submission is claimed.
