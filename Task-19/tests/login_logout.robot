*** Settings ***
Documentation     Task 19: log in to RobotSpareBin Industries, verify the landing page, log out.
Resource          ../resources/keywords.resource
Test Teardown     Close All Browsers

*** Test Cases ***
Valid Login And Logout
    [Documentation]    Open the application, log in with valid credentials, verify the landing
    ...                page element, log out.
    [Tags]    positive
    Open Browser To Login Page
    Login                 ${USERNAME}    ${PASSWORD}
    Verify Login
    Logout

Invalid Login Shows An Error
    [Documentation]    A wrong password must not log the user in. An error message is shown.
    [Tags]    negative
    Open Browser To Login Page
    Login                 ${USERNAME}    ${WRONG_PASSWORD}
    Verify Login Failed
