# Lab 9 homework — simulate a failed release

Branch `test/failed-release`, from `main` at `3445804`. Pull request [#110](https://github.com/chp0703/assistant-core-team3/pull/110), closed without merging.

The break: in [`tests/test_my_regressions.py`](../tests/test_my_regressions.py) the expected word `"Hello"` was changed to `"Goodbye"` (commit [`3e76355`](https://github.com/chp0703/assistant-core-team3/commit/3e7635586bf5aa1f53d3b251c471024d7115e0d1)).

| Question | Your answer |
|---|---|
| Which job failed? At which step? | Job `test`, step `Run unit tests with pytest`: 1 failed, 492 passed. [Red run](https://github.com/chp0703/assistant-core-team3/actions/runs/48109941488) |
| Paste the key error line from the log | `FAILED tests/test_my_regressions.py::test_example_greeting_still_works - AssertionError: assert 'Goodbye' in 'Hello! I can help with offices, fees and rules.'` |
| Did the `docker` job run? Why / why not? | No, it was skipped. It declares `needs: test`, and `test` failed. |
| Could this change be merged with branch protection on? | No. `main` requires `test` and `docker`, and GitHub reported the pull request as `BLOCKED`. No merge was attempted. |
| How did you fix it (commit link)? | Restored the file from `main` in [`e9ff6f7`](https://github.com/chp0703/assistant-core-team3/commit/e9ff6f77eb82b1b75517f5d1a78e4ea8152244ca). The branch then had no diff against `main`, both jobs passed ([green run](https://github.com/chp0703/assistant-core-team3/actions/runs/48110297186)) and the pull request became `CLEAN`. |

Red run:

![Red run: test failed, docker skipped](../docs/lab9/evidence/failed-release/01-ci-red.jpg)

Green run after the fix:

![Green run: test and docker passed](../docs/lab9/evidence/failed-release/02-ci-green.jpg)

Log excerpt: [03-red-log.txt](../docs/lab9/evidence/failed-release/03-red-log.txt)
