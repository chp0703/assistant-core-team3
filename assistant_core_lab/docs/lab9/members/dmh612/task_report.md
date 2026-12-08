# Lab 09 — CI with Docker builds and smoke checks (C4)

- Member: Đặng Minh Hùng (`dmh612`)
- Branch: `feat/lab09-ci-hung`, from `main` at `763d705` (after PR #106)
- Workflow commit: `1b3d3c8`
- Status: **not verified on GitHub Actions yet**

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

## Not verified

- Ruff, pytest, practice tests, red-team and evaluation were not run locally for this change.
- No image was built and no container was run.
- No GitHub Actions run, evaluation metrics, run links or screenshots yet.
- Required checks on `main`: not inspected. The old check name `Run pytest and Ruff` no longer exists after this change, so the lead may need to update branch protection to `test` and `docker`.
- The UI image is only built, not started.

## H2

Pending. `h2_reflection.md` will be added after Hùng has done the assigned reading and confirmed the wording.

## AI assistance

Claude Code wrote the workflow change and this report and ran the checks above, at Hùng's request.
