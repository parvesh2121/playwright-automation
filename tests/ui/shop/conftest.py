from pathlib import Path

import pytest

from framework.credentials import Credentials


@pytest.fixture(autouse=True)
def local_shop(page):
    html = Path(__file__).parents[2] / "data" / "shop.html"
    page.set_content(html.read_text(encoding="utf-8"))


@pytest.fixture
def login_credentials():
    # Scoped to the local shop. Never send configured account secrets to demo HTML.
    return Credentials("demo", "sample")


@pytest.fixture
def signed_in(login_page, login_credentials):
    login_page.login(login_credentials.username, login_credentials.password)


@pytest.fixture
def populated_cart(signed_in, dashboard_page, product_page):
    dashboard_page.open_products()
    product_page.add_to_cart()
    product_page.view_cart()
