from playwright.sync_api import Page

from framework.locators.signup_locators import SignupLocators


class SignupPage:
    def __init__(self, page: Page):
        self.email = SignupLocators.EMAIL.locate(page)
        self.submit = SignupLocators.SUBMIT.locate(page)
        self.status = SignupLocators.STATUS.locate(page)
        self.invalid_email = SignupLocators.INVALID_EMAIL.locate(page)

    def subscribe(self, address: str):
        self.email.fill(address)
        self.submit.click()

    def resubmit_by_keyboard(self, address: str):
        self.email.fill(address)
        self.email.press("Enter")
