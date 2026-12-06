"""
test_zen_login_logout.py
The five areas asked in Task 17, each with a clear test name.

 a) Successful login
 b) Unsuccessful login
 c) Username and Password input boxes
 d) Submit button works or not
 e) Logout button
"""
import pytest

from config import USERNAME, PASSWORD, WRONG_PASSWORD, WRONG_USERNAME
from exceptions import ElementNotFoundError
from pages.dashboard_page import DashboardPage


# ---------------------------------------------------------------- c) input boxes
@pytest.mark.positive
def test_username_and_password_boxes_are_visible_and_enabled(login_page):
    assert login_page.username_box().is_visible() and login_page.username_box().is_enabled()
    assert login_page.password_box().is_visible() and login_page.password_box().is_enabled()


@pytest.mark.positive
def test_password_box_hides_the_typed_text(login_page):
    login_page.enter_password("secret-text")
    assert login_page.password_box().get_attribute("type") == "password"


@pytest.mark.negative
def test_a_box_that_does_not_exist_raises_our_exception(login_page):
    with pytest.raises(ElementNotFoundError):
        login_page.wait_visible("#no-such-box-on-this-page")


# ---------------------------------------------------------------- d) submit button
@pytest.mark.positive
def test_submit_button_is_visible_and_enabled(login_page):
    assert login_page.submit_button().is_visible()
    assert login_page.submit_button().is_enabled()


@pytest.mark.negative
def test_submit_with_empty_boxes_does_not_log_in(login_page):
    login_page.click_submit()
    assert login_page.still_on_login_page()


# ---------------------------------------------------------------- b) unsuccessful login
@pytest.mark.negative
@pytest.mark.needs_login   # uses a made-up user, but is only run when you chose to run against a portal
def test_unsuccessful_login_with_wrong_password(login_page):
    login_page.login(USERNAME, WRONG_PASSWORD)
    assert login_page.still_on_login_page()
    assert login_page.error_is_shown()


@pytest.mark.negative
@pytest.mark.needs_login
def test_unsuccessful_login_with_unknown_user(login_page):
    login_page.login(WRONG_USERNAME, WRONG_PASSWORD)
    assert login_page.still_on_login_page()


# ---------------------------------------------------------------- a) successful login
@pytest.mark.positive
@pytest.mark.needs_login
def test_successful_login_leaves_the_login_page(login_page, page):
    login_page.login(USERNAME, PASSWORD)
    assert DashboardPage(page).is_loaded()


# ---------------------------------------------------------------- e) logout
@pytest.mark.positive
@pytest.mark.needs_login
def test_logout_returns_to_the_login_page(login_page, page):
    login_page.login(USERNAME, PASSWORD)
    dashboard = DashboardPage(page)
    assert dashboard.is_loaded()
    dashboard.logout()
    assert login_page.still_on_login_page()
