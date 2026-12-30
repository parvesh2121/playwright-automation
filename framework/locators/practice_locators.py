from framework.locators.element import Element, Selector


class PracticeLocators:
    DIRECTORY = Element("Practice directory", Selector("role", "heading", "Practice lab"))
    ALL = Element("All applications", Selector("role", "button", "All exercises"))
    WEB = Element("Web filter", Selector("role", "button", "Web"))
    API = Element("API filter", Selector("role", "button", "API"))
    CHECKOUT = Element("Web practice card", Selector("role", "heading", "Checkout form"))
    INVENTORY = Element("API practice card", Selector("role", "heading", "Inventory response"))
