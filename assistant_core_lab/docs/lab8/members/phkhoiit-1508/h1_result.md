# H1 - Prove it, or replace it

- Member: Khôi (`phkhoiit-1508`)
- Function: `KnowledgeBase.find_office()` in [knowledge.py](../../../../src/assistant_core/knowledge.py)
- Tests: [test_h1_khoi.py](../../../../tests/test_h1_khoi.py)
- Provenance: the [AI-use log entry of 2026-10-23](../../../ai-use-log.md) ("phkhoiit-1508: Knowledge Layer") lists `src/assistant_core/knowledge.py` among the AI-assisted files. The log names the file, not the individual function.

| Case | Verified behavior |
| --- | --- |
| Empty / blank / zero | `""`, `"   "` and `"0"` return `None` |
| Very large | 100,000 characters without an office name return `None`; with `library` buried inside they still return the Library |
| Vietnamese | `PHÒNG ĐÀO TẠO ở đâu?` matches `Phòng Đào tạo` (casefold) |
| Vietnamese, no accents | `phong dao tao o dau` returns `None` — documented limit, not a defect |
| Wrong type | `None`, `0`, `42` and a list raise `AttributeError` |
| Two names in one question | The first office in data order wins |
| No offices | Returns `None` |

Result: **13 passed** with Python 3.12 (`pytest -q tests/test_h1_khoi.py`); the 3 existing tests in `tests/test_knowledge.py` also pass (16 total). No production change was needed.

Known limitations (not changed): matching is a plain substring test, so accent-insensitive or partial names are not found, and a non-string question fails with `AttributeError` rather than a domain error.
