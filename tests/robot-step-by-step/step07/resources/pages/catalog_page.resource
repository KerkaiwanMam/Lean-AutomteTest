*** Settings ***
Documentation       หน้ารายการสินค้า (/)
Resource            ../common.resource


*** Variables ***
${SEARCH_INPUT}         data-testid=search-input
${SEARCH_BUTTON}        data-testid=search-button
${CATEGORY_SELECT}      data-testid=category-select
${PRODUCT_CARD}         data-testid=product-card
${RESULT_SUMMARY}       data-testid=result-summary
${LOADING}              data-testid=loading


*** Keywords ***
Wait For Product List
    Wait For Elements State    ${LOADING}    hidden
    Wait For Condition    Text    ${RESULT_SUMMARY}    !=    ${EMPTY}

Search Products
    [Arguments]    ${term}
    Fill Text    ${SEARCH_INPUT}    ${term}
    Click    ${SEARCH_BUTTON}
    Wait For Product List

Filter By Category
    [Arguments]    ${category}
    Select Options By    ${CATEGORY_SELECT}    value    ${category}
    Wait For Product List

Product Count Should Be
    [Arguments]    ${count}
    Get Element Count    ${PRODUCT_CARD}    ==    ${count}
