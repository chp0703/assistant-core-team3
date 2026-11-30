"""Lab 08 H1 verification for the AI-assisted parse_credits implementation."""

import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


def test_parse_credits_rejects_empty_input():
    with pytest.raises(InvalidRequest, match="How many credits"):
        parse_credits("")


def test_parse_credits_accepts_zero_as_parser_output():
    assert parse_credits("tuition for 0 credits") == (0, 0)


def test_parse_credits_extracts_a_very_large_count_deterministically():
    assert parse_credits("tuition for 999999999 credits") == (999999999, 0)


def test_parse_credits_supports_vietnamese_regular_and_retake_labels():
    assert parse_credits("Học phí cho 24 tín chỉ và 3 tín chỉ học lại") == (24, 3)


@pytest.mark.parametrize("value", [None, 18, ["18 credits"]])
def test_parse_credits_rejects_unsupported_input_types(value):
    with pytest.raises(TypeError):
        parse_credits(value)  # type: ignore[arg-type]


def test_parse_credits_rejects_ambiguous_credit_information():
    with pytest.raises(InvalidRequest, match="ambiguous"):
        parse_credits("tuition for 18 credits and 20 credits")


def test_parse_credits_handles_a_normal_english_tuition_request():
    assert parse_credits("tuition for 18 credits and 2 retake credits") == (18, 2)
