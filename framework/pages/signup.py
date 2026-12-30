from playwright.sync_api import Page


class SignupPage:
    def __init__(self, page: Page):
        self.email = page.get_by_label("Email", exact=True)
        self.submit = page.get_by_role("button", name="Subscribe")
        self.status = page.get_by_role("status")
        self.invalid_email = self.email.and_(page.locator(":invalid"))

    def subscribe(self, address: str):
        self.email.fill(address)
        self.submit.click()

    def resubmit_by_keyboard(self, address: str):
        self.email.fill(address)
        self.email.press("Enter")
