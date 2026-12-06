"""
base_page.py
Parent class (OOP inheritance) for every page object.
Every action waits explicitly for the element. No sleep() is used.
"""
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeout

from config import WAIT_MS
from exceptions import ElementNotFoundError


class BasePage:
    """Common actions shared by all pages."""

    def __init__(self, page):
        self.page = page          # Playwright Page object

    def open(self, url):
        """Open a URL and wait until the page has loaded."""
        self.page.goto(url, wait_until="domcontentloaded", timeout=WAIT_MS * 2)

    def wait_visible(self, selector):
        """Explicit wait: wait until the element is visible and return its locator."""
        locator = self.page.locator(selector).first
        try:
            locator.wait_for(state="visible", timeout=WAIT_MS)
        except PlaywrightTimeout:
            raise ElementNotFoundError(f"Not visible within {WAIT_MS} ms: {selector}") from None
        return locator

    def is_visible(self, selector, timeout_ms=WAIT_MS):
        """True if the element becomes visible within the time, else False (no exception)."""
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout_ms)
            return True
        except PlaywrightTimeout:
            return False

    def click(self, selector):
        """Wait for the element, then click it."""
        try:
            self.wait_visible(selector).click(timeout=WAIT_MS)
        except PlaywrightError as error:
            raise ElementNotFoundError(f"Could not click {selector}: {error}") from None

    def type_text(self, selector, text):
        """Wait for the element, clear it and type the text."""
        self.wait_visible(selector).fill(text)

    def text_of(self, selector):
        """Return the visible text of an element."""
        return self.wait_visible(selector).inner_text().strip()
