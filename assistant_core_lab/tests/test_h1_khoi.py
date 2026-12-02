"""Lab 08 H1: prove KnowledgeBase.find_office() with edge cases."""

import pytest

from assistant_core.knowledge import KnowledgeBase, Office

TRAINING = Office("Training Office", "I.101", "Mon-Fri 07:30-16:30")
LIBRARY = Office("Library", "B.201", "Mon-Sat 07:00-20:00")
VIETNAMESE = Office("Phòng Đào tạo", "I.101", "Thứ 2-6 07:30-16:30")


@pytest.fixture
def kb() -> KnowledgeBase:
    return KnowledgeBase(offices=(TRAINING, LIBRARY, VIETNAMESE), rules=())


@pytest.mark.parametrize("question", ["", "   ", "0"])
def test_empty_blank_or_zero_matches_nothing(kb, question):
    assert kb.find_office(question) is None


def test_very_large_input_without_office_name_returns_none_without_crashing(kb):
    assert kb.find_office("x" * 100_000) is None


def test_very_large_input_still_finds_office_name(kb):
    assert kb.find_office("x" * 100_000 + " library " + "y" * 100_000) == LIBRARY


def test_vietnamese_name_matches_case_insensitively(kb):
    assert kb.find_office("PHÒNG ĐÀO TẠO ở đâu?") == VIETNAMESE


def test_vietnamese_without_accents_is_not_matched(kb):
    # Documented limit: casefold only, no accent-insensitive matching.
    assert kb.find_office("phong dao tao o dau") is None


@pytest.mark.parametrize("bad", [None, 0, 42, ["library"]])
def test_non_string_question_is_rejected(kb, bad):
    with pytest.raises(AttributeError):
        kb.find_office(bad)


def test_first_office_in_data_order_wins_when_two_names_occur(kb):
    assert kb.find_office("library or training office?") == TRAINING


def test_no_offices_returns_none():
    assert KnowledgeBase(offices=(), rules=()).find_office("library") is None
