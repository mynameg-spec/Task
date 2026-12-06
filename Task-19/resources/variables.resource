*** Settings ***
Documentation    All reusable data for Task 19 in one place: the URL, the login,
...              and the locators. Change a value here and every test follows.
...
...              The user name and password are the demo login that the practice site
...              itself prints on its login page, so they are safe to keep here.

*** Variables ***
# ----- Application and browser -----
${URL}                  https://robotsparebinindustries.com/
${BROWSER}              chrome
${HEADLESS}             ${FALSE}      # run with:  robot --variable HEADLESS:True tests

# ----- Demo login (published on the site's own login page) -----
${USERNAME}             maria
${PASSWORD}             thoushallnotpass
${WRONG_PASSWORD}       not-the-password

# ----- Locators -----
${USERNAME_FIELD}       id:username
${PASSWORD_FIELD}       id:password
${LOGIN_BUTTON}         css:button[type='submit']
${LANDING_PAGE_FORM}    id:sales-form      # appears only after a successful login
${LOGOUT_BUTTON}        id:logout
${ERROR_MESSAGE}        css:.alert-warning

# ----- Waiting -----
${WAIT}                 10s
