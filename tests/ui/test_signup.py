import pytest
from playwright.sync_api import expect

from framework.pages.signup_page import SignupPage

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_valid_email(signup: SignupPage):
    signup.subscribe("reader@example.com")
    expect(signup.status).to_have_text("Subscribed")


@pytest.mark.parametrize("address", ["invalid", "reader@", "@example.com"])
def test_invalid_email(signup: SignupPage, address: str):
    signup.subscribe(address)
    expect(signup.invalid_email).to_be_visible()
    expect(signup.status).to_be_empty()


def test_correct_empty_submission(signup: SignupPage):
    signup.submit.click()
    expect(signup.email).to_be_focused()
    expect(signup.status).to_be_empty()
    signup.resubmit_by_keyboard("reader@example.com")
    expect(signup.status).to_have_text("Subscribed")
