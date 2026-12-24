from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username = page.get_by_test_id("username")
        self.password = page.get_by_test_id("password")
        self.login_button = page.get_by_test_id("login-button")
        self.error = page.get_by_test_id("error")

    def open(self):
        self.page.goto("/")

    def login(self, username: str, password: str):
        self.fill(self.username, username, "username")
        self.fill(self.password, password, "password")
        self.click(self.login_button, "login button")
