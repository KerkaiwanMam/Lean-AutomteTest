*** Settings ***
Documentation       Workbook 5.3 — failure messages and evidence (handbook chapter 13), SeleniumLibrary.
...                 Evidence for each case goes to results/<run>/evidence/<test name>/, separate from the
...                 debug screenshots that run_on_failure writes to the output folder itself.
...                 The "no result" case is captured too: an empty page proves the system answered "nothing",
...                 a missing screenshot would only prove the case did not run.
Resource            L3_layers/pages/catalog_keywords.resource
Suite Setup         Open App Browser    /
Suite Teardown      Close All Browsers
Test Template       Search Result Evidence
Test Tags           workbook    level5    ui    selenium    evidence


*** Test Cases ***    TERM          EXPECTED
Search Many Books     Testing       3
Search One Product    Coffee        1
Search No Product     zzz-none      0


*** Keywords ***
Search Result Evidence
    [Arguments]    ${term}    ${expected}
    Set Screenshot Directory    ${OUTPUT DIR}${/}evidence${/}${TEST NAME}
    Go To Page    /
    ${count}=    Search Catalogue For    ${term}
    Capture Page Screenshot    search-${term}.png
    Should Be Equal As Integers    ${count}    ${expected}
    ...    msg=Search "${term}" shows ${count} card(s), expected ${expected}. Evidence: evidence/${TEST NAME}/search-${term}.png. If the count is 0 for a term that should match, check the search API (GET /api/products?search=${term}) before the UI.
    IF    ${expected} == 0
        Element Should Be Visible    css:[data-testid="empty-state"]
        Log    No-result case captured on purpose (search-${term}.png)    level=INFO
    END
