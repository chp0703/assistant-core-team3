# Lab 09 — final integration verification

**Status:** integration review draft; based on `main` at `5980ada98c0b09fa1ab000826de0ae328b05e6de` (PR #111). The local integration branch contains documentation changes and has not been committed or pushed. The final candidate SHA and its PR checks must be added after publication.

## Merge and source audit

The seven phases are present on `main` in the planned order:

| Owner / phase | Merged PR | Deliverables and evidence |
|---|---:|---|
| Phát — Foundation | [#100](https://github.com/chp0703/assistant-core-team3/pull/100) | 74-file pinned materials import, checker and Foundation contract |
| Hương — D1–D4 | [#102](https://github.com/chp0703/assistant-core-team3/pull/102) | [Build, run and layer-exercise evidence](evidence/hello-docker/) |
| Hiển — C1/C2 | [#104](https://github.com/chp0703/assistant-core-team3/pull/104) | [API image verification](evidence/api/verification.log) |
| Khang — UI image and C3 | [#106](https://github.com/chp0703/assistant-core-team3/pull/106) | [Compose, UI and persistence evidence](evidence/compose/) |
| Hùng — C4 | [#108](https://github.com/chp0703/assistant-core-team3/pull/108) | [Required checks evidence](evidence/ci/01-required-checks.txt) |
| Khôi — deployment and H1 | [#111](https://github.com/chp0703/assistant-core-team3/pull/111) | [Deployment evidence](../../worksheets/deployment_evidence.md), [failed-release worksheet](../../worksheets/failed_release.md), [runbook](../runbook.md) |

The H1 experiment [#110](https://github.com/chp0703/assistant-core-team3/pull/110) is closed without merging. Its red run failed `test` and skipped `docker`; restoration passed both checks. The official materials remain under `public_materials/lab09/` as reference, and the prior `v0.8-tested` tag still resolves to `9a796234e7014dd9bafdb9eb84b0f10f12da587b`.

## Rubric evidence

| Criterion | Verified evidence | Status |
|---|---|---|
| D1–D4 Hello API | [PR #102](https://github.com/chp0703/assistant-core-team3/pull/102); image runs, endpoints, two containers, cache and dependency invalidation recorded | Complete |
| C1/C2 API image and checker | [PR #104](https://github.com/chp0703/assistant-core-team3/pull/104); non-root API, health/chat, package data and build-context checks recorded | Complete |
| C3 UI, Compose and persistence | [PR #106](https://github.com/chp0703/assistant-core-team3/pull/106); actual UI/API interaction and same feedback record after container recreation recorded | Complete |
| C4 CI and required checks | Main run [48288383678](https://github.com/chp0703/assistant-core-team3/actions/runs/48288383678) passed `test` and `docker`; [ruleset evidence](evidence/ci/01-required-checks.txt) records `test` and `docker` as required | Complete on verified main SHA |
| H1 failed release | [Red run](https://github.com/chp0703/assistant-core-team3/actions/runs/48109941488), [green run](https://github.com/chp0703/assistant-core-team3/actions/runs/48110297186), and [worksheet](../../worksheets/failed_release.md) | Complete |
| H2 reflections | [Phát](members/chp0703/h2_reflection.md), [Hương](members/thanhhuong107/h2_reflection.md), [Hiển](members/AIVIETNAM-AIO-TheHien/h2_reflection.md), [Khang](members/kentlatoi/h2_reflection.md), [Hùng](members/dmh612/h2_reflection.md), [Khôi](members/phkhoiit-1508/h2_reflection.md) exist and each contains two English sentences. Phát's Foundation PR #100 records his reading/reflection as complete. Hương, Khang, Hùng and Khôi have explicit reading/wording confirmations in their reports. Hiển's report says he supplied the wording, but the checked records do not explicitly confirm his assigned reading; do not claim six personal confirmations until that is checked with him. | Texts present; one confirmation unverified |
| Staging bonus | Not attempted; no staging URL is claimed. | Optional / not attempted |

Khôi's independent run used a fresh clone at `3445804`. Later merges changed CI and documentation but not the application or Compose runtime files, so the deployment/persistence evidence still applies to this integration base. His rollback rehearsal reused the same image ID; it demonstrates command flow and retained data, not restoration of an older release image.

## Latest main verification

At main commit `5980ada98c0b09fa1ab000826de0ae328b05e6de`, GitHub Actions run [48288383678](https://github.com/chp0703/assistant-core-team3/actions/runs/48288383678) completed successfully on 2026-12-09:

- `test`: checker, Ruff, pytest, Lab 07 and Lab 08 practice suites, official red-team and offline evaluation all succeeded.
- `docker`: API and UI image builds, API `/health` and chat smoke test, and smoke-container cleanup all succeeded.
- The recorded suite counts are 493 main tests, 4 Lab 07 warm-up tests and 7 Lab 08 seeded-practice tests. Official red-team passed 12/12; internal team cases passed 10/10 in the recorded member verification. The checker reported 19 OK / 0 to fix.
- Offline evaluation ran in stub mode: deterministic 9/25, retrieval 20/25 and stub 20/25. The evaluation command reports metrics but does not fail CI when cases miss; these are not 25/25 results.

The local Docker CLI is installed, but this workstation could not connect to the Docker daemon. No local image or Compose run is claimed. Image and Compose acceptance is based on the linked CI and member evidence. The integration branch changes documentation only, so it does not alter the verified application runtime.

The current integration worktree (still based on `5980ada`, with documentation-only changes) was also checked locally:

| Command | Result |
|---|---|
| `python scripts/check_lab9.py` | 19 OK, 0 to fix |
| `ruff check .` | Passed (Ruff 0.6.9) |
| `python -m pytest -q` | 493 passed, 1 existing Starlette/AnyIO deprecation warning |
| `python -m pytest -q practice/test_grades_utils.py` | 7 passed |
| From `practice/`: `python -m pytest -q test_hello_streamlit.py` | 4 passed |
| `python redteam/run_redteam.py` | 12/12 passed; the external LLM attempts failed and the configured offline fallback completed the run |
| `python redteam/run_redteam.py redteam/cases_internal.jsonl` | 10/10 passed, using the same offline fallback |
| `LLM_PROVIDER=stub python eval/compare_paths.py` | deterministic 9/25, retrieval 20/25, stub 20/25 |
| Docker daemon / Compose | Not run locally; permission denied connecting to the Docker engine |

These checks ran before a candidate commit exists. The final PR head still needs its GitHub Actions run after the branch is published.

## Release and submission state

- `v0.8-tested` is unchanged. Remote `v0.9-deploy` did not exist when checked on 2026-12-09.
- Create `v0.9-deploy` only after the integration PR is approved and merged and `main` CI succeeds on the exact merge commit. The tag is lead-only under the team guide; no tag is created from this pre-merge branch.
- No public image registry or staging deployment is configured. The workflow builds images but does not publish them.
- LMS submission is not recorded here. The authorized submitter must attach the final PR, main CI, H1 and H2 evidence, and the actual release tag link when available.
