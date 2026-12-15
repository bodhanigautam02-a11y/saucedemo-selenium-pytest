"""Checkout tests: 3 test cases (1 successful order + 2 missing-info errors)."""
import pytest


def test_checkout_completes_with_valid_details(checkout_page):
    checkout_page.fill_details("Test", "User", "380001")
    checkout_page.finish_order()
    assert checkout_page.confirmation_message() == "Thank you for your order!"


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "User", "380001", "Error: First Name is required"),
        ("Test", "User", "", "Error: Postal Code is required"),
    ],
    ids=["missing_first_name", "missing_postal_code"],
)
def test_checkout_requires_details(
    checkout_page, first_name, last_name, postal_code, expected_error
):
    checkout_page.fill_details(first_name, last_name, postal_code)
    assert checkout_page.error_message() == expected_error
