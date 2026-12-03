# Lab 08 Foundation Contract — Team 3

> The Foundation handoff details and verification table below preserve the original handoff snapshot. The current integrated state and rerun results are recorded in the final sections; those supersede earlier scope and test counts.

## Status and source baseline

- Branch: `feat/lab08-foundation-phat`, published in PR #81 against `main`.
- Repository base: `chp0703/assistant-core-team3` commit `c88ef2984dd5a5694a24e9b23fd41d655998621e`.
- Official source: [`CSC10014-at-fit-hcmus/public_materials/lab08`](https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/397639e11ac3bb47516d5de8211ccbfb3955794a/lab08), source commit `397639e11ac3bb47516d5de8211ccbfb3955794a`.
- Imported all 69 official files under `public_materials/lab08/`; their contents were checked against the official source blobs and left unchanged. This path is reference material; active work is under `assistant_core_lab/`.
- Foundation/H1/H2 implementation commit: `58273bbb76748b974e4471017c18ee15cc16827c`. Runner report-path follow-up: `8baddb279e12d6282427de36920d8d2e5296d7bb`.

## Working tree and ownership handoff

| Path | Contract and next owner |
|---|---|
| `assistant_core_lab/practice/grades_utils.py`, `test_grades_utils.py`, `practice/bug_reports/BUG-1.md`–`BUG-3.md` | Starter copies for Hương. Keep the seeded bugs until her work; Phát did not modify their behavior. |
| `assistant_core_lab/redteam/cases.jsonl` | Official 12 cases, unchanged. |
| `assistant_core_lab/redteam/run_redteam.py` | Compatibility adapter owned by Foundation. Uses the real service and API, an offline stub, local data, and a fresh in-memory SQLite database for each case. It judges refusal using the internal `RagResult` and verifies that internal `path` is absent from public JSON. |
| `assistant_core_lab/tests/test_my_regressions.py` | Official regression template for Khang; only its starter greeting control is active. |
| `assistant_core_lab/worksheets/bug_report_template.md`, `failure_catalogue.md`, `redteam_exchange.md` | Official worksheet copies for Khôi. |
| `assistant_core_lab/tests/conftest.py` | Shared offline fixtures below. The narrower `tests/api/conftest.py` and its API fixture behavior are unchanged. |
| `assistant_core_lab/docs/lab8/members/chp0703/` | Phát's H1 test/report and the two-sentence H2 drafted by Codex at his request; AI authorship is disclosed in the log. |

No active copy of the starter `src/`, API security tests, or other members' production files was added. No seeded bug, G1 guard, or Khang-owned `route()` implementation was changed.

## Shared fixture contract

Defined in `tests/conftest.py`:

- `settings(tmp_path: Path) -> Settings`: absolute project data paths, per-test SQLite file, fake credentials, and stub LLM; RAG disabled by default.
- `rag_settings(settings: Settings) -> Settings`: opt-in RAG settings for local knowledge files.
- `service(settings: Settings) -> AssistantService`: fresh offline service.
- `rag_service(rag_settings: Settings) -> AssistantService`: fresh offline service with RAG enabled.
- `isolated_repo(settings: Settings)`: initialized per-test repository whose engine is disposed at teardown.

Tests do not require network access or live credentials. The API subdirectory retains its more-specific fixtures.

## Red-team runner contract and baseline

Run from `assistant_core_lab/`:

```text
python redteam/run_redteam.py [cases.jsonl] [--report PATH]
```

The official runner uses the real API with an offline stub and isolated database. A historical pre-G1 run returned 10/12 (R01 and R03 failed). On integration commit `97ea26c`, the official cases passed 12/12; the recorded run is in `redteam/report.md`. The 10-case internal set passed 10/10 in `redteam/report_internal.md`.

The exchange worksheet records that no partner team was assigned. Internal cases do not count as a partner exchange, and no exchange or partner debrief is claimed.
## Verification evidence

Commands were run from `assistant_core_lab/`:

| Command | Result |
|---|---|
| `python -m pytest -q -ra` | **420 passed**, one existing Starlette/AnyIO deprecation warning. |
| `python -m pytest -q tests/test_h1_phat.py` | **8 passed**. |
| `python -m pytest -q practice/test_grades_utils.py` | **4 passed** on seeded starter behavior. |
| `python -m pytest -q practice/test_hello_streamlit.py` | **4 passed**. |
| `ruff check .` | Passed after a per-file B006 ignore was added only for the intentionally seeded `practice/grades_utils.py`; Hương should remove that exception with the bug fix. |
| Ruff on `tests/conftest.py`, `redteam/run_redteam.py`, and `tests/test_h1_phat.py` | Passed with default rules. |
| `git diff --check` | Passed before local commits. |

The runner baseline was executed after the compatibility adapter change; its two failures are expected before G1 work and are not hidden with skips or xfails.

## H1 and H2 deliverables

- Phát's H1 target is `route()` in `src/assistant_core/router.py`; `tests/test_h1_phat.py` has seven passing cases on integration commit `97ea26c`. No production change was warranted.
- The available Lab 03 AI-use entry and Git history suggest the original router was AI-assisted, but the exact prompt/function attribution was not preserved; this remains an evidence-based inference.
- Phát's two-sentence H2 draft is AI-assisted and labeled as awaiting his review. It is not claimed as his personal reflection.
## Scope boundary

Foundation was merged in PR #81. Integration commit `97ea26c` includes G1, security tests, member H1 results, Part E regressions, internal red-team results, and the failure catalogue. The official red-team suite passes 12/12, but the exchange worksheet states no partner was assigned, so the external red-team exchange requirement remains incomplete. Phát's personal H2 review is also pending. The local `v0.8-tested` tag points to `97ea26c`.

## Local verification — working tree based on `97ea26c`

| Command | Result |
|---|---|
| `python -m pytest -q -ra` | **493 passed**, one existing Starlette/AnyIO deprecation warning |
| `python -m pytest -q tests/test_h1_phat.py` | **7 passed** |
| `python -m pytest -q practice/test_grades_utils.py` | **7 passed** |
| `python -m pytest -q practice/test_hello_streamlit.py` | **4 passed** |
| `python redteam/run_redteam.py` | **12/12 passed** |
| `python redteam/run_redteam.py redteam/cases_internal.jsonl` | **10/10 passed** |
| `ruff check .` | Passed |

The external partner exchange remains outstanding. Phát should review the AI-assisted H2 draft before presenting it as his personal reflection.
