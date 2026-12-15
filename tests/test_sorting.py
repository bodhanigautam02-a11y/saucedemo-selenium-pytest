"""Product sorting tests: 4 test cases (one per sort option)."""
import pytest


@pytest.mark.parametrize(
    "option, field, reverse",
    [
        ("az", "name", False),
        ("za", "name", True),
        ("lohi", "price", False),
        ("hilo", "price", True),
    ],
    ids=["name_a_to_z", "name_z_to_a", "price_low_to_high", "price_high_to_low"],
)
def test_sort_products(inventory_page, option, field, reverse):
    inventory_page.sort_by(option)
    if field == "name":
        values = inventory_page.product_names()
    else:
        values = inventory_page.product_prices()
    # The list shown on screen must equal the same list sorted by Python
    assert values == sorted(values, reverse=reverse)
