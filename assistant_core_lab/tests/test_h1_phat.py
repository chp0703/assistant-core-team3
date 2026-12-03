"""Lab 08 H1 edge cases for Phat's deterministic intent router."""

import pytest

from assistant_core.models import Intent
from assistant_core.router import route


def test_route_empty_text_falls_back_to_rule_intent() -> None:
    assert route("", set()) is Intent.RULE


def test_route_zero_credit_question_stays_in_fee_intent() -> None:
    assert route("tuition for 0 credits", set()) is Intent.FEE


def test_route_large_text_does_not_masquerade_as_another_intent() -> None:
    assert route("x" * 5000, set()) is Intent.RULE


def test_route_uppercase_vietnamese_fee_is_normalized() -> None:
    assert route("HỌC PHÍ 18 tín chỉ", set()) is Intent.FEE


def test_route_non_string_input_raises_type_error() -> None:
    with pytest.raises(TypeError):
        route(None, set())  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("text", "office_names", "expected"),
    [
        ("  HI! ", set(), Intent.GREETING),
        ("Where is the library?", {"library"}, Intent.OFFICE),
    ],
)
def test_route_normal_controls_remain_deterministic(
    text: str, office_names: set[str], expected: Intent
) -> None:
    assert route(text, office_names) is expected
