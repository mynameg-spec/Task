"""TC-10: Reset App State."""
import pytest
from playwright.sync_api import expect

PRODUCTS = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


def add_products_and_reset(inventory):
    for name in PRODUCTS:
        inventory.add_to_cart(name)
    expect(inventory.cart_badge).to_have_text("2")
    inventory.reset_app_state()


def test_reset_clears_the_cart(inventory):
    add_products_and_reset(inventory)
    expect(inventory.cart_badge).to_have_count(0)
    inventory.open_cart()
    expect(inventory.page.get_by_test_id("inventory-item")).to_have_count(0)


@pytest.mark.known_bug
@pytest.mark.xfail(strict=True, reason="Defect: after reset the buttons still say 'Remove'")
def test_reset_also_resets_the_buttons(inventory):
    add_products_and_reset(inventory)
    expect(inventory.page.get_by_role("button", name="Remove")).to_have_count(0, timeout=3000)
