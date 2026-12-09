# Lab 9 — deployment evidence

- Tester: Phạm Hùng Khôi (`phkhoiit-1508`), who did not write the Docker files
- Date: 2026-12-08 (Asia/Ho_Chi_Minh)
- Machine: Windows 11, linux/amd64 engine, Docker 29.9.2, Compose v5.6.1
- Source: fresh clone of `main` at `3445804`, Compose project `lab09-khoi`

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | Passed. [Build and start log](../docs/lab9/evidence/deployment/01-compose-up.txt). No `study-assistant` image existed before; the `python:3.12-slim` base image was already downloaded. |
| `docker compose ps` shows api healthy | `api` is `healthy`, `ui` is up. [Log](../docs/lab9/evidence/deployment/02-persistence.txt) |
| UI answers a question inside containers | [Thesis question with source](../docs/lab9/evidence/deployment/03-ui-answer.jpg), [tuition 9,450,000 VND](../docs/lab9/evidence/deployment/05-ui-tuition.jpg) |
| Feedback survives `down` + `up -d` | [👍 in the UI](../docs/lab9/evidence/deployment/04-ui-feedback.jpg). Row `id=1`, `request_id=141eefd6dd93`, `rating=1` is the same before and after; both containers have new IDs and mount the same volume. [Log](../docs/lab9/evidence/deployment/02-persistence.txt) |
| CI green on the last PR | [`main` at `3445804`](https://github.com/chp0703/assistant-core-team3/actions/runs/48100012090), [PR #110 at `e9ff6f7`](https://github.com/chp0703/assistant-core-team3/actions/runs/48110297186) |
| image tags used for this release (e.g. 0.9) | `study-assistant-api:0.9` (`6117331b5fed`), `study-assistant-ui:0.9` (`f1a3597d777f`), also tagged `:3445804` |
| where the secrets live (not in the repo!) | In `assistant_core_lab/.env` on the machine that runs Compose, ignored by Git and Docker. CI uses a throwaway test salt. |
| (if deployed) public / staging URL | Not attempted. The ports are bound to `127.0.0.1` only. |
