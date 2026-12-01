"""Lab 08 H1: edge cases for the AI-assisted CLI entry point, assistant_core.__main__.main().

test_cli.py already runs the CLI as a subprocess. These tests call main() directly with a fake
service, so they can also check what the service received and whether it was built at all.
"""

import io
import json
import sys
from unittest.mock import Mock

import pytest

from assistant_core import __main__ as cli
from assistant_core.models import Intent, Message, Response, Source


@pytest.fixture
def service(monkeypatch, settings):
    """Replace startup so that no .env file is read and the global logger is left alone."""
    fake = Mock()
    fake.handle.return_value = Response(answer="ok", intent=Intent.UNKNOWN)
    fake.create = Mock(return_value=fake)
    monkeypatch.setattr(cli, "load_settings", lambda: settings)
    monkeypatch.setattr(cli, "setup_logging", lambda level: None)
    monkeypatch.setattr(cli, "create_service", fake.create)
    return fake


@pytest.mark.parametrize(
    "argv",
    [
        pytest.param(["   "], id="empty"),
        pytest.param(["x" * 2001], id="large"),
        pytest.param(["x" * 1000, "y" * 1000], id="large-after-joining-words"),
    ],
)
def test_invalid_message_returns_2_without_building_the_service(service, capsys, argv):
    assert cli.main(argv) == 2
    out, err = capsys.readouterr()
    assert out == "" and err == "Invalid message: use 1 to 2000 characters containing non-whitespace text.\n"
    service.create.assert_not_called()


def test_exactly_2000_characters_reaches_the_service(service):
    assert cli.main(["x" * 2000]) == 0
    assert len(service.handle.call_args.args[0].text) == 2000


def test_zero_is_a_normal_message(service, capsys):
    assert cli.main(["0"]) == 0
    service.handle.assert_called_once_with(Message(text="0", session_id="local"))
    assert capsys.readouterr().out == "ok\n"


def test_vietnamese_json_keeps_unicode_and_the_response_schema(service, capsys):
    reply = Response(
        answer="Học phí của bạn là 8,100,000 VND.",
        intent=Intent.FEE,
        sources=[Source(id="S1", title="Quy định học phí")],
    )
    service.handle.return_value = reply

    assert cli.main(["học phí 18 tín chỉ", "--json"]) == 0

    out = capsys.readouterr().out
    assert "Học phí" in out and "\\u" not in out  # real characters, not escapes
    assert json.loads(out) == reply.model_dump(mode="json")
    assert service.handle.call_args.args[0].text == "học phí 18 tín chỉ"


def test_integer_argument_raises_type_error(service):
    """main() is typed list[str]; argparse rejects other types before any service is built."""
    with pytest.raises(TypeError):
        cli.main([123])  # type: ignore[list-item]
    service.create.assert_not_called()


def test_unknown_flag_exits_2_with_usage(service, capsys):
    with pytest.raises(SystemExit) as exit_info:
        cli.main(["hi", "--bogus"])
    assert exit_info.value.code == 2
    assert "usage:" in capsys.readouterr().err
    service.create.assert_not_called()


@pytest.mark.parametrize("flags", [[], ["--json"]], ids=["text", "json"])
def test_normal_message_prints_answer_and_sources_but_no_secrets(service, settings, capsys, flags):
    service.handle.return_value = Response(
        answer="Register at 120 credits.", intent=Intent.RULE, sources=[Source(id="S1", title="Thesis")]
    )

    assert cli.main(["thesis", "rule", "--session-id", "demo", *flags]) == 0

    out, err = capsys.readouterr()
    service.handle.assert_called_once_with(Message(text="thesis rule", session_id="demo"))
    assert "Register at 120 credits." in out and "S1" in out and err == ""
    for secret in (settings.api_admin_key, settings.session_salt):
        assert secret not in out + err


def cp1252_stdout(monkeypatch) -> io.BytesIO:
    """Stand in for output redirected on a Windows machine that uses cp1252."""
    raw = io.BytesIO()
    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(raw, encoding="cp1252", newline="\n"))
    return raw


@pytest.mark.parametrize("flags", [[], ["--json"]], ids=["text", "json"])
def test_cp1252_stdout_gets_utf8_instead_of_crashing(service, monkeypatch, flags):
    service.handle.return_value = Response(
        answer="Café", intent=Intent.RULE, sources=[Source(id="S1", title="Quy định học phí")]
    )
    raw = cp1252_stdout(monkeypatch)

    assert cli.main(["hi", *flags]) == 0

    sys.stdout.flush()
    out = raw.getvalue().decode("utf-8")
    assert "Café" in out and "Quy định học phí" in out


def test_two_runs_on_one_stream_use_one_encoding(service, monkeypatch):
    # The first answer fits cp1252 and the second does not: the stream must stay decodable as a whole.
    service.handle.side_effect = [
        Response(answer="Café", intent=Intent.UNKNOWN),
        Response(answer="Học phí", intent=Intent.UNKNOWN),
    ]
    raw = cp1252_stdout(monkeypatch)

    assert cli.main(["first"]) == 0
    assert cli.main(["second"]) == 0

    sys.stdout.flush()
    assert raw.getvalue().decode("utf-8") == "Café\nHọc phí\n"


def test_stdout_without_reconfigure_still_works(service, monkeypatch):
    replacement = io.StringIO()  # has no reconfigure(), like some redirected or captured streams
    monkeypatch.setattr(sys, "stdout", replacement)

    assert cli.main(["hi"]) == 0

    assert replacement.getvalue() == "ok\n"
