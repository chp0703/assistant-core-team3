"""Lab 8 Part E: turn YOUR Week-7 failures into regression tests.

Write at least three tests. Each one must:
  - have a name that says what went wrong, e.g. test_empty_sources_does_not_crash_ui
  - FAIL on the old code (check by temporarily undoing your fix), and PASS after the fix.
Use the fixtures `service`, `settings` from conftest.py, or build a TestClient like tests/test_security.py.
"""
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from assistant_core.models import Message
from ui.api_client import ChatResult

APP = str(Path(__file__).resolve().parents[1] / "ui" / "app.py")


def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Goodbye" in service.handle(Message(text="hi")).answer


def test_welcome_guides_users_to_ask_one_question_at_a_time():
    """The visible welcome message explains the current one-question limitation."""
    with patch("ui.api_client.AssistantClient") as client_class:
        client_class.return_value.healthy.return_value = True
        page = AppTest.from_file(APP).run()

    assert not page.exception
    assert "Ask one question at a time." in page.markdown[0].value


def test_thesis_registration_with_118_credits_is_not_eligible(rag_service):
    """A numeric thesis question gets a grounded conclusion, not only a quoted rule."""
    insufficient = rag_service.handle(Message(text="Can I register my thesis with 118 credits?"))
    threshold = rag_service.handle(Message(text="Can I register my thesis with 120 credits?"))

    assert insufficient.answer == (
        "No. 118 credits are insufficient for thesis registration. "
        "You need at least 120 accumulated credits and a cumulative GPA of at least 2.0."
    )
    assert [(source.id, source.title) for source in insufficient.sources] == [
        ("H26#5.3", "5.3 Thesis registration")
    ]
    assert threshold.answer == (
        "120 credits meet the credit minimum for thesis registration, but eligibility also requires "
        "a cumulative GPA of at least 2.0."
    )
    assert threshold.sources == insufficient.sources


def test_negative_feedback_is_available_and_saved():
    """A failed downvote stays retryable and is acknowledged only after it is saved."""
    result = ChatResult(ok=True, answer="Incomplete answer", intent="rule", request_id="req-regression")
    with patch("ui.api_client.AssistantClient") as client_class:
        client = client_class.return_value
        client.healthy.return_value = True
        client.ask.return_value = result
        client.send_feedback.side_effect = [False, True]

        page = AppTest.from_file(APP).run()
        page.chat_input[0].set_value("Can I register my thesis?").run()
        assert "down2" in {button.key for button in page.button}

        page.button(key="down2").click().run()
        assert page.session_state.rated == set()
        assert [toast.value for toast in page.toast] == ["Could not send your feedback. Please try again."]
        assert "down2" in {button.key for button in page.button}

        page.button(key="down2").click().run()

    assert client.send_feedback.call_args_list == [
        (("req-regression", -1),),
        (("req-regression", -1),),
    ]
    assert page.session_state.rated == {"req-regression"}
    assert [toast.value for toast in page.toast] == ["Thanks — we will look at this answer."]
