# Lab 09 — Foundation Contract

## Scope and status

- Owner: Châu Hòa Phát (`chp0703`)
- Phase: Foundation only
- Branch: `feat/lab09-foundation-phat`
- Base: `main` / `v0.8-tested` at `9a796234e7014dd9bafdb9eb84b0f10f12da587b`
- Active application: `assistant_core_lab/`
- Reference materials: `public_materials/lab09/`; these files are not active implementations.
- Foundation does not implement D1–D4, C1–C4, H1, staging, or Final Integration.

The working tree contains the Foundation changes and has not been merged. The `.vscode/` directory present before work remains untouched and unstaged.

## Official material import

`public_materials/lab09/` was imported from the official `CSC10014-at-fit-hcmus/public_materials` snapshot at commit `584e2d8bcbc882eaf462c623fdd31f356560af4d`. The import contains 74 files (114,651 bytes); all 74 Git blob hashes match the official tree, including dotfiles and the empty `starter/ui/__init__.py`. Reference files were not edited. The snapshot SHA is the source of truth for future comparisons; do not overwrite it with a newer snapshot without recording an approved source change.

The team baseline is `main` commit `9a796234e7014dd9bafdb9eb84b0f10f12da587b`. The remote annotated tag `v0.8-tested` peels to the same commit. The repository has no Lab 09 Foundation branch, Issue, or PR on the remote at the time of this contract.

## Ownership and dependency gates

Work proceeds in this order. A member starts implementation after the preceding Foundation or feature PR is merged to `main`; branch protection and merge authority remain with the lead/admin.

| Order | Owner | Branch | Owned work | Gate to start |
|---|---|---|---|---|
| 1 | Phát | `feat/lab09-foundation-phat` | Official snapshot, checker compatibility, environment/dependency contract and blank templates | Lab 08 baseline and tag verified |
| 2 | Hương | `feat/lab09-hello-docker-huong` | Hello API D1–D4 and build-layer exercises | Foundation merged |
| 3 | Hiển | `feat/lab09-api-docker-hien` | API image C1/C2 and image security | Hương merged |
| 4 | Khang | `feat/lab09-compose-kent` | UI image, Compose C3 and persistence | Hiển merged |
| 5 | Hùng | `feat/lab09-ci-hung` | CI C4 and Docker checks | Khang merged |
| 6 | Khôi | `feat/lab09-deployment-khoi` | Independent deployment, H1 and runbook | Hùng merged; required checks verified before H1 |
| 7 | Phát | `feat/lab09-integration-phat` | Final integration, release and submission | Khôi merged |

The next handoff is Hương after the Foundation PR is reviewed and merged. Foundation creates the reference and contract only; it does not implement another owner's Dockerfile, Compose service, CI job, deployment evidence, H1 experiment or release work.

## Shared deployment contract

| Area | Team contract |
|---|---|
| Build context | `assistant_core_lab/` for API and UI; the workflow remains at repository root |
| Local images | API `study-assistant-api:0.9`; UI `study-assistant-ui:0.9` |
| CI images | Tag builds with the actual commit SHA |
| Git release | `v0.9-deploy`; this is distinct from Docker image tags |
| Host ports | API `8000`; UI `8501` |
| Container listeners | API `0.0.0.0:8000`; UI `0.0.0.0:8501` |
| UI to API | Compose service DNS `http://api:8000` |
| API application files | `/app`, including package prompts and knowledge data |
| SQLite | `/data/assistant.db`; Compose named volume `assistant-data:/data` |
| Docker database URL | `sqlite:////data/assistant.db`; Compose must override the local `.env` value |
| Local database URL | `sqlite:///assistant.db`, retained for non-Docker compatibility |
| Required runtime setting | `SESSION_SALT` must be non-empty for API database initialization |
| Local secrets | Random private `SESSION_SALT` and admin key belong in untracked `.env`; never in examples, images, logs or evidence |
| Offline mode | `LLM_PROVIDER=stub`; no external model key is needed for the demo |
| RAG | Existing local default stays `RAG_ENABLED=false`; enable it at runtime for the packaged-data demo |
| UI image dependencies | Khang owns `requirements-ui.txt`; expected pins are `streamlit==1.39.0` and `httpx==0.27.2` |

Do not mount a database volume over `/app/data`. `/data` must be writable by the non-root API user. `docker compose down` keeps the named volume; persistence evidence must not use `down -v`. Build an image and run a container to verify them; a Git tag alone proves neither image exists.

## Compatibility decisions

