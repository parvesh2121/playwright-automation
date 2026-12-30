from playwright.sync_api import Page

from framework.locators.dashboard_locators import DashboardLocators


class DashboardPage:
    def __init__(self, page: Page):
        self.heading = DashboardLocators.HEADING.locate(page)
        self.products = DashboardLocators.PRODUCTS.locate(page)
        self.logout_button = DashboardLocators.LOGOUT_BUTTON.locate(page)

    def open_products(self):
        self.products.click()

    def logout(self):
        self.logout_button.click()
