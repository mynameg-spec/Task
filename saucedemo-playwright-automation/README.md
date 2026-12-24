# SauceDemo Test Automation (Python + Playwright)

Author: Gayatri

I automated the main user journeys of https://www.saucedemo.com: login, logout, product selection, cart, checkout, sorting and Reset App State.

## Tools
Python, Playwright, pytest, pytest-playwright, pytest-html.

## Project structure
    conftest.py          shared setup and screenshot on failure
    pytest.ini           site address, report and log settings
    pages/               Page Object Model (BasePage and one class per screen)
    keywords/            small keyword-driven engine
    test_data/           users, invalid logins, checkout data, keyword scripts
    tests/               test cases TC-01 to TC-10
    utils/               reads the JSON test data

## Features
- Page Object Model with a common BasePage
- Data-driven tests from JSON files
- Keyword-driven tests (steps written as data)
- No fixed sleeps: Playwright auto-waiting and `expect`
- Clear error messages when an action fails
- Screenshot of the order summary, and of any failed test
- HTML report and log file

## Setup
Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Or on Mac or Linux:

    source .venv/bin/activate

Then install:

    pip install -r requirements.txt
    playwright install chromium

## Run
    pytest                            all tests
    pytest -m smoke                   smoke tests
    pytest --headed --slowmo 500      watch the browser

Random products: each run picks 4 of the 6 products. The seed is written in `reports/test_run.log`. To repeat a run, set it first:

    $env:RANDOM_SEED=7; pytest        (Windows PowerShell)
    RANDOM_SEED=7 pytest              (Mac or Linux)

## Reports
- `reports/report.html`
- `reports/test_run.log`
- `screenshots/`

## Test coverage
| Test case | File |
|---|---|
| TC-01 predefined users | tests/test_tc01_login_users.py |
| TC-02 invalid login | tests/test_tc02_invalid_login.py |
| TC-03 logout | tests/test_tc03_logout.py |
| TC-04 cart icon | tests/test_tc04_cart_icon.py |
| TC-05 to TC-07 random products and cart | tests/test_tc05_to_07_cart.py |
| TC-08 checkout | tests/test_tc08_checkout.py |
| TC-09 sorting | tests/test_tc09_sorting.py |
| TC-10 reset app state | tests/test_tc10_reset.py |

## Defect found
After "Reset App State" the cart badge is cleared, but the product buttons still show "Remove" until the page is refreshed. Expected: they show "Add to cart". The test is marked `xfail`, so the run stays green while the defect is open. When the defect is fixed, the test will fail and remind me to remove the mark.

## Limitations
- Tested on Chromium only.
- TC-01 checks that each user can or cannot log in. It does not check the visual problems of `problem_user` and `visual_user`.
