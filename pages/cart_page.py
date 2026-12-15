from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def item_names(self):
        """Names of everything in the cart (empty list if the cart is empty)."""
        self.find(self.TITLE)  # make sure the cart page has loaded first
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def remove(self, product_slug):
        locator = (By.ID, f"remove-{product_slug}")
        self.click(locator)
        # Wait until the Remove button is gone, i.e. the item left the cart
        self.wait.until(EC.invisibility_of_element_located(locator))

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)
