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
- Related commit/PR: `f89fa266b63e46e4560327925cc2357fe33a462a`, merged in PR #91.

## Regression coverage enhancement

The validation was extended after PR #91 to cover inputs that the original integer search could misread:

| Input | Behavior before enhancement | Improved behavior |
|---|---|---|
| `thesis with -120 credits` | Interpreted as positive `120` credits | Uses the grounded retrieval fallback without an eligibility conclusion |
| `thesis with 119.120 credits` | Partially extracted `120` credits | Uses the grounded retrieval fallback without an eligibility conclusion |
| `Thesis requires 120 credits, but I have 118 credits` | Silently used the first count, `120` | Treats multiple credit counts as ambiguous and uses the grounded retrieval fallback |

The enhanced parser requires exactly one unsigned integer attached to `credit` or `credits`. Signed, fractional and multiple values do not produce a deterministic eligibility comparison. The fallback still returns the retrieved handbook passage and its citation rather than inventing a conclusion.

The following tests in `tests/test_rag_answerer.py` cover the enhancement:

- `test_thesis_credit_boundaries_use_retrieved_rule_and_preserve_citation` verifies values below, equal to and above a retrieved 130-credit threshold with a retrieved 2.5 GPA requirement.
- `test_invalid_or_ambiguous_thesis_credits_use_grounded_retrieval_fallback` verifies negative, fractional and multiple-count inputs.
- `test_thesis_clarification_is_preserved_when_provider_degrades` verifies the degraded retrieval path.

Existing tests continue to cover retrieval-only responses, citations, weak-evidence abstention, privacy and the three original Week-7 regressions.

- Enhancement fail before: focused tests against the PR #91 implementation completed with `3 failed, 4 passed`; all three invalid or ambiguous inputs produced a misleading 120-credit conclusion.
- Enhancement pass after: the same focused selection completed with `7 passed`.
- Current verification on Python 3.12.13: `tests/test_my_regressions.py` — `4 passed`; `tests/test_h1_kent.py` — `9 passed`; `tests/test_rag_answerer.py` — `32 passed`; full `tests practice` suite — `463 passed, 1 warning`; Ruff — passed; official red-team suite — `12/12 passed`.
- Enhancement tracking: Issue #92; the new pull request is recorded after publication.
