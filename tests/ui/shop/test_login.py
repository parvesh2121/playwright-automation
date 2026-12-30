import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_login_and_logout(signed_in, dashboard_page, login_page):
    expect(dashboard_page.heading).to_be_visible()
    dashboard_page.logout()
    expect(login_page.login_form).to_be_visible()
    expect(login_page.password).to_be_empty()


def test_login_error(login_page):
    login_page.remember()
    expect(login_page.remember_me).to_be_checked()
    login_page.login("demo", "incorrect")
    expect(login_page.error_message).to_have_text("Invalid credentials")
