"""
Page Object Model (POM): every page of the website gets its own Python class
that stores that page's locators and actions. BasePage holds the helpers all
pages share, so tests never repeat Selenium details.
"""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        # Explicit wait: waits up to `timeout` seconds for a condition,
        # instead of a fixed time.sleep(). Faster and more reliable.
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        """Wait until the element is visible, then return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        """Wait until the element is clickable, then click it."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text