| ID | Repository finding | Foundation contract / owner |
|---|---|---|
| COMP-01 | The official starter assumes the repository is its project root, while Team 3 nests the application in `assistant_core_lab/`. | Keep the workflow at repository root; Hùng sets its job working directory and pip cache path to `assistant_core_lab/requirements.txt`. |
| COMP-02 | The starter checker resolves application files relative to its own path and expects `.github/workflows/ci.yml` under that root. | Keep application checks rooted at `assistant_core_lab/`; resolve the workflow from the parent repository root. Do not add a nested workflow. |
| COMP-03 | The original checker recognizes `run: pytest` but misses the existing workflow's real `python -m pytest -q` step. | The checker parses the actual root workflow and accepts a direct `pytest` or `python -m pytest` command in a real `jobs.*.steps[*].run` value. Comment-only matches do not count. Hùng keeps a real pytest step. |
| COMP-04 | The checker imports `yaml`, but the active requirements did not directly pin PyYAML. | Pin `PyYAML==6.0.4` in active `requirements.txt`; this is the version available and importable in the verification environment. |
| COMP-05 | `create_app()` requires a non-empty `SESSION_SALT`; the starter smoke command omits it. | Hùng supplies a fake test-only salt in CI. Never reuse it for local user data or staging. |
| COMP-06 | `.env.example` keeps the non-Docker SQLite path, which would override an image default passed with `--env-file`. | Compose explicitly sets the `/data/assistant.db` URL; standalone `docker run --env-file .env` must also override it. |
| COMP-07 | RAG is disabled by default, and the knowledge base and prompts must be present in the API image. | Preserve the application default; Hiển packages the files and enables RAG only for a demo runtime. |
| COMP-08 | The starter README documents endpoints and response fields that do not match Team 3's API. | Retain the existing API schema and contracts; do not copy starter API behavior into the application. |
| COMP-09 | The active ignore file lacked environment variants and SQLite runtime files. | Ignore `.env.*` while explicitly keeping `.env.example`, and ignore database files plus WAL, SHM and journal sidecars. |
| COMP-10 | The starter runbook refers to Git tag `v0.9`, while the course plan names `v0.9-deploy`. | The official runbook template is copied unchanged in Foundation; Khôi updates and verifies its release and rollback instructions. |
| COMP-11 | A smoke-test retry loop can end without a clear failing exit. | Hùng owns a bounded retry that exits nonzero on timeout, asserts health and chat responses, and cleans up its named container. |
| COMP-12 | The existing root workflow runs Lab 07/08 practice and official red-team checks. | Preserve these checks when Hùng adds the Lab 09 jobs; do not replace the workflow with the starter copy. |
| COMP-13 | `eval/compare_paths.py` can exit successfully while reporting imperfect metrics. | Hùng records actual output; exit code zero is not evidence that every case passed. |
| COMP-14 | Required branch-protection context names may change when CI is split into `test` and `docker`. | Hùng and the lead verify the current contexts and make a controlled transition; no protection bypass or dummy check. |
| COMP-15 | A Git release tag does not prove that a matching Docker image exists. | Khôi and Phát record real image IDs/tags and use an actually available known-good image for rollback. |

## Foundation artifacts and owner follow-up

- `requirements.txt` contains the direct PyYAML pin and retains every existing dependency.
- `.env.example` uses placeholders, documents the local database path versus Compose override, requires a locally generated salt, and preserves the offline/default configuration.
- `.gitignore` excludes environment variants and SQLite runtime files while keeping `.env.example` trackable and existing cache/venv rules intact.
- `scripts/check_lab9.py` is a working copy. Its 19 criteria are retained; it reads the real root workflow, recognizes the actual pytest step and does not report the secret check as OK when the Dockerfile is absent.
- `worksheets/deployment_evidence.md`, `worksheets/failed_release.md` and `docs/runbook.md` are copied templates. Evidence rows remain blank for Khôi; the runbook still has a starter `v0.9` reference for Khôi to correct before final deployment handoff.
- Lab 03–08 source, tests, workflow, API/UI code, root README, architecture and existing AI-use log remain unchanged. The existing AI-use log is preserved for Phát's Final Integration phase.

At Foundation, the checker reports **3 OK, 16 to fix**. The remaining checks map to later owners: Hiển's seven API Dockerfile criteria and three `.dockerignore` criteria; Khang's five Compose criteria; and Hùng's CI Docker-build criterion. These are expected dependency work, not Foundation failures to fix on another member's behalf. The final 19 OK state belongs after C1–C4 have been integrated.

## Verification record

Environment: Windows PowerShell host; project virtual environment Python 3.12.2; Ruff 0.6.9; Docker server 29.9.3, Linux/x86_64; Docker Compose 5.7.0. Docker daemon access was verified using an empty temporary Docker config, and `docker run --rm hello-world` completed. This only verifies Docker readiness; no Lab 09 application image was built by Foundation.

| Check | Actual result |
|---|---|
| Official snapshot import | 74/74 source blob hashes match; 74 files, 114,651 bytes |
| `ruff check .` | Passed |
| `python -m pytest -q -ra` | 493 passed; one existing Starlette/AnyIO deprecation warning |
| `python -m pytest -q practice/test_grades_utils.py` | 7 passed |
| From `practice/`: `python -m pytest -q test_hello_streamlit.py` | 4 passed |
| `python redteam/run_redteam.py --report <temporary path>` | Official cases 12/12 passed; the temporary report was removed after reading its summary |
| `python -c "import yaml; print(yaml.__version__)"` | `6.0.4` |
| `python -m pip check` | Reports the pre-existing environment conflict: `jsonschema-path 0.3.4` requires `referencing<0.37.0`, but `referencing 0.37.0` is installed. No unrelated package was changed. |
| `python scripts/check_lab9.py` | 3 OK, 16 to fix, expected before C1–C4 |

The local virtual environment uses system site packages. The `pip check` conflict was present before Foundation edits; it is not a failure introduced by the PyYAML pin. Docker build, API runtime, Compose, UI, feedback persistence and CI image checks have not been claimed as Foundation evidence.

## Homework and handoff status

Phát's Lab 09 H2 remains **PENDING personal reading and confirmation**. The H2 file is not created until Phát chooses a factor, connects it to a verified project detail and confirms the final two English sentences. The handbook allows this reflection to be completed during Final Integration; this contract does not claim that reading or personal reflection is already complete.

Foundation is ready for review after the Issue/PR and final diff are linked. Hương may start G1 after the Foundation PR is merged to `main`. Khôi owns later deployment evidence, failed-release exercise and runbook completion. Phát's separate Final Integration phase remains out of scope here.
