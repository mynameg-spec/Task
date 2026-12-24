"""The products page."""
import logging
import random

from playwright.sync_api import Page, expect

from pages.base_page import BasePage, read_item

log = logging.getLogger(__name__)


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.products = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.sort_dropdown = page.get_by_test_id("product-sort-container")

    def wait_until_loaded(self):
        expect(self.title).to_have_text("Products")
        expect(self.products.first).to_be_visible()

    def product_box(self, name: str):
        return self.products.filter(has=self.page.get_by_text(name, exact=True))

    def add_to_cart(self, name: str):
        button = self.product_box(name).get_by_role("button", name="Add to cart")
        self.click(button, f"Add to cart for {name}")

    def pick_random_products(self, count: int, seed: int) -> list:
        """Choose different products at random. The same seed gives the same choice."""
        all_products = [read_item(box) for box in self.products.all()]
        if count > len(all_products):
            raise ValueError(f"Asked for {count} products, only {len(all_products)} listed")
        chosen = random.Random(seed).sample(all_products, count)
        log.info("Random seed %s chose: %s", seed,
                 [(item["name"], item["price"]) for item in chosen])
        return chosen

    def sort_by(self, value: str):
        self.sort_dropdown.select_option(value)

    def product_names(self) -> list:
        return self.names.all_inner_texts()

    def product_prices(self) -> list:
        return [float(text.replace("$", "")) for text in self.prices.all_inner_texts()]
