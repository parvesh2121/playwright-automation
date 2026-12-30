from unittest.mock import Mock

import pytest
from pydantic import ValidationError

from framework.ai.planner import Plan, generate


def test_plan_request():
    draft = Plan(assumptions=[], scenarios=[dict(
        title="Required email", priority="P1", steps=["Submit empty form"],
        expected="Email field receives focus",
    )])
    client = Mock()
    client.responses.parse.return_value = Mock(status="completed", output_parsed=draft)
    assert generate("Require email", "fake", client=client) == draft
    args = client.responses.parse.call_args.kwargs
    assert args["store"] is False
    assert args["text_format"] is Plan
    with pytest.raises(ValidationError):
        Plan.model_validate({**draft.model_dump(), "code": "unexpected"})


def test_empty_plan():
    with pytest.raises(ValidationError):
        Plan(assumptions=[], scenarios=[])


@pytest.mark.parametrize("text,key", [(" ", "fake"), ("x" * 4001, "fake"), ("Signup", "")])
def test_invalid_input(text, key):
    client = Mock()
    with pytest.raises(ValueError):
        generate(text, key, client=client)
    client.responses.parse.assert_not_called()


def test_incomplete_response():
    client = Mock()
    client.responses.parse.return_value = Mock(status="incomplete")
    with pytest.raises(ValueError):
        generate("Signup", "fake", client=client)


def test_cli_hides_provider_error(monkeypatch, capsys):
    from openai import APIError
    import httpx2
    from framework.ai import planner

    monkeypatch.setenv("OPENAI_API_KEY", "fake")
    monkeypatch.setattr("sys.argv", ["planner.py", "Signup"])
    monkeypatch.setattr(planner, "generate", Mock(side_effect=APIError(
        "private details", request=httpx2.Request("POST", "https://example.org"), body=None
    )))
    with pytest.raises(SystemExit) as error:
        planner.main()
    assert error.value.code == 2
    assert "private details" not in capsys.readouterr().err
