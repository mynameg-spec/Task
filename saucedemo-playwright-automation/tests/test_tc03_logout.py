"""TC-03: logout."""
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_logout_returns_to_login_screen(inventory):
    inventory.menu_button.click()
    expect(inventory.logout_link).to_be_visible()
    inventory.logout_link.click()

    login = LoginPage(inventory.page)
    expect(login.login_button).to_be_visible()
    expect(inventory.page).to_have_url("https://www.saucedemo.com/")
