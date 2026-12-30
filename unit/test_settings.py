import pytest

from framework.settings import Settings


def test_local_defaults():
    assert Settings.load({}) == Settings("local", None, 10000)


@pytest.mark.parametrize("name", ["local", "qa", "staging"])
def test_profile_and_override(name):
    env = {"TEST_ENV": name, f"{name.upper()}_BASE_URL": "https://example.org",
           "ACTION_TIMEOUT_MS": "5000"}
    assert Settings.load(env) == Settings(name, "https://example.org", 5000)
    env["BASE_URL"] = "http://localhost:3000"
    assert Settings.load(env).base_url == env["BASE_URL"]


@pytest.mark.parametrize("env", [
    {"TEST_ENV": "unknown"}, {"TEST_ENV": "qa"}, {"BASE_URL": "file:///tmp"},
    {"BASE_URL": "https://user@example.org"}, {"ACTION_TIMEOUT_MS": "0"},
    {"ACTION_TIMEOUT_MS": "invalid"},
])
def test_invalid_configuration(env):
    with pytest.raises(ValueError):
        Settings.load(env)
