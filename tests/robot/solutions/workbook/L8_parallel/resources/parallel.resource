*** Settings ***
Documentation    Workbook level 8 — keywords that make shared resources safe under pabot.
...    Every Acquire has its Release in FINALLY: a test that fails while holding a lock or a value set
...    must not leave other processes waiting for it.
Library    pabot.PabotLib
Library    ../libs/counter.py


*** Keywords ***
Bump Counter Safely
    [Documentation]    8.2 — one process at a time may read-modify-write the counter file.
    ...    The lock covers only the critical section, so the suites still run in parallel.
    [Arguments]    ${path}
    Acquire Lock    counter-file
    TRY
        Bump Counter    ${path}
    FINALLY
        Release Lock    counter-file
    END

Place Order With A Free Account
    [Documentation]    8.3 — borrow one account from the value set file, use it, give it back.
    ...    With fewer accounts than processes, the extra test waits instead of sharing an account.
    [Arguments]    ${usage_log}
    Acquire Value Set    practice-account
    TRY
        ${account}=    Get Value From Set    username
        Simulate Order With Account    ${usage_log}    ${account}
    FINALLY
        Release Value Set
    END
