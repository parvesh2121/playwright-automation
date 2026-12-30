from pathlib import Path

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(autouse=True)
def signup(page: Page):
    page.set_content(Path(__file__).with_name("signup.html").read_text())


def test_valid_email(page: Page):
    page.get_by_label("Email").fill("reader@example.com")
    page.get_by_role("button", name="Subscribe").click()
    expect(page.get_by_role("status")).to_have_text("Subscribed")


def test_invalid_email(page: Page):
    page.get_by_label("Email").fill("invalid")
    page.get_by_role("button", name="Subscribe").click()
    expect(page.locator("input:invalid")).to_be_visible()
    expect(page.get_by_role("status")).to_be_empty()


def test_correct_empty_submission(page: Page):
    email = page.get_by_label("Email")
    page.get_by_role("button", name="Subscribe").click()
    expect(email).to_be_focused()
    expect(page.get_by_role("status")).to_be_empty()
    email.fill("reader@example.com")
    email.press("Enter")
    expect(page.get_by_role("status")).to_have_text("Subscribed")
