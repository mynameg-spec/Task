"""
config.py
Settings in one place. Nothing secret is stored in the code.

Set these in the terminal before running (Windows Command Prompt shown):
    set ZEN_USERNAME=your_email
    set ZEN_PASSWORD=your_password
Optional:
    set ZEN_BASE_URL=https://www.zenclass.in/login      (the default)
    set HEADLESS=true                                    (default is a visible browser)
"""
import json
import os

BASE_URL = os.getenv("ZEN_BASE_URL", "https://www.zenclass.in/login")
USERNAME = os.getenv("ZEN_USERNAME", "")
PASSWORD = os.getenv("ZEN_PASSWORD", "")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
HAVE_CREDENTIALS = bool(USERNAME and PASSWORD)

# Explicit wait time in seconds
WAIT_SECONDS = 15

# Wrong credentials live in a JSON file, so data is separate from the steps
_DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                          "test_data", "invalid_logins.json")


def load_invalid_login(case_name):
    """Return the (username, password) of a named case from test_data/invalid_logins.json."""
    with open(_DATA_FILE, encoding="utf-8") as data_file:
        case = json.load(data_file)[case_name]
    # "VALID_USER" means: use the real user name from the environment, with the wrong password
    username = USERNAME or "someone@example.com" if case["username"] == "VALID_USER" else case["username"]
    return username, case["password"]
