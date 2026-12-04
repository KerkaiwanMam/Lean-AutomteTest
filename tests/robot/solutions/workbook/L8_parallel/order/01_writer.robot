*** Settings ***
Documentation    Workbook 8.4 (part 2) — solution. A global variable lives in one process only; a parallel
...    value is stored by the PabotLib server that all processes share.
Library    pabot.PabotLib


*** Test Cases ***
Writer Creates The Order
    Sleep    1s    reason=stands in for the time it takes to create an order
    Set Parallel Value For Key    order_id    ORD-0001
