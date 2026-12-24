"""Things every page can do. The other page classes are built on this one."""
import logging

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Locator, Page

log = logging.getLogger(__name__)


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_test_id("title")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")
        self.reset_link = page.get_by_test_id("reset-sidebar-link")
        self.close_menu_button = page.get_by_role("button", name="Close Menu")

    def click(self, locator: Locator, what: str):
        """Click, and if it fails say clearly what we were trying to click."""
        try:
            locator.click()
            log.info("Clicked %s", what)
        except PlaywrightError as error:
            raise AssertionError(f"Could not click {what}: {error.message}") from error

    def fill(self, locator: Locator, value: str, what: str):
        try:
            locator.fill(value)
            log.info("Filled %s", what)
        except PlaywrightError as error:
            raise AssertionError(f"Could not fill {what}: {error.message}") from error

    def open_cart(self):
        self.click(self.cart_link, "cart icon")

    def logout(self):
        self.click(self.menu_button, "menu button")
        self.click(self.logout_link, "logout link")

    def reset_app_state(self):
        self.click(self.menu_button, "menu button")
        self.click(self.reset_link, "reset app state link")
        self.click(self.close_menu_button, "close menu button")

    def cart_items(self):
        """Name, description and price of every item listed (cart and overview pages)."""
        items = []
        for row in self.page.get_by_test_id("inventory-item").all():
            items.append(read_item(row))
        return items


def read_item(row: Locator) -> dict:
    """Turn one product box into a dictionary."""
    return {
        "name": row.get_by_test_id("inventory-item-name").inner_text(),
        "description": row.get_by_test_id("inventory-item-desc").inner_text(),
        "price": float(row.get_by_test_id("inventory-item-price").inner_text().replace("$", "")),
    }
