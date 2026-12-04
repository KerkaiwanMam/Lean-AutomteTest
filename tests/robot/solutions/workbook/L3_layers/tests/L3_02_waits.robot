*** Settings ***
Documentation       Workbook 3.2 — waiting for a signal, never a fixed Sleep (handbook chapter 11), SeleniumLibrary.
...                 Acceptance: no "Sleep" in this file or in pages/ (Sleep lives only in core/waits.resource,
...                 with a reason), and the suite passes 5 runs in a row.
Resource            ../pages/lab_keywords.resource
Suite Setup         Open App Browser    /lab
Suite Teardown      Close All Browsers
Test Setup          Open Elements Lab
Test Tags           workbook    level3    ui    selenium


*** Test Cases ***
Dynamic Content Is Waited For By Its Result
    Start Dynamic Loading
    Loaded Text Should Be    Hello World! Content loaded.

Disabled Button Is Clicked Only When Enabled
    Click Delayed Button

Element Added Later Is Waited For
    Late Element Should Appear

Progress Is Waited For Until It Says Complete
    Run Progress Until Complete

Transient Toast Is Read While It Is There
    Transient Toast Should Say    Saved successfully
