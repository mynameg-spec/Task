"""
environment.py
Behave hooks: start and stop the browser, skip scenarios that need an account
when no credentials are set, and attach a screenshot to the Allure report
when a step fails.
"""
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.config import HAVE_CREDENTIALS, HEADLESS


def before_scenario(context, scenario):
    """Skip scenarios that need credentials when none were given, else start a fresh browser."""
    if "needs_login" in scenario.effective_tags and not HAVE_CREDENTIALS:
        scenario.skip("Set ZEN_USERNAME and ZEN_PASSWORD to run this scenario")
        return
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    context.driver = webdriver.Chrome(options=options)
    context.login_page = LoginPage(context.driver)
    context.dashboard_page = DashboardPage(context.driver)


def after_step(context, step):
    """On a failed step, attach a screenshot so the Allure report shows the page."""
    if step.status == "failed" and hasattr(context, "driver"):
        allure.attach(context.driver.get_screenshot_as_png(), name="Screenshot on failure",
                      attachment_type=allure.attachment_type.PNG)


def after_scenario(context, scenario):
    """Always close the browser."""
    if hasattr(context, "driver"):
        context.driver.quit()
