# BUG-KENT-01: Multi-question limitation was not explained

**Found by:** Nguyễn Trần Minh Khang / Team 3   **Date:** 2026-11-22   **Severity:** major
**Where:** UI

## Original Week-7 observation

The user asked, `Can I register my thesis with 118 credits, and where do I replace a lost student card?` The reply covered only the student-card question, with no indication that the thesis question had been skipped.

## Steps to reproduce

1. Run the Lab 07 UI implementation before commit `9ba1724`.
2. Open the page and read the welcome message.
3. Ask the two-part question above.

## Expected

The current limited UI should tell users to ask one question at a time. This mitigation does not claim that the Assistant can answer multiple questions in one request.

## Actual

The historical welcome message did not disclose the limitation, and the reply answered only the student-card part.

## Cause

The retrieval flow selected one best-matching passage, while the UI offered no guidance that a compound request could be partially answered.

## Fix and regression evidence

Commit `9ba1724` in PR #74 added the user-visible sentence `Ask one question at a time.` The regression test is `test_welcome_guides_users_to_ask_one_question_at_a_time` in `tests/test_my_regressions.py`; it renders the Streamlit page and checks the displayed welcome content.

- Fail before: isolated `9ba1724^` snapshot, `1 failed`; the rendered message lacked the sentence.
- Pass after: current branch, `tests/test_my_regressions.py` completed with `4 passed`.

The remaining limitation is intentional and explicit: the Assistant still does not split or fully answer compound questions.
