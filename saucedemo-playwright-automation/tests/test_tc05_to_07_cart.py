"""TC-05, 06, 07: choose 4 random products, add them, check the cart."""
import logging
import os
import random

import pytest
from playwright.sync_api import expect

# Set RANDOM_SEED to repeat an earlier run exactly.
SEED = int(os.getenv("RANDOM_SEED", random.randint(1, 10_000)))


@pytest.fixture
def chosen(inventory):
    """4 random products with their names, descriptions and prices."""
    return inventory.pick_random_products(4, SEED)


def test_tc05_select_four_random_products(inventory, chosen):
    expect(inventory.products).to_have_count(6)
    assert len({item["name"] for item in chosen}) == 4, "Products must be different"
    for item in chosen:
        logging.info("Selected: %s - $%.2f", item["name"], item["price"])
        assert item["name"] and item["price"] > 0


@pytest.mark.smoke
def test_tc06_add_to_cart_shows_count_four(inventory, chosen):
    for item in chosen:
        inventory.add_to_cart(item["name"])
    expect(inventory.cart_badge).to_have_text("4")


def test_tc07_cart_details_match_products(inventory, chosen):
    for item in chosen:
        inventory.add_to_cart(item["name"])
    inventory.open_cart()

    expect(inventory.title).to_have_text("Your Cart")
    by_name = lambda item: item["name"]
    assert sorted(inventory.cart_items(), key=by_name) == sorted(chosen, key=by_name)
