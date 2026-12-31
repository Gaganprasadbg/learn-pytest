import pytest

from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.fixture
def login_page(page):
    login_page = LoginPage(page)
    login_page.open()
    return login_page


@pytest.fixture
def products_page(page):
    return ProductsPage(page)
