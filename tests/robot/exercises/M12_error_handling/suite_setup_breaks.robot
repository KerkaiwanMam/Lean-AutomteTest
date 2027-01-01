*** Settings ***
Documentation       Lab 12.5 — FAILS ON PURPOSE: what happens to the tests when the suite setup fails?
Suite Setup         Fail    test environment is not ready
Suite Teardown      Log To Console    ran: suite teardown
Test Tags           exercise


*** Test Cases ***
S1 First Test
    Log To Console    ran: S1

S2 Second Test
    Log To Console    ran: S2
