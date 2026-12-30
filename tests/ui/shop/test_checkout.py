import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_checkout(populated_cart, cart_page, checkout_page):
    expect(cart_page.item).to_have_text("Notebook")
    cart_page.checkout()
    checkout_page.place_order("1 Example Street")
    expect(checkout_page.confirmation).to_have_text("Order confirmed")


def test_empty_address(populated_cart, cart_page, checkout_page):
    cart_page.checkout()
    checkout_page.place_order("")
    expect(checkout_page.confirmation).to_have_text("Address required")


def test_remove_item(populated_cart, cart_page):
    cart_page.remove_item()
    expect(cart_page.item).to_have_text("Empty cart")
    expect(cart_page.checkout_button).to_be_disabled()
