# Lab 09 — Hello API in Docker

- Member: `thanhhuong107`
- Branch: `feat/lab09-hello-docker-huong`
- Baseline: `main` at `247ef20891939a66e6b49fbb1361110f413e1d58` after Foundation #100
- Verification commit: `f09d9c4` (practice source)
- Starter snapshot: `584e2d8bcbc882eaf462c623fdd31f356560af4d`
- Environment: macOS 27.2.1 (arm64), Docker Desktop 29.9.3, Compose 5.7.0, Python 3.12.16 for the regression checks
- Tracking: [Issue #101](https://github.com/chp0703/assistant-core-team3/issues/101)

## D1–D4

The warm-up lives in `assistant_core_lab/practice/hello-docker/`. The Dockerfile uses
`python:3.12-slim` (D1), copies and installs the pinned requirements before the application
(D2), copies `hello_api.py` (D3), and starts Uvicorn on `0.0.0.0:8000` (D4).
`EXPOSE` documents container port 8000. A `-p` mapping publishes it on the host.
Host port 8000 was occupied, so the practice containers used localhost ports 8001–8003.

From `assistant_core_lab/practice/hello-docker/`:

```sh
docker build --progress=plain -t hello-api:1.0 .
docker run -d --rm --name lab09-hello-v10 -p 127.0.0.1:8001:8000 hello-api:1.0
curl -fsS http://127.0.0.1:8001/hello/Lan
curl -fsS 'http://127.0.0.1:8001/square?n=7'
curl -fsS -X POST http://127.0.0.1:8001/add -H 'Content-Type: application/json' -d '{"a":2,"b":3}'
```

All three requests returned HTTP 200 with the expected greeting, square of 49, and sum of 5.0.
The Swagger UI also loaded at `/docs`.

## Mini-exercises

| Exercise | What ran | Observed result |
| --- | --- | --- |
| Two containers | Start a second `hello-api:1.0` with host port 8002 while 8001 is running | Both containers had the same image ID and returned `Hello, Lan!` |
| Greeting change | Edit the greeting in an exercise copy, build `hello-api:1.1`, and run on host port 8003 | v1.1 returned `Hello from Docker v1.1, Lan!` and v1.0 still returned `Hello, Lan!`; the dependency layers were cached when only the source changed |
| Unchanged rebuild | Build `hello-api:1.1` again using the same inputs | The workdir, dependency copy/install, and source copy steps all reported `CACHED` |
| Requirements change | Add a comment in the exercise copy and build `hello-api:1.1-deps-exercise` | The workdir was cached. Requirements copy, dependency install, and source copy ran again because the changed requirements file invalidated its layer and the downstream layers |

The committed source keeps the original greeting and the original dependency pins. v1.1
and the requirements experiment were built from a temporary copy. A final v1.0 build
and new container returned `Hello, Lan!` with HTTP 200. All lab containers were stopped.

## Evidence

- [Initial build output](../../evidence/hello-docker/01-build.txt)
- [Live containers and HTTP results](../../evidence/hello-docker/02-running.txt)
- [Greeting in the browser](../../evidence/hello-docker/03-hello-response.png)
- [Swagger UI in the browser](../../evidence/hello-docker/04-swagger-docs.png)
- [Version comparison, cache evidence and final rebuild](../../evidence/hello-docker/05-layer-exercises.txt)

## Regression and handoff

- `python -m pytest -q -p no:cacheprovider tests practice` passed 504 tests, including the
  existing practice tests, with one existing Starlette/AnyIO deprecation warning.
- Ruff passed and `pip check` reported no broken requirements in the local dependency set.
- `python scripts/check_lab9.py` reported 3 OK and 16 to fix. This matches Foundation;
  the remaining criteria are for the production Dockerfile, Compose and Docker CI.
- Codex assisted with the warm-up, evidence collection and report.

## H2

Hương confirmed that she personally completed the assigned reading and approved
the two English sentences in the [Factor V reflection](h2_reflection.md).
Codex helped phrase the reflection using the verified two-container exercise.
