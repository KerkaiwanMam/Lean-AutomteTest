*** Settings ***
Documentation       Workbook 1.4 — writing your own keywords (handbook chapter 5).
...                 Free-shipping boundary of REQ-PRC-03 with the seeded prices: BOOK-002 999, ELEC-003 1000, BOOK-001 1001.
...                 In Bug Mode (BUG-01: ">" instead of ">=") the 1000 case must fail.
Resource            resources/wb_quote.resource
Test Tags           workbook    level1    api    REQ-PRC-03


*** Test Cases ***
Below The Threshold Pays Shipping
    Cart With "BOOK-002" Should Have Shipping 50

Exactly The Threshold Ships Free
    Cart With "ELEC-003" Should Have Shipping 0

Above The Threshold Ships Free
    Cart With "BOOK-001" Should Have Shipping 0

Quote Of Two Items Follows Every Pricing Rule
    ${alias}=    Fresh Customer With Cart    sku=HOME-005    qty=2
    ${quote}=    Get Quote    alias=${alias}    shipping_method=standard
    Quote Should Follow Pricing Rules    ${quote}

Coupon SAVE10 Gives Ten Percent
    [Tags]    REQ-PRC-02
    ${alias}=    Fresh Customer With Cart    BOOK-003
    ${quote}=    Get Quote    ${alias}    coupon=SAVE10
    Quote Should Follow Pricing Rules    ${quote}    expected_discount=${{ round(${quote}[subtotal] * 0.10, 2) }}
