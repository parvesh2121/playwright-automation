import pytest

from framework.credentials import Credentials


def test_credentials_are_scoped_and_hidden():
    env = {"QA_LOGIN_USERNAME": "reader", "QA_LOGIN_PASSWORD": "synthetic"}
    account = Credentials.load("qa", env)
    assert (account.username, account.password) == ("reader", "synthetic")
    assert "reader" not in repr(account)
    assert "synthetic" not in repr(account)
    with pytest.raises(ValueError, match="STAGING_LOGIN_USERNAME"):
        Credentials.load("staging", env)


def test_missing_password_does_not_expose_username():
    with pytest.raises(ValueError, match="QA_LOGIN_PASSWORD") as error:
        Credentials.load("qa", {"QA_LOGIN_USERNAME": "reader"})
    assert "reader" not in str(error.value)
