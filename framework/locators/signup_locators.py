from framework.locators.element import Element, Selector


class SignupLocators:
    EMAIL = Element(
        "Subscriber email", Selector("label", "Email"),
        (Selector("css", "input[type=email]"),),
    )
    SUBMIT = Element(
        "Submit subscription", Selector("role", "button", "Subscribe"),
        (Selector("css", "button"),),
    )
    STATUS = Element(
        "Subscription result", Selector("role", "status"),
        (Selector("css", "output"),),
    )
    INVALID_EMAIL = Element(
        "Rejected subscriber email", Selector("css", "input[type=email]:invalid"),
    )
