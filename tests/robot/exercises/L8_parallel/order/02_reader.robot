*** Settings ***
Documentation    Workbook 8.4 (part 2) — STARTER. Reads the order id that writer.robot created.


*** Test Cases ***
Reader Finds The Order
    Should Be Equal    ${ORDER_ID}    ORD-0001
