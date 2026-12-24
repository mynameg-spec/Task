"""Shared setup for all tests."""
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json

SCREENSHOTS = Path("screenshots")


@pytest.fixture(scope="session", autouse=True)
def site_settings(playwright):
    """SauceDemo uses data-test="..." for test ids, so tell Playwright."""
    playwright.selectors.set_test_id_attribute("data-test")
    expect.set_options(timeout=10_000)


@pytest.fixture(scope="session")
def users():
    return read_json("users.json")


@pytest.fixture
def inventory(page: Page, users) -> InventoryPage:
    """The products page, already logged in as the standard user."""
    login = LoginPage(page)
    login.open()
    login.login("standard_user", users["password"])
    products = InventoryPage(page)
    products.wait_until_loaded()
    return products


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """If a test fails, keep a screenshot of the screen."""
    outcome = yield
    report = outcome.get_result()
    page = item.funcargs.get("page")
    if report.when == "call" and report.failed and page is not None:
        SCREENSHOTS.mkdir(exist_ok=True)
        try:
            safe_name = "".join(c if c.isalnum() else "_" for c in item.name)
            page.screenshot(path=SCREENSHOTS / f"FAILED_{safe_name}.png", full_page=True)
        except Exception as error:  # a screenshot problem must not hide the real failure
            print(f"Could not take screenshot: {error}")
