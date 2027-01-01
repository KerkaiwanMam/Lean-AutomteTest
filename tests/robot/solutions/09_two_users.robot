*** Settings ***
Documentation       ⚠️ SPOILER (instructor key; this repository is public) — reference solution for Lab 12.6.
...
...                 Run (ShopLab running), from tests/robot:
...                     robot --outputdir results/lab12-6 solutions/09_two_users.robot
Resource            ../resources/common.resource
Suite Setup         Open ShopLab Browser
Test Setup          Create Two Customers
Test Teardown       Close Context    ALL
Test Tags           ui    session


*** Variables ***
${CART_ITEM}        data-testid=cart-row
${CART_EMPTY}       data-testid=cart-empty


*** Test Cases ***
Carts Of Two Users Are Separate
    ${first}=    Open Page As User    ${A}
    Add To Cart Via API    BOOK-002    1    # the API session still belongs to A, the last login
    Go To    ${BASE_URL}/cart
    Get Element Count    ${CART_ITEM}    ==    1
    Open Page As User    ${B}    /cart
    Wait For Elements State    ${CART_EMPTY}    visible
    Switch Context    ${first}
    Reload
    Get Element Count    ${CART_ITEM}    ==    1

Review Of One User Is Visible To Another
    ${id}=    Get Product Id By Sku    BOOK-002
    Open Page As User    ${A}    /product?id=${id}
    Select Options By    data-testid=review-rating    value    5
    Fill Text    data-testid=review-comment    Written by ${A}[username]
    Click    data-testid=review-submit
    Get Text    data-testid=review-list    contains    Written by ${A}[username]
    Open Page As User    ${B}    /product?id=${id}
    Get Text    data-testid=review-list    contains    Written by ${A}[username]


*** Keywords ***
Create Two Customers
    ${first}=    Create Test User
    ${second}=    Create Test User
    VAR    ${A}    ${first}    scope=TEST
    VAR    ${B}    ${second}    scope=TEST
