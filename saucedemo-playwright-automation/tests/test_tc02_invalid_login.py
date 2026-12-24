"""TC-02: invalid credentials and access without login."""
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_reader import read_json

CASES = read_json("invalid_logins.json")


@pytest.mark.parametrize("data", CASES, ids=lambda d: d["case"])
def test_invalid_login_is_rejected(page, data):
    login = LoginPage(page)
    login.open()
    login.login(data["username"], data["password"])
    expect(login.error).to_contain_text(data["message"])


def test_products_page_needs_login(page):
    page.goto("/inventory.html")
    login = LoginPage(page)
    expect(login.error).to_contain_text("when you are logged in")
    expect(login.login_button).to_be_visible()
