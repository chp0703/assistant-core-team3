# BUG-KENT-03: Incorrect answers had no negative-feedback path

**Found by:** Nguyễn Trần Minh Khang / Team 3   **Date:** 2026-11-22   **Severity:** minor
**Where:** UI

## Original Week-7 observation

After an incorrect or incomplete answer, the user could only select thumbs-up and could not report the problem.

## Steps to reproduce

1. Run the UI implementation before commit `9e5ed275`.
2. Submit a question that produces an answer.
3. Inspect the rating controls below that answer.

## Expected

A thumbs-down control should submit rating `-1`. A successful submission should be acknowledged; a failed submission should not be reported as saved, and the user should be able to retry.

## Actual

The historical UI displayed only the thumbs-up control. The first feedback implementation also acknowledged feedback without checking whether the HTTP submission succeeded.

## Cause

The thumbs-down branch was left as a TODO. The initial shared rating handler then updated session state and displayed success without using the client's boolean result.

## Fix and regression evidence

PR #72, commit `9e5ed275`, added thumbs-down with rating `-1`. PR #77, commit `3fcf8d6`, made acknowledgement conditional on a successful HTTP response and left the controls available after failure.

The regression test is `test_negative_feedback_is_available_and_saved` in `tests/test_my_regressions.py`. It verifies availability, rating `-1`, no false success on failure, retry availability, and success acknowledgement on the retry.

- Fail before: isolated `9e5ed275^` snapshot, `1 failed`; available button keys were only `None` and `up2`.
- Pass after: current branch, `tests/test_my_regressions.py` completed with `4 passed`.

This UI test mocks the HTTP client and therefore does not claim database persistence. Persistence remains covered separately by `tests/api/test_feedback_persistence.py`.
