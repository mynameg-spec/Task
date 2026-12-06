"""
dashboard_page.py
Page object for the page shown after a successful login, and the Logout action.

The profile menu and the Logout item differ between portals, so both are
written as flexible locators. Change them if your portal uses other words.
"""
from playwright.sync_api import TimeoutError as PlaywrightTimeout

from config import WAIT_MS
from pages.base_page import BasePage
from exceptions import LogoutFailedError


class DashboardPage(BasePage):
    """Page shown after login."""

    # ----- locators -----
    PROFILE_MENU = "[aria-label*='profile' i], [aria-label*='account' i], [data-testid='profile-menu']"
    LOGOUT = "text=/^\\s*(log\\s?out|sign\\s?out)\\s*$/i"

    def is_loaded(self):
        """True once the login page is gone (the password box no longer exists), else False."""
        try:
            self.page.locator("input[type='password']").first.wait_for(state="detached", timeout=WAIT_MS)
            return True
        except PlaywrightTimeout:
            return False

    def logout(self):
        """Open the profile menu if there is one, then click Logout."""
        if self.is_visible(self.PROFILE_MENU, timeout_ms=3000):
            self.click(self.PROFILE_MENU)
        self.click(self.LOGOUT)
        if not self.is_visible("input[type='password']"):
            raise LogoutFailedError("Still logged in after clicking Logout")
