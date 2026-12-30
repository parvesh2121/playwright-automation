import pytest
from playwright.sync_api import expect

from framework.pages.practice_page import PracticePage

pytestmark = pytest.mark.practice


@pytest.fixture
def practice_page(page):
    directory = PracticePage(page)
    directory.open()
    return directory


def test_directory_filters(practice_page):
    directory = practice_page
    expect(directory.directory).to_be_visible()
    expect(directory.all_categories).to_have_attribute("aria-selected", "true")
    directory.show_web_apps()
    expect(directory.web).to_have_attribute("aria-selected", "true")
    expect(directory.portal).to_be_visible()
    expect(directory.library).to_be_hidden()
    directory.show_apis()
    expect(directory.api).to_have_attribute("aria-selected", "true")
    expect(directory.library).to_be_visible()
    expect(directory.portal).to_be_hidden()
    directory.reset_filters()
    expect(directory.portal).to_be_visible()
    expect(directory.library).to_be_visible()
