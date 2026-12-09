# Runbook — Study Assistant

All commands run in `assistant_core_lab/`.

## Start (local, with Docker)
1. Create `.env` if there is none. This keeps an existing file; never commit it.
```
[ -f .env ] || cp .env.example .env                            # Git Bash, Linux, macOS
if (!(Test-Path .env)) { Copy-Item .env.example .env }         # PowerShell
```
2. Before starting, set in `.env`:
   - `SESSION_SALT` and `API_ADMIN_KEY`: your own random values (`python -c "import secrets; print(secrets.token_hex(16))"`).
   - `RAG_ENABLED=true` for handbook answers with sources. `LLM_PROVIDER=stub` needs no model key.
3. Start and manage the stack:
```
docker compose up --build -d  # UI http://localhost:8501, API http://localhost:8000/docs
docker compose logs -f api    # follow API logs
docker compose down           # stop; the database volume is kept
```

The Compose project name decides which database volume is used (`<project>_assistant-data`). It defaults to the folder name. If you deploy with `-p <project>`, add the same `-p <project>` to every `docker compose` command in this runbook.

`docker compose down -v` also deletes the volume, so all stored feedback is lost.

## Start (without Docker)
```
pip install -r requirements.txt && pip install -e .
uvicorn assistant_api.main:create_app --factory       # terminal 1
streamlit run ui/app.py                               # terminal 2
```

## Health
| Check | Command | Healthy |
|---|---|---|
| API alive | `curl http://localhost:8000/health` | `{"status":"ok",...}` |
| UI alive | `curl http://localhost:8501/_stcore/health` | `ok` |
| Containers | `docker compose ps` | `api` is `healthy`, `ui` is up |
| Real answer | ask "Can I register my thesis with 118 credits?" in the UI | says 118 credits are not enough and shows a source |

Feedback is listed with `GET /v1/feedback` and the header `X-API-Key: <API_ADMIN_KEY>`.

## Common problems
| Symptom | Likely cause | Action |
|---|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktop is not running | start it and wait |
| `port is already allocated` | something else uses 8000 or 8501 | `docker ps`, stop only your own process |
| API exits at start | `SESSION_SALT` is empty | set it in `.env`, then `docker compose up -d` |
| UI says backend not reachable | API not healthy, or wrong `ASSISTANT_API_URL` | `docker compose ps`, `docker compose logs api`; inside Compose the URL is `http://api:8000` |
| Handbook answers have no section source such as `H26#5.3` | `RAG_ENABLED=false` | set `true`, then `docker compose up -d` |
| `permission denied` on the database | `/data` is not owned by `appuser` | check the mount and the Dockerfile; do not run as root |
| `test_cli_rule_displays_source` fails locally | a demo `.env` with `RAG_ENABLED=true` is in the folder | run the tests without that `.env` |

## Release and rollback
Build, release and run are separate steps:

- **Build:** CI builds both images from each commit, tagged with the commit SHA. CI does not push them to a registry, so build on the machine that runs the service.
- **Release:** version `0.9` is the images plus that machine's `.env`. The Git tag is `v0.9-deploy`, created only after CI on `main` is green.
- **Run:** `docker compose up -d` starts `study-assistant-api:0.9` and `study-assistant-ui:0.9`.

After building a release, keep a second tag with its commit so it can be restored:
```
docker tag study-assistant-api:0.9 study-assistant-api:<commit>
docker tag study-assistant-ui:0.9  study-assistant-ui:<commit>
```

**Rollback** when `/health` or the real answer check fails.

Use the project name of the running deployment, also when you work from another clone (that clone needs the same `.env`). With a different name, Compose creates a new volume and the app shows an empty database, although the old volume still exists. The volume names show which projects have data:
```
docker volume ls --filter name=assistant-data    # <project>_assistant-data
```
Before rolling back, check that the old code can read the current database, and note one existing feedback row (`id`, `request_id`, `rating`):
```
curl -H "X-API-Key: <API_ADMIN_KEY>" http://localhost:8000/v1/feedback
```
Then restore the images:
```
docker images "study-assistant-*"      # confirm the known-good tag exists
docker tag study-assistant-api:<good> study-assistant-api:0.9
docker tag study-assistant-ui:<good>  study-assistant-ui:0.9
docker compose -p <project> up -d --no-build --force-recreate
```
Confirm the rollback:

1. Repeat the health checks above (use `docker compose -p <project> ps`).
2. Ask "Can I register my thesis with 118 credits?" and check that the answer cites `H26#5.3` (needs `RAG_ENABLED=true`).
3. List the feedback again and check that the row you noted is unchanged.

**Limit of the evidence:** the [rehearsal](lab9/evidence/deployment/07-rollback-rehearsal.txt) used two tags of the same image ID and its chat check was only `hi`. It shows that the commands run and keep the feedback, not that a different older release has been restored.

If the image no longer exists, check out the last good commit in a clean clone and run `docker compose -p <project> up --build -d`. Lab 08 had no container images, so there is no `0.8` image to return to.

Fix the code afterwards with a revert or a new pull request; that is separate from restoring the running service.

## Secrets
- `.env` on the machine that runs the service; GitHub **Actions secrets** for CI if a real key is ever needed.
- Never in the image, the repository, logs or screenshots.

## Environments
Only local development is deployed. There is no staging or production server, and the Compose ports are bound to `127.0.0.1`.
