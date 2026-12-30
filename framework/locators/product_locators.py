from framework.locators.element import Element, Selector


class ProductLocators:
    NAME = Element(
        "Product title", Selector("role", "heading", "Notebook"),
        (Selector("class", "product-name"),),
    )
    ADD_BUTTON = Element(
        "Add selected product", Selector("role", "button", "Add to cart"),
        (Selector("id", "add"),),
    )
    CART_BUTTON = Element(
        "View cart", Selector("role", "button", "View cart"),
        (Selector("id", "view"),),
    )
