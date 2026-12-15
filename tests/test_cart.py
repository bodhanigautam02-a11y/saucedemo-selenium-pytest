"""Cart tests: 2 test cases."""
PRODUCT = "sauce-labs-backpack"


def test_add_item_updates_cart_badge_and_cart(inventory_page):
    inventory_page.add_to_cart(PRODUCT)
    assert inventory_page.cart_count() == 1

    cart_page = inventory_page.go_to_cart()
    assert cart_page.item_names() == ["Sauce Labs Backpack"]


def test_remove_item_empties_cart(inventory_page):
    inventory_page.add_to_cart(PRODUCT)
    cart_page = inventory_page.go_to_cart()

    cart_page.remove(PRODUCT)
    assert cart_page.item_names() == []
