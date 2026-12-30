from framework.locators.element import Element, Selector


class LoginLocators:
    USERNAME = Element(
        "Account username", Selector("label", "Username"),
        (Selector("id", "username"),),
    )
    PASSWORD = Element(
        "Account password", Selector("label", "Password"),
        (Selector("id", "password"),),
    )
    LOGIN_BUTTON = Element(
        "Submit login form", Selector("role", "button", "Login"),
        (Selector("id", "login-btn"), Selector("class", "login-button"), Selector("xpath", "//button[@type='submit']"),),
    )
    ERROR_MESSAGE = Element(
        "Login validation error", Selector("role", "alert"),
        (Selector("class", "error-message"),),
    )
    REMEMBER_ME = Element(
        "Remember account preference", Selector("label", "Remember me"),
        (Selector("css", "input[name='remember']"),),
    )
    FORGOT_PASSWORD = Element(
        "Open password recovery", Selector("role", "link", "Forgot Password"),
        (Selector("text", "Forgot Password"),),
    )
    LOGIN_FORM = Element(
        "Account sign in form", Selector("test_id", "login-form"),
        (Selector("css", "form"),),
    )
