"""
conftest.py is a special PyTest file. Fixtures defined here are available to
every test automatically, with no import needed.

A fixture = reusable setup (and cleanup) code. A test asks for a fixture by
putting its name as a function argument, e.g. def test_x(inventory_page).
"""
import os
import re

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.checkout_page import CheckoutPage  # noqa: F401  (documented return type)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"
PRODUCT = "sauce-labs-backpack"


def pytest_addoption(parser):
    """Adds a custom command-line flag:  pytest --headless"""
    parser.addoption(
        "--headless",
        action="store_true",
        help="Run Chrome without opening a visible window",
    )


@pytest.fixture
def driver(request):
    """Opens a fresh Chrome browser for each test and closes it afterwards."""
    options = Options()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    # Stop Chrome's password pop-ups from covering the page during tests
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    browser = webdriver.Chrome(options=options)  # Selenium Manager gets the driver
    yield browser  # <- the test runs here
    browser.quit()  # <- cleanup runs after the test, even if it failed


@pytest.fixture
def login_page(driver):
    """The SauceDemo login page, already opened."""
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def inventory_page(driver, login_page):
    """Logged in as a normal user and sitting on the products page."""
    login_page.login(VALID_USER, VALID_PASSWORD)
    return InventoryPage(driver)


@pytest.fixture
def checkout_page(inventory_page):
    """One backpack in the cart and the checkout form open."""
    inventory_page.add_to_cart(PRODUCT)
    cart_page = inventory_page.go_to_cart()
    return cart_page.proceed_to_checkout()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Saves a screenshot to reports/screenshots/ whenever a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser is not None:
            os.makedirs("reports/screenshots", exist_ok=True)
            safe_name = re.sub(r"[^\w\-]", "_", item.name)
            browser.save_screenshot(f"reports/screenshots/{safe_name}.png")
