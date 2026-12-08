# Lab 09 — UI Container and Docker Compose

**Member:** Nguyễn Trần Minh Khang (`kentlatoi`)  
**Branch:** `feat/lab09-compose-kent`  
**Issue:** #105  
**Base:** `bc3e5f0`  
**Environment:** macOS Apple Silicon, Docker Desktop Linux ARM64, Docker Engine 29.1.3, Docker Compose v2.40.3-desktop.1

## Implementation

- `requirements-ui.txt` contains only the dependencies needed by the Streamlit UI. `Dockerfile.ui` copies this file before the application sources so dependency installation remains cacheable when source code changes.
- The UI image runs Streamlit as the non-root `appuser` with UID 1000.
- `compose.yaml` defines the API and UI services. The UI reaches the API through Compose service DNS at `http://api:8000` and starts only after the API `/health` check succeeds.
- Private values come from the runtime `.env`; they are not copied into either image. The API uses the explicit container database override `sqlite:////data/assistant.db`.
- The `assistant-data` named volume is mounted at `/data` for SQLite persistence. Published API and UI ports bind only to loopback as a local-demo security adjustment.

## Verification

- Both native ARM64 application images built successfully. The API and UI ran with the expected non-root users, the API reported healthy, and both loopback endpoints returned HTTP 200.
- Compose service DNS and HTTP connectivity from the UI container to `http://api:8000/health` passed.
- Functional cases F01–F09 passed, including the actual `AssistantClient` path. Browser testing returned `9,450,000 VND` for the tuition question, the thesis requirements and `H26#5.3` citation when RAG was enabled, and the expected feedback confirmation.
- Container recreation retained the named volume and the exact original feedback record.
- The verified K6 regression baseline is 493 main tests, 7 Lab 08 practice tests, and 4 Lab 07 Streamlit warm-up tests: 504 non-overlapping tests passed with zero failures and zero skips. Ruff passed.
- The official red-team suite passed 12/12 and the internal suite passed 10/10. `uv pip check` reported all 60 installed packages compatible.
- Configuration, image-content, runtime-security, secret-isolation, and persistence-integrity audits passed. These were configuration and content checks; no external image or dependency vulnerability scanner was run.
- The official Lab 09 checker reported 18 OK and 1 to fix. Its sole remaining failure is the C4 CI image-build criterion assigned to Hùng.

## Persistence evidence

The K5 experiment started with API container `4ad519d148d487b18278f3a7968d3b835579dd47f36a6ec16a0221d02c2bf755` and UI container `d1f3d51ebd4e676985db218df3ca0a9bf6ffb94fde0035ace720eeb6041eae99`. After Compose removed and recreated the containers, their IDs were `488711f35cb0a52f8cae656f425c161d296d511915a8652bc7bc2676c76aa234` and `08bd60a3b024ce2f5ef5b9e83d47eee9054b0127654a707ad3ed1018bf94af31` respectively.

The retained volume was `lab09-kent_assistant-data`, mounted at `/data`, with the database at `/data/assistant.db`. The original synthetic record was feedback ID `1`, request ID `abeeb0cb9972`, rating `1`, comment `lab09-kent-persistence-0a7a535df4`, created at `2026-12-07T16:57:47.616169`.

The container IDs changed while the named volume remained the same. The exact feedback record was retrieved after recreation without repeating the original feedback POST.

## Evidence

- [UI image build](../../evidence/compose/01-ui-build.txt), [runtime](../../evidence/compose/02-ui-runtime.txt), and [image inspection](../../evidence/compose/03-ui-image-inspection.txt)
- [Compose startup](../../evidence/compose/07-compose-startup.txt), [networking](../../evidence/compose/08-compose-networking.txt), and [volume](../../evidence/compose/09-compose-volume.txt)
- [Functional cases F01–F09](../../evidence/compose/11-functional-tests.txt) and [actual UI client integration](../../evidence/compose/12-ui-client-integration.txt)
- [Feedback before recreation](../../evidence/compose/13-feedback-before-recreation.txt), [recreation](../../evidence/compose/14-compose-recreation.txt), [feedback after recreation](../../evidence/compose/15-feedback-after-recreation.txt), and [persistence summary](../../evidence/compose/16-persistence-summary.md)
- [Regression results](../../evidence/compose/20-regression-tests.txt) and [red-team verification](../../evidence/compose/21-redteam-verification.txt)
- [Compose security](../../evidence/compose/22-compose-security.txt), [image security](../../evidence/compose/23-image-security.txt), and [runtime security](../../evidence/compose/24-runtime-security.txt)
- [Persistence integrity](../../evidence/compose/25-persistence-integrity.txt), [final checker](../../evidence/compose/26-final-checker.txt), and [submission audit](../../evidence/compose/27-submission-audit.txt)
- [Tuition interaction](../../evidence/compose/17-ui-chat.png)
- [Handbook citation](../../evidence/compose/18-ui-citations.png)
- [Feedback confirmation](../../evidence/compose/19-ui-feedback.png)

## Limitations

- The main test suite emits one pre-existing Starlette `TestClient` / AnyIO deprecation warning.
- The red-team runs logged failed external LLM attempts before the offline stub-compatible fallback completed successfully; those warnings do not establish successful external LLM calls.
- No external vulnerability scan was performed.
- The remaining checker failure belongs to C4 and is outside Khang's implementation scope.

## H2 and handoff

Khang personally confirmed completing Docker Get Started parts 1–2, GitHub Actions Quickstart, and Twelve-Factor App Factors V and X. He explicitly approved the exact two-sentence [H2 reflection](h2_reflection.md).

For Hùng's C4 handoff, both application images are available through their Dockerfiles and both build contexts are `assistant_core_lab/`. The API health endpoint is `/health`. CI should use actual commit-SHA image tags and provide a non-empty test-only `SESSION_SALT` for API startup while preserving the existing regression and red-team checks. C4 is outside Khang's implementation scope.

Codex assisted with evidence review, browser verification, report drafting, and audit preparation. Nguyễn Trần Minh Khang personally verified the report, confirmed the assigned H2 reading, approved the reflection wording, and remains responsible for reviewing the final submission; no commit or pull request is claimed here.
