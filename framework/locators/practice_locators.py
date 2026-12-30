from framework.locators.element import Element, Selector


class PracticeLocators:
    DIRECTORY = Element("Practice directory", Selector("role", "heading", "Pick Your Practice App"))
    ALL = Element("All applications", Selector("role", "tab", "All Categories"))
    WEB = Element("Web filter", Selector("role", "tab", "Web Automation"))
    API = Element("API filter", Selector("role", "tab", "API Testing"))
    PORTAL = Element("Web practice card", Selector("role", "heading", "AutomationPractice Portal"))
    LIBRARY = Element("API practice card", Selector("role", "heading", "Library Management System"))
