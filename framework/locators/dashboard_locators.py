from framework.locators.element import Element, Selector


class DashboardLocators:
    HEADING = Element(
        "Dashboard heading", Selector("role", "heading", "Dashboard"),
        (Selector("id", "welcome"),),
    )
    PRODUCTS = Element(
        "Open product catalog", Selector("role", "button", "Products"),
        (Selector("id", "catalog"),),
    )
    LOGOUT_BUTTON = Element(
        "End session", Selector("role", "button", "Logout"),
        (Selector("id", "logout"),),
    )
