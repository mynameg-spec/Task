"""Keyword-driven testing: the steps are written in a data file.

Each step is a list: [keyword, value, value ...]
"""
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


class KeywordEngine:
    def __init__(self, page: Page):
        login = LoginPage(page)
        products = InventoryPage(page)
        # keyword name -> the action it performs
        self.keywords = {
            "open_site": login.open,
            "login": login.login,
            "add_to_cart": products.add_to_cart,
            "open_cart": products.open_cart,
            "logout": products.logout,
            "check_title": lambda text: expect(products.title).to_have_text(text),
            "check_cart_count": lambda n: expect(products.cart_badge).to_have_text(n),
            "check_login_screen": lambda: expect(login.login_button).to_be_visible(),
            "check_error": lambda text: expect(login.error).to_contain_text(text),
        }

    def run(self, steps: list):
        for number, step in enumerate(steps, start=1):
            keyword, *values = step
            if keyword not in self.keywords:
                raise ValueError(f"Step {number}: unknown keyword '{keyword}'. "
                                 f"Known keywords: {', '.join(self.keywords)}")
            self.keywords[keyword](*values)
