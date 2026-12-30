from playwright.sync_api import Page

from framework.locators.cart_locators import CartLocators


class CartPage:
    def __init__(self, page: Page):
        self.item = CartLocators.ITEM.locate(page)
        self.remove_button = CartLocators.REMOVE_BUTTON.locate(page)
        self.checkout_button = CartLocators.CHECKOUT_BUTTON.locate(page)

    def remove_item(self):
        self.remove_button.click()

    def checkout(self):
        self.checkout_button.click()
