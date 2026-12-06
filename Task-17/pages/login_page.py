"""
login_page.py
Page object for the Zen portal login page. All locators are kept at the top.

The locators below are written to match both common Zen login pages
(email or text box, password box, a submit button). If your portal differs,
right-click the box, choose Inspect, and change only the lines in this section.
"""
from pages.base_page import BasePage
from config import BASE_URL


class LoginPage(BasePage):
    """Actions and checks for the login page."""

    # ----- locators (CSS) -----
    USERNAME = "input[type='email'], input[placeholder*='mail' i], form input[type='text']"
    PASSWORD = "input[type='password']"
    SUBMIT = "button[type='submit']"
    ERROR = "[role='alert'], .error, .alert, .Toastify, [class*='error' i]"

    def load(self):
        """Open the login page and wait for the password box."""
        self.open(BASE_URL)
        self.wait_visible(self.PASSWORD)

    def enter_username(self, username):
        self.type_text(self.USERNAME, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD, password)

    def click_submit(self):
        self.click(self.SUBMIT)

    def login(self, username, password):
        """Fill both boxes and press the submit button."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    # ----- checks used by the tests -----
    def username_box(self):
        return self.wait_visible(self.USERNAME)

    def password_box(self):
        return self.wait_visible(self.PASSWORD)

    def submit_button(self):
        return self.wait_visible(self.SUBMIT)

    def error_is_shown(self):
        return self.is_visible(self.ERROR, timeout_ms=5000)

    def still_on_login_page(self):
        """True if the password box is still on the screen after a login attempt."""
        return self.is_visible(self.PASSWORD, timeout_ms=3000)
