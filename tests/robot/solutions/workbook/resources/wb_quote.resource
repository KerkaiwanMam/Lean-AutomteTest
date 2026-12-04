*** Settings ***
Documentation       Workbook 1.4 — user keywords for the ShopLab price quote (REQ-PRC-01..06).
...                 Shows: [Arguments] with defaults, named arguments, RETURN, embedded arguments,
...                 and [Documentation] that says WHY a keyword exists, not only what it does.
Resource            ../../../resources/api/shoplab_api.resource


*** Variables ***
# REQ-PRC-03: standard shipping is 50 THB and free when (subtotal - discount) >= 1,000 THB
${STANDARD_SHIPPING}        50
${FREE_SHIPPING_FROM}       1000
# REQ-PRC-05: VAT 7% on (subtotal - discount + shipping), rounded to 2 decimals
${VAT_RATE}                 0.07


*** Keywords ***
Fresh Customer With Cart
    [Documentation]    Why: every test gets its own customer, so tests can run in any order and in parallel
    ...    (pabot) without sharing a cart. Returns the session alias to use.
    [Arguments]    ${sku}    ${qty}=1
    ${user}=    Create Test User
    Login Via API    ${user}    alias=quote
    Add To Cart Via API    ${sku}    ${qty}    alias=quote
    RETURN    quote

Get Quote
    [Documentation]    Asks the server for the quote of the current cart. ``coupon`` is optional.
    [Arguments]    ${alias}=quote    ${shipping_method}=standard    ${coupon}=${None}
    ${body}=    Create Dictionary    shippingMethod=${shipping_method}
    IF    $coupon is not None    Set To Dictionary    ${body}    couponCode=${coupon}
    ${resp}=    POST On Session    ${alias}    /api/cart/quote    json=${body}    expected_status=200
    RETURN    ${resp.json()}

Quote Should Follow Pricing Rules
    [Documentation]    Why: checks every field against REQ-PRC instead of a hard-coded total, so the test
    ...    still explains itself when it fails ("shipping was 50, expected 0 because subtotal is 1000").
    [Arguments]    ${quote}    ${expected_discount}=0
    VAR    ${after_discount}    ${{ round(${quote}[subtotal] - ${expected_discount}, 2) }}
    VAR    ${shipping}    ${{ 0 if ${after_discount} >= ${FREE_SHIPPING_FROM} else ${STANDARD_SHIPPING} }}
    VAR    ${vat}    ${{ round((${after_discount} + ${shipping}) * ${VAT_RATE}, 2) }}
    Should Be Equal As Numbers    ${quote}[discount]    ${expected_discount}
    ...    msg=Discount is ${quote}[discount], expected ${expected_discount}
    Should Be Equal As Numbers    ${quote}[shipping]    ${shipping}
    ...    msg=Shipping is ${quote}[shipping], expected ${shipping} because subtotal after discount is ${after_discount} (REQ-PRC-03)
    Should Be Equal As Numbers    ${quote}[vat]    ${vat}
    ...    msg=VAT is ${quote}[vat], expected ${vat} = 7% of ${after_discount} + ${shipping} (REQ-PRC-05)
    Should Be Equal As Numbers    ${quote}[total]    ${{ round(${after_discount} + ${shipping} + ${vat}, 2) }}

Cart With "${sku}" Should Have Shipping ${expected}
    [Documentation]    Embedded arguments: the keyword name reads like the test case, e.g.
    ...    ``Cart With "ELEC-003" Should Have Shipping 0``.
    ${alias}=    Fresh Customer With Cart    ${sku}
    ${quote}=    Get Quote    ${alias}
    Should Be Equal As Numbers    ${quote}[shipping]    ${expected}
    ...    msg=${sku}: subtotal ${quote}[subtotal] gave shipping ${quote}[shipping], expected ${expected}
