# Lab 09 — Independent deployment and failed release (H1)

- Member: Phạm Hùng Khôi (`phkhoiit-1508`)
- Branch: `feat/lab09-deployment-khoi`, from `main` at `3445804` (after PR #108)
- Issue: [#109](https://github.com/chp0703/assistant-core-team3/issues/109)
- H1 experiment: [#110](https://github.com/chp0703/assistant-core-team3/pull/110), closed without merging
- Environment: Windows 11, Docker 29.9.2 (linux/amd64), Compose v5.6.1, Python 3.12.10

## Work
- Deployed from a fresh clone and filled in [deployment_evidence.md](../../../../worksheets/deployment_evidence.md).
- Simulated a failed release and filled in [failed_release.md](../../../../worksheets/failed_release.md).
- Updated the [runbook](../../../runbook.md) with the real settings, ports and rollback steps.

## Verification at `3445804`
| Check | Result |
| --- | --- |
| Compose build, API healthy, UI chat | passed |
| Same feedback row after `down` / `up -d` | passed |
| `pip check`, Ruff | passed |
| pytest | 493 passed without a local `.env`; 492 passed, 1 failed with the demo `.env` |
| Lab 08 and Lab 07 practice tests | 7 passed, 4 passed |
| Official and internal red-team | all cases passed |
| Offline evaluation (25 cases) | deterministic 9/25, retrieval 20/25, llm (stub) 20/25 |
| Lab 09 checker | 19 OK, 0 to fix |
| Rollback commands | rehearsed: [log](../../evidence/deployment/07-rollback-rehearsal.txt) |

[Test output](../../evidence/deployment/06-regression.txt)

## Limitations and handover
- The staging bonus was not attempted.
- The rollback rehearsal restored the same image under its commit tag. There is no older release image to test against.
- `tests/test_cli.py::test_cli_rule_displays_source` reads the local `.env` and fails when `RAG_ENABLED=true`. CI is not affected. Left unchanged for the lead to decide.
- The merge box of #110 was not captured; the blocked state was read from the GitHub API.

## H2
Khôi confirmed the reading, chose Factor X and approved the two sentences in [h2_reflection.md](h2_reflection.md).
