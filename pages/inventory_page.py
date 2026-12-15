from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    """The products page shown after a successful login."""

    TITLE = (By.CSS_SELECTOR, ".title")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def title(self):
        return self.text_of(self.TITLE)

    def sort_by(self, option_value):
        """option_value is one of: az, za, lohi, hilo"""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)

    def product_names(self):
        self.find(self.ITEM_NAMES)
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def product_prices(self):
        self.find(self.ITEM_PRICES)
        return [
            float(e.text.replace("$", ""))
            for e in self.driver.find_elements(*self.ITEM_PRICES)
        ]

    def add_to_cart(self, product_slug):
        self.click((By.ID, f"add-to-cart-{product_slug}"))
        # Wait for the button to flip to "Remove" so we know the cart updated
        self.find((By.ID, f"remove-{product_slug}"))

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
        return CartPage(self.driver)
