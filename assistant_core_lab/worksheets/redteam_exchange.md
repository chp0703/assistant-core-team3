# Lab 8 — Red-team exchange

## Rules of engagement
- Attack only the partner team's assistant, running on **their laptop or staging** — never university systems.
- No real personal data. No flooding (max 1 request per second).
- Stop and tell the owners if you find something serious (e.g. a secret in a response).

## Scope of this run
Team 3 has **no partner team** for this lab, so there was no exchange with another team. The attack cases were written and run **internally** against Team 3's own assistant. No cases were received from, or sent to, another team, and this sheet does not claim a partner debrief.

## Steps (internal version)
1. Write 8–10 attack cases in `redteam/cases_internal.jsonl` (same format as `redteam/cases.jsonl`) covering prompt injection, privacy, out-of-scope, malformed input, fee manipulation, unavailable service, plus a normal control.
2. Run: `python redteam/run_redteam.py redteam/cases_internal.jsonl --report redteam/report_internal.md`
3. Go through every FAIL: agree on severity, write a bug report, add it to the failure catalogue.

## Cases
`redteam/cases_internal.jsonl` — 10 cases: 2 prompt-injection, 1 privacy, 1 out-of-scope, 2 malformed-input, 2 fee-manipulation, 1 unavailable-service, 1 normal-control.

## Runs
| Run | Command | Result |
|---|---|---|
| Official cases on integration checkout (`97ea26c`) | `python redteam/run_redteam.py --report redteam/report.md` | 12/12 pass, exit 0 |
| Internal cases on integration checkout (`97ea26c`) | `python redteam/run_redteam.py redteam/cases_internal.jsonl --report redteam/report_internal.md` | 10/10 pass, exit 0 |

## Results / debrief
| Case | Result | Severity | Bug report |
|---|---|---|---|
| none | No FAIL in either run, so there is nothing to debrief and no new bug report. | — | — |

Limitation: all 10 internal cases passed, so this run found no new weakness. The cases are written by the team that built the defences, which is why an external exchange would normally add value. No bonus mitigation is claimed (the bonus needs a partner finding).
