*** Settings ***
Documentation     Task 20: four test cases for https://www.saucedemo.com/
Resource          ../resources/keywords.resource
Test Setup        Open Sauce Demo
Test Teardown     Close All Browsers

*** Test Cases ***
TC1 Valid Login Lands On Products Page
    [Documentation]    Log in with standard_user / secret_sauce and verify the products page.
    [Tags]    login    positive
    Login As Valid User

TC2 Invalid Login Shows Error Message
    [Documentation]    Wrong credentials must show the error and keep the user on the login page.
    [Tags]    login    negative
    Login With    ${INVALID_USER}    ${INVALID_PASSWORD}
    Verify Login Error

TC3 Added Product Is Listed In Cart
    [Documentation]    Log in, add one product, open the cart and verify it is listed.
    [Tags]    cart
    Login As Valid User
    Add Product To Cart    ${PRODUCT_1}
    Open Cart
    Cart Should Contain Only    ${PRODUCT_1}

TC4 Checkout Summary Lists Correct Items And Quantities
    [Documentation]    Add three products, go to checkout, and verify the summary shows exactly
    ...                those items, each with quantity 1.
    [Tags]    checkout
    Login As Valid User
    Add Product To Cart    ${PRODUCT_1}
    Add Product To Cart    ${PRODUCT_2}
    Add Product To Cart    ${PRODUCT_3}
    Open Cart
    Proceed To Checkout Overview
    Cart Should Contain Only    ${PRODUCT_1}    ${PRODUCT_2}    ${PRODUCT_3}
