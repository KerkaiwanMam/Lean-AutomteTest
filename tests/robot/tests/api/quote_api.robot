*** Settings ***
Documentation       Pricing decision table (REQ-PRC) at API level — data-driven with Test Template (Module 13 §9).
...                 The table and the oracle are the same as in ui/03_cart_pricing.robot; only the layer differs.
...                 All 11 rules run here (cheap); the UI suite keeps 9 of them to prove that the page shows them.
Resource            ../../resources/api/contract.resource
Library             ../../libraries/ShopLabLibrary.py
Suite Setup         Load ShopLab Contract
Test Template       Quote Should Follow Pricing Rules
Test Tags           api    pricing    data-driven


*** Test Cases ***                          SKU         QTY    COUPON       SHIPPING    DISCOUNT    FREESHIP    COUPON ERROR
R1 Below Free Shipping Threshold            BOOK-002    1      ${NONE}      standard    0           False       ${NONE}
    [Tags]    REQ-PRC-03
R2 Exactly On Threshold (BUG-01)            ELEC-003    1      ${NONE}      standard    0           False       ${NONE}
    [Tags]    REQ-PRC-03
R3 Above Threshold                          BOOK-001    1      ${NONE}      standard    0           False       ${NONE}
    [Tags]    REQ-PRC-03
R4 Discount Applied Before VAT (BUG-02)     ELEC-003    1      SAVE10       standard    100         False       ${NONE}
    [Tags]    REQ-PRC-02
R5 Percent Discount Is Capped               ELEC-004    1      SAVE10       standard    500         False       ${NONE}
    [Tags]    REQ-PRC-02
R6 Fixed Coupon Above Minimum               FASH-003    1      BIG500       standard    500         False       ${NONE}
    [Tags]    REQ-PRC-02
R7 Fixed Coupon Below Minimum               FASH-001    1      BIG500       standard    0           False       COUPON_MIN_SUBTOTAL
    [Tags]    REQ-PRC-07
R8 Free Shipping Coupon                     FASH-001    1      FREESHIP     standard    0           True        ${NONE}
    [Tags]    REQ-PRC-02
R9 Expired Coupon Is Rejected (BUG-07)      FASH-001    1      EXPIRED20    standard    0           False       COUPON_EXPIRED
    [Tags]    REQ-PRC-07
R10 Unknown Coupon Is Invalid               FASH-001    1      NOPE         standard    0           False       COUPON_INVALID
    [Tags]    REQ-PRC-07
R11 Express Shipping Always Charged         ELEC-001    1      ${NONE}      express     0           False       ${NONE}
    [Tags]    REQ-PRC-04


*** Keywords ***
Quote Should Follow Pricing Rules
    [Documentation]    One row = one customer, one cart, one quote. Every row checks shape, numbers and coupon result.
    [Arguments]    ${sku}    ${qty}    ${coupon}    ${shipping}    ${discount}    ${free_ship}    ${coupon_error}
    ${user}=    Create Test User
    Login Via API    ${user}
    ${cart}=    Add To Cart Via API    ${sku}    ${qty}
    ${body}=    Create Dictionary    shippingMethod=${shipping}
    IF    $coupon is not None    Set To Dictionary    ${body}    couponCode=${coupon}
    ${resp}=    POST On Session    shoplab    /api/cart/quote    json=${body}    expected_status=200
    Response Should Match Schema    ${resp}    Quote
    ${expected}=    Expected Quote    ${cart.json()}[subtotal]    ${discount}    ${shipping}    ${free_ship}
    Dictionary Should Contain Sub Dictionary    ${resp.json()}    ${expected}
    Should Be Equal    ${resp.json()}[couponError]    ${coupon_error}
