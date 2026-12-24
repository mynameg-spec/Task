"""TC-09: sorting on the products page."""
import pytest


@pytest.mark.parametrize("option, reverse", [("az", False), ("za", True)],
                         ids=["name A to Z", "name Z to A"])
def test_sort_by_name(inventory, option, reverse):
    inventory.sort_by("za" if option == "az" else "az")   # start from a different order
    before = inventory.product_names()
    assert before != sorted(before, reverse=reverse), "Sorting did not change the start order"
    inventory.sort_by(option)
    assert inventory.product_names() == sorted(before, reverse=reverse)
#--------------------

@pytest.mark.parametrize("option, reverse", [("lohi", False), ("hilo", True)],
                         ids=["price low to high", "price high to low"])
def test_sort_by_price(inventory, option, reverse):
    before = inventory.product_prices()
    inventory.sort_by(option)
    assert inventory.product_prices() == sorted(before, reverse=reverse)
