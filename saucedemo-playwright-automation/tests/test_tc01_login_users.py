"""TC-01: login with each predefined user."""
import time
import logging

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json

ACCOUNTS = read_json("users.json")["accounts"]


@pytest.mark.smoke
@pytest.mark.parametrize("account", ACCOUNTS, ids=lambda a: a["username"])
def test_predefined_user_login(page, users, account):
    login = LoginPage(page)
    login.open()

    started = time.perf_counter()
    login.login(account["username"], users["password"])

    if account["can_login"]:
        InventoryPage(page).wait_until_loaded()
        logging.info("%s logged in after %.1f seconds",
                     account["username"], time.perf_counter() - started)
    else:
        expect(login.error).to_contain_text(account["message"])
        expect(login.login_button).to_be_visible()
