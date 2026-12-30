from framework.locators.element import Element, Selector


class CartLocators:
    ITEM = Element(
        "Cart contents", Selector("test_id", "cart-item"),
        (Selector("id", "item"),),
    )
    REMOVE_BUTTON = Element(
        "Remove cart item", Selector("role", "button", "Remove"),
        (Selector("id", "remove"),),
    )
    CHECKOUT_BUTTON = Element(
        "Proceed to checkout", Selector("role", "button", "Checkout"),
        (Selector("id", "checkout"),),
    )
