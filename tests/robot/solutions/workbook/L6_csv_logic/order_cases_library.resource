*** Settings ***
Documentation       Workbook 6.6 — solution: the thin Robot layer over order_cases.py. Keyword names, arguments
...                 and default values are the same as the legacy order_cases_keywords.resource, so a suite
...                 switches by changing its ONE Resource line. No rule lives here — only the column lists,
...                 because suites read and override those as variables.
Library             order_cases.py


*** Variables ***
@{ORDER_CASE_COLUMNS}       Test Case ID    username    product    quantity    coupon
@{ORDER_CASE_REQUIRED}      Test Case ID    username    product    quantity


*** Keywords ***
Read Order Cases From CSV
    [Documentation]    Reads the order test cases (UTF-8, with or without BOM). Trims every value, drops rows
    ...    where every column is empty, and checks columns, required values, IDs and quantity.
    ...    Returns a list of dictionaries, one per row, in file order.
    [Arguments]    ${csv_path}
    ${cases}=    order_cases.Read Order Cases    ${csv_path}    ${ORDER_CASE_COLUMNS}    ${ORDER_CASE_REQUIRED}
    RETURN    ${cases}

Select Order Cases
    [Documentation]    Keeps only the cases whose Test Case ID is listed in ${ids} ("TC-01; TC-03"), in FILE
    ...    order. Empty ${ids} = keep all. An unknown ID is an error, never silently skipped.
    [Arguments]    ${cases}    ${ids}=${EMPTY}
    ${selected}=    order_cases.Select Order Cases    ${cases}    ${ids}
    RETURN    ${selected}
