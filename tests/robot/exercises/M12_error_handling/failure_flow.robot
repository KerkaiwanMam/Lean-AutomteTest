*** Settings ***
Documentation       Lab 12.5 — FAILS ON PURPOSE. Write down your prediction for every test first (PASS or FAIL, and
...                 which "ran:" lines appear on the console), then run:
...                     robot --outputdir results/lab12-5 exercises/M12_error_handling
...                 No ShopLab server is needed.
Test Tags           exercise


*** Variables ***
@{PRICES}           100    200


*** Test Cases ***
F1 Teardown After A Failure
    Fail    step 1 broke
    Log To Console    ran: F1 step 2
    [Teardown]    Log To Console    ran: F1 teardown

F2 Teardown With A Broken First Step
    No Operation
    [Teardown]    Run Keywords    Fail    cleanup A broke    AND    Log To Console    ran: F2 cleanup B

F3 Teardown Needs A Variable That Was Never Set
    Fail    the order could not be created
    VAR    ${order_id}    42
    [Teardown]    Log To Console    ran: F3 cancel order ${order_id}

F4 Two Checks With Continue On Failure
    [Tags]    robot:continue-on-failure
    Should Be Equal    1016.50    1016.00    Total is wrong
    Should Be Equal    PAID    PENDING    Status is wrong
    Log To Console    ran: F4 after both checks

F5 Error Ignored
    Run Keyword And Ignore Error    Should Be Equal    1016.50    1016.00    Total is wrong
    Log To Console    ran: F5 after the check

F6 Expect Error With A Star
    [Documentation]    The author wanted to prove that a discount above 100% is refused.
    Run Keyword And Expect Error    *    Price After Discount    ${PRICES}[5]    150

F7 Expect The Exact Error
    Run Keyword And Expect Error    Discount must be 0-100, got 150    Price After Discount    ${PRICES}[0]    150

F8 Try With The Wrong Message
    TRY
        Price After Discount    100    150
    EXCEPT    Discount is invalid
        Log To Console    ran: F8 except branch
    FINALLY
        Log To Console    ran: F8 finally branch
    END


*** Keywords ***
Price After Discount
    [Arguments]    ${price}    ${percent}
    IF    not 0 <= ${percent} <= 100    Fail    Discount must be 0-100, got ${percent}
    RETURN    ${{ ${price} * (100 - ${percent}) / 100 }}
