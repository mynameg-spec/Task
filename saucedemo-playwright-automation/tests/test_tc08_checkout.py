"""TC-08: complete checkout and validate the order."""
import logging
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from utils.data_reader import read_json

DATA = read_json("checkout.json")


def add_and_start_checkout(inventory, count=4):
    chosen = inventory.pick_random_products(count, seed=count)
    for item in chosen:
        inventory.add_to_cart(item["name"])
    inventory.open_cart()
    checkout = CheckoutPage(inventory.page)
    checkout.start()
    return chosen, checkout


@pytest.mark.smoke
def test_complete_order(inventory):
    chosen, checkout = add_and_start_checkout(inventory)
    checkout.enter_details(**DATA["valid"])

    # Order summary
    expect(checkout.title).to_have_text("Checkout: Overview")
    listed = checkout.cart_items()
    assert sorted(i["name"] for i in listed) == sorted(i["name"] for i in chosen)

    item_total = checkout.amount(checkout.item_total)
    assert item_total == pytest.approx(sum(i["price"] for i in chosen))
    assert checkout.amount(checkout.total) == pytest.approx(
        item_total + checkout.amount(checkout.tax))

    Path("screenshots").mkdir(exist_ok=True)
    checkout.page.screenshot(path="screenshots/order_summary.png", full_page=True)
    logging.info("Order summary saved. Item total $%.2f", item_total)

    checkout.finish()
    expect(checkout.confirmation).to_have_text("Thank you for your order!")
    expect(checkout.cart_badge).to_have_count(0)


@pytest.mark.parametrize("details", DATA["invalid"], ids=lambda d: d["message"])
def test_checkout_needs_all_details(inventory, details):
    _, checkout = add_and_start_checkout(inventory, count=1)
    checkout.enter_details(details["first"], details["last"], details["postal"])
    expect(checkout.error).to_contain_text(details["message"])
