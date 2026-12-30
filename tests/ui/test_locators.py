from pathlib import Path

import pytest
from playwright.sync_api import expect

from framework.locators.cart_locators import CartLocators
from framework.locators.checkout_locators import CheckoutLocators
from framework.locators.dashboard_locators import DashboardLocators
from framework.locators.element import Element, Selector
from framework.locators.login_locators import LoginLocators
from framework.locators.product_locators import ProductLocators
from framework.locators.signup_locators import SignupLocators

pytestmark = pytest.mark.regression


def check_repository(page, repository):
    for element in vars(repository).values():
        if isinstance(element, Element):
            primary = element.locate(page)
            expect(primary, element.description).to_have_count(1)
            for selector in element.alternatives:
                candidate = selector.resolve(page)
                expect(candidate).to_have_count(1)
                expect(primary.and_(candidate)).to_have_count(1)


def test_signup_repository(page, signup):
    check_repository(page, SignupLocators)


def test_shop_repositories(page, login_page, dashboard_page, product_page, cart_page):
    html = Path(__file__).parents[1] / "data" / "shop.html"
    page.set_content(html.read_text(encoding="utf-8"))
    check_repository(page, LoginLocators)
    login_page.login("demo", "sample")
    check_repository(page, DashboardLocators)
    dashboard_page.open_products()
    check_repository(page, ProductLocators)
    product_page.add_to_cart()
    product_page.view_cart()
    check_repository(page, CartLocators)
    cart_page.checkout()
    check_repository(page, CheckoutLocators)


def test_alternative_never_replaces_missing_primary(page, signup):
    broken = Element("Missing", Selector("id", "absent"), (Selector("label", "Email"),))
    expect(broken.locate(page)).to_have_count(0)
