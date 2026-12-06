"""
conftest.py
Shared fixtures: one browser for the whole run, a clean page for every test,
and a screenshot attached to the HTML report when a test fails.
"""
import base64
import pytest
from playwright.sync_api import sync_playwright

from config import HEADLESS, CHROME_PATH, HAVE_CREDENTIALS
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser():
    """Start the browser once and close it at the very end."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=HEADLESS, executable_path=CHROME_PATH)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """A brand-new browser context (empty cookies) for every test, so tests never affect each other."""
    context = browser.new_context(viewport={"width": 1280, "height": 800})
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture
def login_page(page):
    """The login page, already opened."""
    login = LoginPage(page)
    login.load()
    return login


def pytest_runtest_setup(item):
    """Skip tests that need a real account when no credentials were provided."""
    if item.get_closest_marker("needs_login") and not HAVE_CREDENTIALS:
        pytest.skip("Set ZEN_USERNAME and ZEN_PASSWORD to run this test")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the pytest-html report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        html_plugin = item.config.pluginmanager.getplugin("html")
        if page and html_plugin:
            shot = base64.b64encode(page.screenshot()).decode()
            report.extras = getattr(report, "extras", []) + [html_plugin.extras.image(shot, "Screenshot")]
