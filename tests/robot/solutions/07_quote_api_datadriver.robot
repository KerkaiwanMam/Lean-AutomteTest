*** Settings ***
Documentation       ⚠️ SPOILER (instructor key; this repository is public) — reference solution for Lab 13.5.
...                 The SAME ../data/pricing.csv that drives the UI suite (Lab 12.2) drives the API here.
...
...                 Run (venv activated, ShopLab running), from tests/robot:
...                     robot --outputdir results/lab13-5 solutions/07_quote_api_datadriver.robot
...                 Prerequisite:  pip install robotframework-datadriver
Resource            ../resources/api/contract.resource
Library             ../libraries/ShopLabLibrary.py
Library             DataDriver    file=../data/pricing.csv    dialect=excel    encoding=utf-8
Suite Setup         Load ShopLab Contract
Test Template       Quote Should Follow Pricing Rules
Test Tags           api    pricing    data-driven


*** Variables ***
# The CSV holds the sentence the PAGE shows; the API answers with a code. This table translates one to the other.
&{COUPON_CODES}     Subtotal is too low for this coupon=COUPON_MIN_SUBTOTAL
...                 Coupon has expired=COUPON_EXPIRED
...                 Coupon code is invalid=COUPON_INVALID


*** Test Cases ***
Placeholder — replaced by one test case per row of pricing.csv
    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}


*** Keywords ***
Quote Should Follow Pricing Rules
    [Arguments]    ${sku}    ${qty}    ${coupon}    ${shipping}    ${discount}    ${free_ship}    ${message}
    ${user}=    Create Test User
    Login Via API    ${user}
    ${cart}=    Add To Cart Via API    ${sku}    ${qty}
    ${body}=    Create Dictionary    shippingMethod=${shipping}
    IF    $coupon is not None    Set To Dictionary    ${body}    couponCode=${coupon}
    ${resp}=    POST On Session    shoplab    /api/cart/quote    json=${body}    expected_status=200
    Response Should Match Schema    ${resp}    Quote
    ${expected}=    Expected Quote    ${cart.json()}[subtotal]    ${discount}    ${shipping}    ${free_ship}
    Dictionary Should Contain Sub Dictionary    ${resp.json()}    ${expected}
    # "Coupon SAVE10 applied" and ${NONE} are not errors, so the lookup falls back to None.
    ${expected_error}=    Evaluate    $COUPON_CODES.get($message)
    Should Be Equal    ${resp.json()}[couponError]    ${expected_error}
