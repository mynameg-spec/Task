"""
base_page.py
Parent class (OOP inheritance) for all page objects.
Every action waits explicitly with WebDriverWait. No sleep() is used.
Selenium exceptions are caught here and turned into clear messages.
"""
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    ElementNotInteractableException,
    NoSuchElementException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import WAIT_SECONDS


class BasePage:
    """Common actions shared by all pages."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def open(self, url):
        self.driver.get(url)

    def find_visible(self, locator):
        """Wait until the element is visible and return it. Raises NoSuchElementException."""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise NoSuchElementException(f"Not visible within {WAIT_SECONDS}s: {locator}") from None

    def is_visible(self, locator, seconds=WAIT_SECONDS):
        """True if the element becomes visible within the time, otherwise False."""
        try:
            WebDriverWait(self.driver, seconds).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def click(self, locator):
        """Wait until clickable, then click. Falls back to a JavaScript click if something covers it."""
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", self.find_visible(locator))
        except TimeoutException:
            raise NoSuchElementException(f"Not clickable within {WAIT_SECONDS}s: {locator}") from None

    def type_text(self, locator, text):
        """Wait for the box, clear it and type."""
        element = self.find_visible(locator)
        try:
            element.clear()
            element.send_keys(text)
        except ElementNotInteractableException:
            raise ElementNotInteractableException(f"Cannot type into: {locator}") from None
