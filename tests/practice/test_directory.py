from pathlib import Path

import pytest
from playwright.sync_api import expect

from framework.pages.practice_page import PracticePage

pytestmark = [pytest.mark.practice, pytest.mark.regression]


@pytest.fixture
def practice_page(page):
    directory = PracticePage(page)
    page.context.set_offline(True)
    html = Path(__file__).parents[1] / "data" / "practice.html"
    page.set_content(html.read_text(encoding="utf-8"))
    return directory


def test_directory_filters(practice_page):
    directory = practice_page
    expect(directory.directory).to_be_visible()
    expect(directory.all_categories).to_have_attribute("aria-pressed", "true")
    directory.show_web_apps()
    expect(directory.web).to_have_attribute("aria-pressed", "true")
    expect(directory.checkout).to_be_visible()
    expect(directory.inventory).to_be_hidden()
    directory.show_apis()
    expect(directory.api).to_have_attribute("aria-pressed", "true")
    expect(directory.inventory).to_be_visible()
    expect(directory.checkout).to_be_hidden()
    directory.reset_filters()
    expect(directory.checkout).to_be_visible()
    expect(directory.inventory).to_be_visible()
