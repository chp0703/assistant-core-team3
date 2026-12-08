# Lab 09 — CI with Docker builds and smoke checks (C4)

- Member: Đặng Minh Hùng (`dmh612`)
- Branch: `feat/lab09-ci-hung`, from `main` at `763d705` (after PR #106)
- Workflow commit: `1b3d3c8`
- Pull request: [#108](https://github.com/chp0703/assistant-core-team3/pull/108), closes #107
- Status: **CI green at `a37f1d8`**; required checks still open

## Implementation

Only `.github/workflows/ci.yml` changed. The workflow name, triggers and `contents: read` permission are unchanged.

| Before | After |
| --- | --- |
| One job `test-and-lint`, shown as `Run pytest and Ruff` | Job `test`, then job `docker` (`needs: test`) |

- `test` keeps every earlier step and adds the Lab 09 checker and the offline evaluation (`LLM_PROVIDER=stub`).
- `docker` builds `study-assistant-api` and `study-assistant-ui`, both tagged with the commit SHA.
- The smoke test starts the API image with a throwaway `SESSION_SALT`, waits at most 30 attempts for `/health`, then sends `hi` to `/v1/chat` and checks the intent, answer and `request_id`.
- API logs are printed on failure, and the container is always removed.

## Verification done locally

Windows 11. Docker Desktop was not running.

| Check | Result |
| --- | --- |
| `python scripts/check_lab9.py` (Python 3.15.2, PyYAML 6.0.3, not the pinned 6.0.4) | 19 OK, 0 to fix |
| Smoke script from the workflow, against a stand-in API with the correct reply | exit 0 |
| Same script, stand-in API returning the wrong intent | exit 1 |
| Same script, no server | exit 1 after 34 s |
| `git diff --check` | clean |

The stand-in API only checks the shell logic. It does not prove that the real image starts or replies.

## Verification on GitHub Actions

[Run 48079262543](https://github.com/chp0703/assistant-core-team3/actions/runs/48079262543), `pull_request`, head `a37f1d8`. Jobs [`test`](https://github.com/chp0703/assistant-core-team3/actions/runs/48079262543/job/147522503559) and [`docker`](https://github.com/chp0703/assistant-core-team3/actions/runs/48079262543/job/147522932123) both succeeded.

| Step | Result |
| --- | --- |
| Lab 09 checker | passed, so 0 to fix |
| Ruff | passed |
| pytest | 493 passed, 1 warning |
| Lab 07 and Lab 08 practice tests | passed |
| Official red-team | passed, so all cases passed |
| Offline evaluation | ran, table below |
| Build API image and UI image | passed |
| API smoke test (`/health`, `/v1/chat`) | passed |
| Remove the smoke container | passed |

Offline evaluation, 25 cases:

| Path | Correct | Abstain OK | Failed cases |
| --- | --- | --- | --- |
| deterministic | 9/25 | 7/7 | E01 E02 E05–E15 E21–E23 |
| retrieval | 20/25 | 6/7 | E13 E14 E15 E19 E23 |
| llm (stub) | 20/25 | 6/7 | E13 E14 E15 E19 E23 |

The evaluation step exits 0 even when cases fail, so a green step does not mean every case passed. The stub model gives the same result as retrieval alone.

Both images are tagged with `github.sha`. In a `pull_request` run that is GitHub's test merge commit, not the branch head.

The run shows one warning: `actions/checkout@v4` and `actions/setup-python@v5` target Node.js 20 and are forced onto Node.js 24.

## Not verified

- No image was built and no container was run on this computer.
- Required checks on `main`: not inspected. The old check name `Run pytest and Ruff` no longer exists after this change, so the lead needs to set `test` and `docker` as required.
- Screenshot of the checks for the final head: not saved yet.
- The UI image is only built, not started.

## H2

Hùng confirmed doing the assigned reading, chose Factor V and described how the CI applies it. Claude Code checked that description against the code and shortened the wording; Hùng approved the final two sentences in [h2_reflection.md](h2_reflection.md).

## AI assistance

Claude Code wrote the workflow change and this report and ran the local checks, at Hùng's request. Step results come from the GitHub API; Hùng copied the pytest summary and the evaluation table from the job log.
