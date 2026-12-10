# Lab 09 — final integration verification

**Status:** Phase 7 integration for PR [#112](https://github.com/chp0703/assistant-core-team3/pull/112), branch `feat/lab09-integration-phat`. The review-fix head `368f478c8478a00eba4b2b2a007809c647f87bcf` passed [CI run #186](https://github.com/chp0703/assistant-core-team3/actions/runs/48457521299). The PR's Checks tab shows the latest run for any follow-up documentation update. The final merge SHA is intentionally not recorded here to avoid a self-reference.

## Merge and source audit

The first six phases have merged to `main` in order. Phase 7 is this integration PR.

| Phase / owner | Issue | PR and merge commit | Deliverables and evidence |
|---|---|---|---|
| 1 — Phát, Foundation | [#99](https://github.com/chp0703/assistant-core-team3/issues/99) | [#100](https://github.com/chp0703/assistant-core-team3/pull/100) · [`247ef208`](https://github.com/chp0703/assistant-core-team3/commit/247ef20891939a66e6b49fbb1361110f413e1d58) | Pinned materials import, checker and Foundation contract |
| 2 — Hương, D1–D4 | [#101](https://github.com/chp0703/assistant-core-team3/issues/101) | [#102](https://github.com/chp0703/assistant-core-team3/pull/102) · [`56706cf`](https://github.com/chp0703/assistant-core-team3/commit/56706cf03fc28bd005654d577b6eedf541d9fe75) | [Build, run and layer evidence](evidence/hello-docker/) |
| 3 — Hiển, C1/C2 | [#103](https://github.com/chp0703/assistant-core-team3/issues/103) | [#104](https://github.com/chp0703/assistant-core-team3/pull/104) · [`bc3e5f0`](https://github.com/chp0703/assistant-core-team3/commit/bc3e5f0712807f143e540054c665df5113eab486) | [API image verification](evidence/api/verification.log) |
| 4 — Khang, UI and C3 | [#105](https://github.com/chp0703/assistant-core-team3/issues/105) | [#106](https://github.com/chp0703/assistant-core-team3/pull/106) · [`763d705`](https://github.com/chp0703/assistant-core-team3/commit/763d7051db5950fb8acc69323f39bd14dbefaa2a) | [Compose, UI and persistence evidence](evidence/compose/) |
| 5 — Hùng, C4 | [#107](https://github.com/chp0703/assistant-core-team3/issues/107) | [#108](https://github.com/chp0703/assistant-core-team3/pull/108) · [`3445804`](https://github.com/chp0703/assistant-core-team3/commit/344580481d0034bd14ab2fb5b1707af8cc98625e) | [Required-check evidence](evidence/ci/01-required-checks.txt) |
| 6 — Khôi, deployment and H1 | [#109](https://github.com/chp0703/assistant-core-team3/issues/109) | [#111](https://github.com/chp0703/assistant-core-team3/pull/111) · [`5980ada`](https://github.com/chp0703/assistant-core-team3/commit/5980ada98c0b09fa1ab000826de0ae328b05e6de) | [Deployment worksheet](../../worksheets/deployment_evidence.md), [failed-release worksheet](../../worksheets/failed_release.md), [runbook](../runbook.md) |
| 7 — Phát, final integration | Issue not yet created; see note below | [#112](https://github.com/chp0703/assistant-core-team3/pull/112) · branch `feat/lab09-integration-phat` | This report, README and architecture integration |

The H1 experiment [#110](https://github.com/chp0703/assistant-core-team3/pull/110) is closed without merging. The red run failed `test` and skipped `docker`; restoration passed both checks. The official reference import contains 74 files from snapshot [`584e2d8bcbc882eaf462c623fdd31f356560af4d`](https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/584e2d8bcbc882eaf462c623fdd31f356560af4d/lab09). The prior `v0.8-tested` tag remains at `9a796234e7014dd9bafdb9eb84b0f10f12da587b`.

## Rubric evidence

| Criterion | Evidence | Status |
|---|---|---|
| D1–D4 Hello API | [PR #102](https://github.com/chp0703/assistant-core-team3/pull/102); image runs, endpoints, two containers and layer exercises recorded | Complete |
| C1/C2 API image and checker | [PR #104](https://github.com/chp0703/assistant-core-team3/pull/104); non-root API, health/chat, packaged data and build-context checks recorded | Complete |
| C3 UI, Compose and persistence | [PR #106](https://github.com/chp0703/assistant-core-team3/pull/106); actual UI/API interaction and feedback persistence after container recreation recorded | Complete |
| C4 CI and required checks | Main CI [run #184](https://github.com/chp0703/assistant-core-team3/actions/runs/48288383678) passed both jobs; [ruleset evidence](evidence/ci/01-required-checks.txt) records `test` and `docker` as required | Complete on verified main SHA |
| H1 failed release | [Red run](https://github.com/chp0703/assistant-core-team3/actions/runs/48109941488), [green run](https://github.com/chp0703/assistant-core-team3/actions/runs/48110297186), and [worksheet](../../worksheets/failed_release.md) | Complete |
| H2 reflections | [Phát](members/chp0703/h2_reflection.md), [Hương](members/thanhhuong107/h2_reflection.md), [Hiển](members/AIVIETNAM-AIO-TheHien/h2_reflection.md), [Khang](members/kentlatoi/h2_reflection.md), [Hùng](members/dmh612/h2_reflection.md), [Khôi](members/phkhoiit-1508/h2_reflection.md) each contain two English sentences. Phát's PR #100 records his reading/reflection complete. Hương, Khang, Hùng and Khôi have explicit reading/wording confirmations. Hiển's wording is present; his reading confirmation was not explicit in the checked records. | Texts present; Hiển confirmation to verify |
| Staging bonus | No staging deployment or URL is claimed. | Not attempted |

Khôi's independent fresh-clone run used `main` at `3445804`. The application and Compose runtime files were unchanged by later merges, so that evidence applies to this integration base. His rollback rehearsal reused the same image ID; it verifies the command flow and retained data, not restoration of a different older release image.

## Candidate and verification

| Field | Verified value |
|---|---|
| Candidate branch / PR | `feat/lab09-integration-phat`, [PR #112](https://github.com/chp0703/assistant-core-team3/pull/112); latest head and checks are shown on the PR |
| Initial PR candidate | `b80df816c22796509c6728e87fc76d84cf3971bf`; [run #185](https://github.com/chp0703/assistant-core-team3/actions/runs/48346991118) passed `test` and `docker` |
| Review-fix candidate | `368f478c8478a00eba4b2b2a007809c647f87bcf`; [run #186](https://github.com/chp0703/assistant-core-team3/actions/runs/48457521299) passed `test` and `docker` |
| Latest main base | [`5980ada98c0b09fa1ab000826de0ae328b05e6de`](https://github.com/chp0703/assistant-core-team3/commit/5980ada98c0b09fa1ab000826de0ae328b05e6de), merge of PR #111 |
| Latest main CI on that base | [Run #184](https://github.com/chp0703/assistant-core-team3/actions/runs/48288383678), both jobs passed |
| Imported reference | `584e2d8bcbc882eaf462c623fdd31f356560af4d`, 74 files |
| Checker / Ruff | 19 OK, 0 to fix / passed (Ruff 0.6.9) |
| Tests | 493 pytest; 4 Lab 07 practice; 7 Lab 08 practice |
| Red-team | Official 12/12; internal 10/10 |
| Offline evaluation | deterministic 9/25; retrieval 20/25; stub 20/25. CI reports metrics but does not fail for missed cases. |
| API/UI image IDs from Khôi's fresh clone at `3445804` | `study-assistant-api:0.9` — `6117331b5fed`; `study-assistant-ui:0.9` — `f1a3597d777f` |
| CI image tags | `study-assistant-api:${{ github.sha }}` and `study-assistant-ui:${{ github.sha }}`; CI builds and smoke-tests but does not publish images |
| Independent deployment / persistence | Khôi on Windows 11, Docker 29.9.2, Compose 5.6.1; same feedback row survived container recreation. See [worksheet](../../worksheets/deployment_evidence.md). |
| Required checks | Ruleset evidence requires `test` and `docker`; see [captured rules](evidence/ci/01-required-checks.txt) |
| H1 red/green | [Red #48109941488](https://github.com/chp0703/assistant-core-team3/actions/runs/48109941488); [green #48110297186](https://github.com/chp0703/assistant-core-team3/actions/runs/48110297186) |
| H2 | Six files listed above; one reading confirmation remains to verify |
| Final main CI / tag / LMS | Await integration merge; tag and LMS submission are not recorded yet |

The local Docker CLI is installed, but this workstation could not connect to the Docker daemon. No local image or Compose run is claimed. Docker acceptance is supported by CI and member evidence. This integration branch changes documentation only.

## Release and submission

- Phase 7 Issue is still needed. An attempt to create it through the connected GitHub integration was rejected with `403 Resource not accessible by integration`; create `[Lab 09] Final integration and deployment release readiness` and add `Closes #<issue>` to PR #112 when the issue number is available.
- `v0.9-deploy` was absent when checked on 2026-12-09. Create it only after PR #112 is merged and CI passes on the exact final `main` commit; do not tag this feature branch.
- The staging bonus was not attempted. CI does not publish images to a registry.
- LMS submission is not recorded. The authorized submitter should include the final PR, main CI, H1/H2 evidence and release tag link.
