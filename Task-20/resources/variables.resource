*** Settings ***
Documentation    Reusable data for Task 20: URL, users, products and locators.
...              The user names and password are the public demo logins that
...              saucedemo.com prints on its own login page.

*** Variables ***
# ----- Application and browser -----
${URL}                  https://www.saucedemo.com/
${BROWSER}              chrome
${HEADLESS}             ${FALSE}      # run with:  robot --variable HEADLESS:True tests
${WAIT}                 10s

# ----- Demo logins (published on the site's login page) -----
${VALID_USER}           standard_user
${VALID_PASSWORD}       secret_sauce
${INVALID_USER}         invalid_user
${INVALID_PASSWORD}     wrong_password
${EXPECTED_ERROR}       Username and password do not match any user in this service

# ----- Checkout details (made up) -----
${FIRST_NAME}           Test
${LAST_NAME}            User
${POSTAL_CODE}          400706

# ----- Products used by the tests -----
${PRODUCT_1}            Sauce Labs Backpack
${PRODUCT_2}            Sauce Labs Bike Light
${PRODUCT_3}            Sauce Labs Bolt T-Shirt

# ----- Locators -----
${USERNAME_FIELD}       id:user-name
${PASSWORD_FIELD}       id:password
${LOGIN_BUTTON}         id:login-button
${ERROR_BOX}            css:[data-test='error']
${PAGE_TITLE}           css:[data-test='title']
${CART_LINK}            css:[data-test='shopping-cart-link']
${CART_BADGE}           css:[data-test='shopping-cart-badge']
${CART_ITEM_NAME}       css:[data-test='inventory-item-name']
${CART_ITEM_QTY}        css:[data-test='item-quantity']
${CHECKOUT_BUTTON}      id:checkout
${FIRST_NAME_FIELD}     id:first-name
${LAST_NAME_FIELD}      id:last-name
${POSTAL_FIELD}         id:postal-code
${CONTINUE_BUTTON}      id:continue
