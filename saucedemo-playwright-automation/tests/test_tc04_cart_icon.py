"""TC-04: the cart icon is available after login."""
from playwright.sync_api import expect


def test_cart_icon_is_visible_on_every_step(inventory):
    expect(inventory.cart_link).to_be_visible()

    inventory.names.first.click()                 # product details page
    expect(inventory.cart_link).to_be_visible()

    inventory.open_cart()                         # cart page
    expect(inventory.cart_link).to_be_visible()
