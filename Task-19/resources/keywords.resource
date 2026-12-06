*** Settings ***
Documentation    Reusable keywords for Task 19 (keyword driven testing).
...              Each keyword does one job and says what it does.
Library          SeleniumLibrary
Library          BuiltIn
Resource         variables.resource

*** Keywords ***
Open Browser To Login Page
    [Documentation]    Opens Chrome (headless if HEADLESS is True) and goes to the application.
    ...                Then waits until the user name box is visible, so no fixed sleep is needed.
    IF    ${HEADLESS}
        Open Browser    ${URL}    ${BROWSER}    options=add_argument("--headless=new");add_argument("--window-size=1280,800")
    ELSE
        Open Browser    ${URL}    ${BROWSER}
    END
    # Headless Chrome ignores Maximize, so set a real desktop size. A small window hides the
    # LOG IN button below the page fold and the click is intercepted.
    Set Window Size    1280    900
    Wait Until Element Is Visible    ${USERNAME_FIELD}    timeout=${WAIT}

Login
    [Documentation]    Types the given user name and password and presses the LOG IN button.
    [Arguments]    ${user}    ${password}
    Input Text         ${USERNAME_FIELD}    ${user}
    Input Password     ${PASSWORD_FIELD}    ${password}
    Click Button       ${LOGIN_BUTTON}

Verify Login
    [Documentation]    Passes only if the landing page element is present. That element is shown
    ...                only to a logged in user, so its presence proves the login worked.
    Wait Until Element Is Visible    ${LANDING_PAGE_FORM}    timeout=${WAIT}
    Element Should Be Visible        ${LOGOUT_BUTTON}

Logout
    [Documentation]    Presses the Log out button and checks that the login box is shown again.
    Click Button    ${LOGOUT_BUTTON}
    Wait Until Element Is Visible    ${USERNAME_FIELD}    timeout=${WAIT}
    Element Should Not Be Visible    ${LANDING_PAGE_FORM}

Verify Login Failed
    [Documentation]    Passes when the login box and an error message are still shown.
    Wait Until Element Is Visible    ${ERROR_MESSAGE}    timeout=${WAIT}
    Element Should Contain           ${ERROR_MESSAGE}    Invalid username or password
    Element Should Be Visible        ${USERNAME_FIELD}
