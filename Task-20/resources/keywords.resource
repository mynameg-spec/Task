*** Settings ***
Documentation    Reusable keywords for the Sauce Demo tests (keyword driven testing).
Library          SeleniumLibrary
Library          Collections
Library          String
Library          BuiltIn
Resource         variables.resource

*** Keywords ***
Open Sauce Demo
    [Documentation]    Opens Chrome on the login page (headless if HEADLESS is True) and waits
    ...                for the user name box.
    IF    ${HEADLESS}
        Open Browser    ${URL}    ${BROWSER}    options=add_argument("--headless=new");add_argument("--window-size=1280,900")
    ELSE
        Open Browser    ${URL}    ${BROWSER}
    END
    # Headless Chrome ignores Maximize, so set a real desktop size.
    Set Window Size    1280    900
    Wait Until Element Is Visible    ${USERNAME_FIELD}    timeout=${WAIT}

Login With
    [Documentation]    Types the given user name and password and presses Login.
    [Arguments]    ${user}    ${password}
    Input Text        ${USERNAME_FIELD}    ${user}
    Input Password    ${PASSWORD_FIELD}    ${password}
    Click Button      ${LOGIN_BUTTON}

Login As Valid User
    [Documentation]    Logs in with the valid demo user and checks that the products page is shown.
    Login With    ${VALID_USER}    ${VALID_PASSWORD}
    Verify Products Page

Verify Products Page
    [Documentation]    Passes when the URL is the inventory page and its title reads Products.
    Wait Until Location Contains    /inventory.html    timeout=${WAIT}
    Element Text Should Be          ${PAGE_TITLE}    Products

Verify Login Error
    [Documentation]    Passes when the expected error message is shown and the user is still on
    ...                the login page.
    Wait Until Element Is Visible    ${ERROR_BOX}    timeout=${WAIT}
    Element Should Contain           ${ERROR_BOX}    ${EXPECTED_ERROR}
    Location Should Be               ${URL}

Add Product To Cart
    [Documentation]    Clicks Add to cart for the product with the given visible name.
    ...                The button id is the product name in lower case with dashes.
    [Arguments]    ${product_name}
    ${slug}=    Convert To Lower Case    ${product_name}
    ${slug}=    Replace String    ${slug}    ${SPACE}    -
    Click Button    id:add-to-cart-${slug}

Open Cart
    [Documentation]    Opens the cart page.
    Click Element    ${CART_LINK}
    Wait Until Location Contains    /cart.html    timeout=${WAIT}

Get Cart Item Names
    [Documentation]    Returns the list of product names currently shown in the cart.
    ${elements}=    Get WebElements    ${CART_ITEM_NAME}
    ${names}=       Create List
    FOR    ${element}    IN    @{elements}
        ${text}=    Get Text    ${element}
        Append To List    ${names}    ${text}
    END
    RETURN    ${names}

Cart Should Contain Only
    [Documentation]    Passes when the cart shows exactly the given product names, each with
    ...                quantity 1, and the cart badge shows the same count.
    [Arguments]    @{expected}
    ${actual}=    Get Cart Item Names
    Lists Should Be Equal    ${actual}    ${expected}    ignore_order=True
    ${count}=    Get Length    ${expected}
    Element Text Should Be    ${CART_BADGE}    ${count}
    ${quantities}=    Get WebElements    ${CART_ITEM_QTY}
    FOR    ${q}    IN    @{quantities}
        Element Text Should Be    ${q}    1
    END

Proceed To Checkout Overview
    [Documentation]    From the cart, goes to checkout, fills the details and reaches the summary.
    Click Button    ${CHECKOUT_BUTTON}
    Wait Until Element Is Visible    ${FIRST_NAME_FIELD}    timeout=${WAIT}
    Input Text      ${FIRST_NAME_FIELD}    ${FIRST_NAME}
    Input Text      ${LAST_NAME_FIELD}     ${LAST_NAME}
    Input Text      ${POSTAL_FIELD}        ${POSTAL_CODE}
    Click Button    ${CONTINUE_BUTTON}
    Wait Until Location Contains    /checkout-step-two.html    timeout=${WAIT}
    Element Text Should Be          ${PAGE_TITLE}    Checkout: Overview
