"""Checkout: your information, overview and the confirmation screen."""
from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.checkout_button = page.get_by_test_id("checkout")
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.finish_button = page.get_by_test_id("finish")
        self.error = page.get_by_test_id("error")
        self.item_total = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.confirmation = page.get_by_test_id("complete-header")

    def start(self):
        self.click(self.checkout_button, "checkout button")

    def enter_details(self, first: str, last: str, postal: str):
        self.fill(self.first_name, first, "first name")
        self.fill(self.last_name, last, "last name")
        self.fill(self.postal_code, postal, "postal code")
        self.click(self.continue_button, "continue button")

    def finish(self):
        self.click(self.finish_button, "finish button")

    @staticmethod
    def amount(locator) -> float:
        """'Item total: $49.99' becomes 49.99"""
        return float(locator.inner_text().split("$")[1])
