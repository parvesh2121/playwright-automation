from playwright.sync_api import Page

from framework.locators.practice_locators import PracticeLocators as Elements


class PracticePage:
    URL = "https://rahulshettyacademy.com/practice"

    def __init__(self, page: Page):
        self.page = page
        self.directory = Elements.DIRECTORY.locate(page)
        self.all_categories = Elements.ALL.locate(page)
        self.web = Elements.WEB.locate(page)
        self.api = Elements.API.locate(page)
        self.portal = Elements.PORTAL.locate(page)
        self.library = Elements.LIBRARY.locate(page)

    def open(self):
        self.page.goto(self.URL, wait_until="domcontentloaded", timeout=45000)

    def show_web_apps(self):
        self.web.click()

    def show_apis(self):
        self.api.click()

    def reset_filters(self):
        self.all_categories.click()
