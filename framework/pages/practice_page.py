from playwright.sync_api import Page

from framework.locators.practice_locators import PracticeLocators as Elements


class PracticePage:

    def __init__(self, page: Page):
        self.directory = Elements.DIRECTORY.locate(page)
        self.all_categories = Elements.ALL.locate(page)
        self.web = Elements.WEB.locate(page)
        self.api = Elements.API.locate(page)
        self.checkout = Elements.CHECKOUT.locate(page)
        self.inventory = Elements.INVENTORY.locate(page)

    def show_web_apps(self):
        self.web.click()

    def show_apis(self):
        self.api.click()

    def reset_filters(self):
        self.all_categories.click()
