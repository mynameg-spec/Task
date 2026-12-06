"""
dashboard_page.py
Page object for the page after login, with the Logout action.
Change the two locators if your portal uses other words.
"""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from utils.config import WAIT_SECONDS


class DashboardPage(BasePage):
    """Page shown after a successful login."""

    PROFILE_MENU = (By.CSS_SELECTOR, "[aria-label*='profile' i], [aria-label*='account' i], [data-testid='profile-menu']")
    LOGOUT = (By.XPATH, "//*[self::a or self::button or self::li or self::span]"
                        "[normalize-space()='Logout' or normalize-space()='Log out' or normalize-space()='Sign out']")

    def is_loaded(self):
        """True once the login page is gone (the password box no longer exists)."""
        try:
            WebDriverWait(self.driver, WAIT_SECONDS).until(
                EC.invisibility_of_element_located((By.CSS_SELECTOR, "input[type='password']")))
            return True
        except TimeoutException:
            return False

    def logout(self):
        """Open the profile menu if there is one, then click Logout."""
        if self.is_visible(self.PROFILE_MENU, seconds=3):
            self.click(self.PROFILE_MENU)
        self.click(self.LOGOUT)
