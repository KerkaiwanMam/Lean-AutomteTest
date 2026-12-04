*** Settings ***
Documentation    Workbook 8.4 (part 2) — solution. Needs the ordering file (order.txt) so the writer finishes
...    first. An empty value means the writer has not run yet — fail with that cause, not with "'' != ORD-0001".
Library    pabot.PabotLib


*** Test Cases ***
Reader Finds The Order
    ${order_id}=    Get Parallel Value For Key    order_id
    Should Not Be Empty    ${order_id}
    ...    No order_id from the writer suite — run pabot with --ordering solutions/workbook/L8_parallel/order.txt
    Should Be Equal    ${order_id}    ORD-0001
