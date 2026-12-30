from framework.locators.element import Element, Selector


class CheckoutLocators:
    ADDRESS = Element(
        "Shipping address", Selector("label", "Shipping address"),
        (Selector("placeholder", "Street address"),),
    )
    ORDER_BUTTON = Element(
        "Confirm order", Selector("role", "button", "Place order"),
        (Selector("id", "place"),),
    )
    CONFIRMATION = Element(
        "Order confirmation", Selector("role", "status"),
        (Selector("id", "receipt"),),
    )
