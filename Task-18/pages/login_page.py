"""
login_page.py
Page object for the Zen portal login page. All locators are at the top.
They match the common Zen login pages (email or text box, password box,
submit button). If your portal differs, right-click the box, choose
Inspect and change only the lines in this section.
"""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):
    """Actions and checks for the login page."""

    # ----- locators -----
    USERNAME = (By.CSS_SELECTOR, "input[type='email'], input[placeholder*='mail' i], form input[type='text']")
    PASSWORD = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR = (By.CSS_SELECTOR, "[role='alert'], .error, .alert, [class*='error' i]")

    def load(self):
        self.open(BASE_URL)
        self.find_visible(self.PASSWORD)

    def login(self, username, password):
        """Fill both boxes and press the submit button."""
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def click_submit(self):
        self.click(self.SUBMIT)

    def username_box(self):
        return self.find_visible(self.USERNAME)

    def password_box(self):
        return self.find_visible(self.PASSWORD)

    def submit_button(self):
        return self.find_visible(self.SUBMIT)

    def error_is_shown(self):
        return self.is_visible(self.ERROR, seconds=5)

    def still_on_login_page(self):
        """True if the password box is still on the screen after an attempt."""
        return self.is_visible(self.PASSWORD, seconds=3)
