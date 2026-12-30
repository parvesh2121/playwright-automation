from playwright.sync_api import Page

from framework.locators.product_locators import ProductLocators


class ProductPage:
    def __init__(self, page: Page):
        self.name = ProductLocators.NAME.locate(page)
        self.add_button = ProductLocators.ADD_BUTTON.locate(page)
        self.cart_button = ProductLocators.CART_BUTTON.locate(page)

    def add_to_cart(self):
        self.add_button.click()

    def view_cart(self):
        self.cart_button.click()
