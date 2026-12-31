import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_valid_login(login_page, products_page):
    login_page.login("standard_user", "secret_sauce")
    expect(products_page.title).to_have_text("Products")


@pytest.mark.parametrize("username, password, message", [
    pytest.param("standard_user", "wrong", "do not match", id="wrong-password"),
    pytest.param("locked_out_user", "secret_sauce", "locked out", id="locked-user"),
    pytest.param("", "secret_sauce", "Username is required", id="no-username"),
    pytest.param("standard_user", "", "Password is required", id="no-password"),
])
def test_invalid_login(login_page, username, password, message):
    login_page.login(username, password)
    expect(login_page.error_message).to_contain_text(message)
