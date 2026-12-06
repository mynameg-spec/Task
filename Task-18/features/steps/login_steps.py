"""
login_steps.py
Step definitions: each Gherkin sentence in login.feature is matched to a function here.
The steps contain no locators; they only call the page objects.
"""
from behave import given, then, when

from utils.config import PASSWORD, USERNAME, load_invalid_login


@given("the user is on the Zen portal login page")
def step_open_login_page(context):
    context.login_page.load()


@given("the user is logged in")
def step_logged_in(context):
    context.login_page.login(USERNAME, PASSWORD)
    assert context.dashboard_page.is_loaded(), "Login did not reach the dashboard"


@when("the user logs in with the valid user name and password")
def step_valid_login(context):
    context.login_page.login(USERNAME, PASSWORD)


@when('the user logs in with the "{case}" data from the JSON file')
def step_invalid_login(context, case):
    username, password = load_invalid_login(case)
    context.login_page.login(username, password)


@when("the user presses the submit button")
def step_press_submit(context):
    context.login_page.click_submit()


@when("the user clicks Logout")
def step_logout(context):
    context.dashboard_page.logout()


@then("the dashboard is displayed")
def step_dashboard_displayed(context):
    assert context.dashboard_page.is_loaded(), "The login page is still shown"


@then("the user stays on the login page")
def step_still_on_login(context):
    assert context.login_page.still_on_login_page(), "The user left the login page"


@then("an error is shown")
def step_error_shown(context):
    assert context.login_page.error_is_shown(), "No error message was shown"


@then("the username box is displayed and enabled")
def step_username_box(context):
    box = context.login_page.username_box()
    assert box.is_displayed() and box.is_enabled()


@then("the password box is displayed and enabled")
def step_password_box(context):
    box = context.login_page.password_box()
    assert box.is_displayed() and box.is_enabled()
    assert box.get_attribute("type") == "password", "The password box does not hide the text"


@then("the submit button is displayed and enabled")
def step_submit_button(context):
    button = context.login_page.submit_button()
    assert button.is_displayed() and button.is_enabled()


@then("the user is back on the login page")
def step_back_on_login(context):
    assert context.login_page.still_on_login_page(), "Still logged in after Logout"
