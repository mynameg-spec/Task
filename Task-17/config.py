"""
config.py
All settings in one place. Nothing secret is stored in the code.

Set these before running (Windows Command Prompt shown):
    set ZEN_USERNAME=your_email
    set ZEN_PASSWORD=your_password
Optional:
    set ZEN_BASE_URL=https://www.zenclass.in/login     (the default)
    set HEADLESS=true                                   (default is false: a visible browser)
    set CHROME_PATH=C:\\path\\to\\chrome.exe             (only if you want a specific browser)
"""
import os

# Login page of the Zen portal. Change it if your portal address is different.
BASE_URL = os.getenv("ZEN_BASE_URL", "https://www.zenclass.in/login")

# Credentials come from environment variables, never from this file.
USERNAME = os.getenv("ZEN_USERNAME", "")
PASSWORD = os.getenv("ZEN_PASSWORD", "")

# A password that is certainly wrong, used by the unsuccessful login test.
WRONG_PASSWORD = "this-password-is-wrong-123"
WRONG_USERNAME = "nobody.here@example.com"

# Explicit wait time in milliseconds (Playwright uses milliseconds).
WAIT_MS = 15_000

HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
CHROME_PATH = os.getenv("CHROME_PATH") or None   # None = use the browser Playwright installed

HAVE_CREDENTIALS = bool(USERNAME and PASSWORD)
