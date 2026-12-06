# Lab 09 — Assistant API Docker image

**Member:** Huỳnh Nguyễn Thế Hiển (`AIVIETNAM-AIO-TheHien`)
**Branch:** `feat/lab09-api-docker-hien`
**Issue:** #103
**Base:** `56706cf` after Foundation #100 and Hello Docker #102
**Verified code:** `10c46fb63ff9ccb77482d1f8ce60b459b2864d87`
**Environment:** Windows + Docker Desktop Linux Engine 29.9.3 (x86_64), Compose 5.7.0, container Python 3.12.16, 2026-12-06 UTC+07:00

## Implementation

- C1 copies and installs `requirements.txt` before copying the application. The image explicitly copies `pyproject.toml`, `src/`, and `data/`, and installs the API package and its prompt resources.
- C2 starts the existing Uvicorn factory on port 8000, probes `/health`, and runs as `appuser` with write access to `/data`.
- The build context excludes environment files, virtual environments, caches, tests, and local SQLite files and sidecars. The image accepts the SQLite URL and the session salt at runtime.

## Verification

| Check | Result |
|---|---|
| `docker build -t study-assistant-api:0.9 .` from `assistant_core_lab/` | Exit 0. Image ID `sha256:cfe6596bad0fc3d011efc1b24c54da2901d9a0cf25893e4e16185e817e2f1fca`. |
| Standalone API | Docker reported `healthy`. `GET /health` returned HTTP 200. Chat returned a greeting and request ID, the expected fee of 9,450,000 VND, a thesis registration answer citing `H26#5.3`, and the expected refusal for the synthetic regression case. |
| Runtime files and permissions | UID 1000. The knowledge base and installed `answer_v1.txt` were readable. SQLite created writable `/data/assistant.db` even with a local DB path in the test env file because the explicit runtime override took precedence. `/app/.env` and `/app/.venv` were absent. |
| Synthetic build-context audit | A control file passed through `COPY data/`. Nested dummy env files, a virtual environment, a DB file, and WAL, SHM, and journal sidecars were excluded. |
| `python scripts/check_lab9.py` | 10/10 API image and ignore checks passed. Overall: 13 OK, 6 to fix (exit 1), with five Compose checks and one Docker CI check awaiting C3/C4. |
| Python checks | Pip check and Ruff passed. Pytest: 493 passed with one Starlette/AnyIO deprecation warning. Grade and Streamlit warm-up tests: 7 and 4 passed. |
| Offline red-team and evaluation | Official 12/12 and internal 10/10. Evaluation: deterministic 9/25, retrieval 20/25, stub 20/25. Retrieval and stub missed E13, E14, E15, E19, and E23. |

[Terminal evidence](../../evidence/api/verification.log)

## H2 and handoff

[H2 reflection](h2_reflection.md) contains the wording supplied by Hiển. Antigravity helped generate the initial Docker files. Codex reviewed them and ran the checks recorded above.

Compose should build the API from `assistant_core_lab/`, use `http://api:8000` from the UI, pass a non-empty `SESSION_SALT`, and mount the named volume at `/data`. Set `DATABASE_URL=sqlite:////data/assistant.db` explicitly when using an env file. The standalone test used a temporary loopback port, a test salt, `LLM_PROVIDER=stub`, and `RAG_ENABLED=true`. Named-volume persistence is the C3 acceptance check.
