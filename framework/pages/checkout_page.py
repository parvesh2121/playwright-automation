from playwright.sync_api import Page

from framework.locators.checkout_locators import CheckoutLocators


class CheckoutPage:
    def __init__(self, page: Page):
        self.address = CheckoutLocators.ADDRESS.locate(page)
        self.order_button = CheckoutLocators.ORDER_BUTTON.locate(page)
        self.confirmation = CheckoutLocators.CONFIRMATION.locate(page)

    def place_order(self, address: str):
        self.address.fill(address)
        self.order_button.click()
