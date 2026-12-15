# SauceDemo Web Test Automation (Python + Selenium + PyTest)

A small UI test automation framework for the practice site
[SauceDemo](https://www.saucedemo.com/). It contains **12 automated test cases**
across **4 modules** (login, product sorting, cart, checkout), built with the
**Page Object Model** and **4 page classes**.

## Tech stack
- Python 3.9+
- Selenium WebDriver
- PyTest (fixtures and parametrization)
- pytest-html (HTML report)

## Project structure
```
saucedemo-selenium-pytest/
├── conftest.py          # fixtures: browser setup/teardown, logged-in page, screenshot on failure
├── pytest.ini           # PyTest settings and HTML report option
├── requirements.txt
├── pages/               # Page Object Model
│   ├── base_page.py     # shared helpers with explicit waits
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
└── tests/
    ├── test_login.py
    ├── test_sorting.py
    ├── test_cart.py
    └── test_checkout.py
```

## Test cases (12)
| Module | Test case |
|---|---|
| Login (3) | Valid login opens the products page |
| | Invalid credentials show an error |
| | Locked-out user shows an error |
| Sorting (4) | Name A to Z / Name Z to A |
| | Price low to high / Price high to low |
| Cart (2) | Adding an item updates the cart badge and cart |
| | Removing an item empties the cart |
| Checkout (3) | Order completes with valid details |
| | Missing first name shows an error |
| | Missing postal code shows an error |

## How to run
Requires Google Chrome installed and an internet connection.

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run all tests (opens Chrome)
pytest

# Run without a visible browser window
pytest --headless

# Run one file or one test
pytest tests/test_login.py
pytest -k "locked_out"
```

After a run, open `reports/report.html` in a browser for the test report.
Screenshots of any failed test are saved in `reports/screenshots/`.

## PyTest concepts used
- **Fixtures** (`conftest.py`): open and close the browser, log in, and prepare the checkout form once, so tests stay short.
- **Parametrization** (`@pytest.mark.parametrize`): one test function runs with several data sets (login errors, sort options, checkout errors).
- **Page Object Model**: locators and page actions live in `pages/`, tests only describe what is being checked.
- **Explicit waits**: `WebDriverWait` waits for elements to be ready instead of fixed `sleep` delays.
- **Hooks**: `pytest_runtest_makereport` takes a screenshot when a test fails.
