import os
from pathlib import Path

import pytest
from playwright.sync_api import Page

from framework.credentials import Credentials
from framework.pages.login_page import LoginPage
from framework.pages.dashboard_page import DashboardPage
from framework.pages.product_page import ProductPage
from framework.pages.cart_page import CartPage
from framework.pages.checkout_page import CheckoutPage
from framework.pages.signup_page import SignupPage
from framework.settings import Settings


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, browser_type):
    system = Path("/usr/bin/chromium")
    if (browser_type.name == "chromium" and system.exists()
            and not Path(browser_type.executable_path).exists()):
        return {**browser_type_launch_args, "executable_path": str(system)}
    return browser_type_launch_args


@pytest.fixture(scope="session")
def settings() -> Settings:
    try:
        return Settings.load(os.environ)
    except ValueError as error:
        raise pytest.UsageError(str(error)) from error


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, settings):
    if settings.base_url:
        return {**browser_context_args, "base_url": settings.base_url}
    return browser_context_args


@pytest.fixture
def page(page: Page, settings: Settings) -> Page:
    page.set_default_timeout(settings.timeout_ms)
    return page


@pytest.fixture
def signup(page: Page) -> SignupPage:
    html = Path(__file__).parent / "data" / "signup.html"
    page.set_content(html.read_text(encoding="utf-8"))
    return SignupPage(page)


@pytest.fixture
def login_credentials(settings: Settings) -> Credentials:
    """Load only when a test explicitly requests a test account."""
    try:
        return Credentials.load(settings.environment, os.environ)
    except ValueError as error:
        pytest.fail(str(error), pytrace=False)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
def product_page(page: Page) -> ProductPage:
    return ProductPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)
