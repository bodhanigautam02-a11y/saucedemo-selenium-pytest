"""Login tests: 3 test cases (1 valid + 2 negative via parametrize)."""
import pytest

from pages.inventory_page import InventoryPage


def test_valid_login_opens_products_page(driver, login_page):
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    assert inventory.title() == "Products"
    assert "inventory" in driver.current_url


# @pytest.mark.parametrize runs the SAME test once per row of data.
# Two rows here = two separate test cases in the report.
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (
            "wrong_user",
            "wrong_password",
            "Epic sadface: Username and password do not match any user in this service",
        ),
        (
            "locked_out_user",
            "secret_sauce",
            "Epic sadface: Sorry, this user has been locked out.",
        ),
    ],
    ids=["invalid_credentials", "locked_out_user"],
)
def test_login_shows_error(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert login_page.error_message() == expected_error
