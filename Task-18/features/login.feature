@allure.label.epic:Zen_Portal
Feature: Zen portal login and logout
  As a student I want to log in to and out of the Zen portal
  so that I can reach my classes safely.

  Background:
    Given the user is on the Zen portal login page

  @positive @needs_login
  Scenario: Successful login
    When the user logs in with the valid user name and password
    Then the dashboard is displayed

  @negative
  Scenario Outline: Unsuccessful login
    When the user logs in with the "<case>" data from the JSON file
    Then the user stays on the login page
    And an error is shown

    Examples:
      | case           |
      | wrong_password |
      | unknown_user   |

  @positive
  Scenario: Username and Password boxes are displayed and enabled
    Then the username box is displayed and enabled
    And the password box is displayed and enabled

  @positive
  Scenario: Submit button is displayed and enabled
    Then the submit button is displayed and enabled

  @negative
  Scenario: Submitting empty boxes does not log in
    When the user presses the submit button
    Then the user stays on the login page

  @positive @needs_login
  Scenario: Logout returns to the login page
    Given the user is logged in
    When the user clicks Logout
    Then the user is back on the login page
