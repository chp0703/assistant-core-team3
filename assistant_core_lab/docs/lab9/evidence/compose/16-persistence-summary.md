# K5 persistence summary

Date: 2026-12-08 (Asia/Ho_Chi_Minh)  
Compose project: `lab09-kent`

| Item | Before removal | After persistence recreation |
|---|---|---|
| API container ID | `4ad519d148d487b18278f3a7968d3b835579dd47f36a6ec16a0221d02c2bf755` | `488711f35cb0a52f8cae656f425c161d296d511915a8652bc7bc2676c76aa234` |
| UI container ID | `d1f3d51ebd4e676985db218df3ca0a9bf6ffb94fde0035ace720eeb6041eae99` | `08bd60a3b024ce2f5ef5b9e83d47eee9054b0127654a707ad3ed1018bf94af31` |
| Named volume | `lab09-kent_assistant-data` | `lab09-kent_assistant-data` |
| Volume creation | `2026-12-07T16:50:50Z` | `2026-12-07T16:50:50Z` |
| Feedback ID | `1` | `1` |
| Request ID | `abeeb0cb9972` | `abeeb0cb9972` |
| Rating | `1` | `1` |
| Comment | `lab09-kent-persistence-0a7a535df4` | `lab09-kent-persistence-0a7a535df4` |
| Created at | `2026-12-07T16:57:47.616169` | `2026-12-07T16:57:47.616169` |

## Verdict

Persistence passed. Compose removed both original containers, retained the named
volume, created containers with different IDs, remounted the same volume at
`/data`, and returned the exact original feedback record without reposting it.

## Runtime restoration

The stack was subsequently reconciled with the original `compose.yaml` using
`--force-recreate`. Final runtime values are `RAG_ENABLED=false`,
`LLM_PROVIDER=stub`, and `DATABASE_URL=sqlite:////data/assistant.db`. The final
containers remain running and healthy, the same volume remains mounted, and the
target feedback still exists.
