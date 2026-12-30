from playwright.sync_api import Page

from framework.locators.login_locators import LoginLocators


class LoginPage:
    def __init__(self, page: Page):
        self.username = LoginLocators.USERNAME.locate(page)
        self.password = LoginLocators.PASSWORD.locate(page)
        self.login_button = LoginLocators.LOGIN_BUTTON.locate(page)
        self.error_message = LoginLocators.ERROR_MESSAGE.locate(page)
        self.remember_me = LoginLocators.REMEMBER_ME.locate(page)
        self.forgot_password = LoginLocators.FORGOT_PASSWORD.locate(page)
        self.login_form = LoginLocators.LOGIN_FORM.locate(page)

    def enter_username(self, username: str):
        self.username.fill(username)

    def enter_password(self, password: str):
        self.password.fill(password)

    def click_login(self):
        self.login_button.click()

    def login(self, username: str, password: str):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def remember(self):
        self.remember_me.check()

    def recover_password(self):
        self.forgot_password.click()
