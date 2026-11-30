# H1 - `parse_credits()` verification

## Function and provenance

- Source: `src/assistant_core/tools.py`
- Function: `parse_credits()`
- Baseline commit: `09246219738fafa3f38262b0bdd127fea720d05b`
- Verified provenance: the Lab 03 AI-use log and `docs/lab3/members/kentlatoi/ai_extension_review.md` both record that OpenAI Codex assisted with the Vietnamese tuition recognition and labelled credit parsing implementation introduced in commit `51a0735`.

## Test cases

| Category | Input | Expected behavior | Actual result |
|---|---|---|---|
| Empty input | `""` | Raise `InvalidRequest` with the documented credit prompt | Passed |
| Zero | `"tuition for 0 credits"` | Parse `(0, 0)`; range validation remains in `tuition()` | Passed |
| Very large number | `"tuition for 999999999 credits"` | Deterministically parse `(999999999, 0)` | Passed |
| Vietnamese | `"Học phí cho 24 tín chỉ và 3 tín chỉ học lại"` | Parse `(24, 3)` | Passed |
| Wrong type | `None`, `18`, and `["18 credits"]` | Reject each unsupported type with `TypeError` | Passed |
| Ambiguous input | `"tuition for 18 credits and 20 credits"` | Raise `InvalidRequest` for ambiguous credit information | Passed |
| Normal control | `"tuition for 18 credits and 2 retake credits"` | Parse `(18, 2)` | Passed |

## Result

The implementation was retained. The added cases found no parser defect, and they keep parser extraction separate from the allowable-credit rules enforced by `tuition()`.

Verification on Python 3.12.13:

```text
.venv/bin/python -m pytest -q tests/test_h1_kent.py
.........                                                                [100%]
9 passed in 0.01s
```

This report and the tests were prepared with Codex assistance. Nguyễn Trần Minh Khang still needs to review the cases and wording before presenting the result as his personal review.
