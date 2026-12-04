*** Settings ***
Documentation    Workbook 8.4 (part 2) — STARTER. The writer creates an order id that the reader suite needs.
...    Passes with robot (one process, writer runs first by file name). Fails with pabot. Find both reasons.


*** Test Cases ***
Writer Creates The Order
    Sleep    1s    reason=stands in for the time it takes to create an order
    Set Global Variable    ${ORDER_ID}    ORD-0001
