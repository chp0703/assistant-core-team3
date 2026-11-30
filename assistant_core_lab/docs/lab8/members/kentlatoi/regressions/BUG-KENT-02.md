# BUG-KENT-02: Thesis rule lacked an eligibility conclusion

**Found by:** Nguyễn Trần Minh Khang / Team 3   **Date:** 2026-11-22   **Severity:** major
**Where:** retrieval / AI

## Original Week-7 observation

For `thesis 118 credits`, the Assistant returned the handbook rule but did not explicitly say that 118 credits were insufficient.

## Steps to reproduce

1. Create the service with the existing `rag_service` fixture configuration.
2. Submit `Can I register my thesis with 118 credits?`.
3. Inspect the answer and cited source.

## Expected

The answer should state that 118 credits are insufficient, retain the 120-credit minimum and 2.0 GPA requirement, and cite `H26#5.3`. A 120-credit input must not be described as automatically eligible because the GPA requirement still applies.

## Actual

At baseline `09246219738fafa3f38262b0bdd127fea720d05b`, the answer was: `According to 5.3 Thesis registration: Students may register a thesis when they have at least 120 accumulated credits and a cumulative GPA of at least 2.0.` The citation was correct, but the conclusion was missing.

## Cause

`RagAnswerer` passed the retrieved passage to the offline stub LLM, whose grounded template quoted the rule without comparing the submitted credit count to the retrieved minimum.

## Fix and regression evidence

`RagAnswerer` now recognizes a numeric thesis-credit question only after retrieving a matching thesis rule, extracts the minimum and GPA from that rule, and returns a deterministic comparison with the original citation. It does not hardcode the exact Week-7 phrase or add eligibility rules.

The regression test is `test_thesis_registration_with_118_credits_is_not_eligible` in `tests/test_my_regressions.py`.

- Fail before: isolated `0924621` snapshot, `1 failed`; the answer began with `According to` instead of the required conclusion.
- Pass after: current branch, `tests/test_my_regressions.py` completed with `4 passed`.
- Related commit/PR: pending publication from `feat/lab08-regression-kent`; no identifier is claimed before it exists.
