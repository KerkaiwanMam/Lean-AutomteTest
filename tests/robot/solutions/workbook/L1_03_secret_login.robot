*** Settings ***
Documentation       Workbook 1.3 — keep a password out of log.html and output.xml (handbook chapter 4, "Secret").
...                 Run with the password in an environment variable, never in the file:
...                 PowerShell:  $env:SHOPLAB_PASS="<practice password>"; robot --outputdir results/wb solutions/workbook/L1_03_secret_login.robot
...                 (the seeded practice password is in practice-app/src/seed-data.js — never write it in a .robot file)
...                 Then search the output for the password: it must not appear anywhere.
...                 Lesson: the Secret type hides the value while it moves between keywords, but the moment
...                 you unwrap it (${pw.value}) and hand it to a library that logs its arguments or the request
...                 body, it leaks. Unwrap it only inside a call whose log level you have switched off.
Resource            ../../resources/api/shoplab_api.resource
Suite Setup         Secret Must Come From The Environment
Test Tags           workbook    level1    api    security


*** Variables ***
${USERNAME}         customer


*** Test Cases ***
Customer Logs In Without Leaking The Password
    VAR    ${password: Secret}    %{SHOPLAB_PASS}
    ${token}=    Login With Secret    ${USERNAME}    ${password}
    Should Not Be Empty    ${token}

Wrong Password Is Rejected Without Leaking It
    # Uses a throwaway user: 5 wrong passwords in a row lock a customer (REQ-AUTH-05), and a locked
    # seeded "customer" would break every other suite that logs in with it.
    ${user}=    Create Test User
    VAR    ${password: Secret}    %{SHOPLAB_PASS}
    ${status}=    Login Status    ${user}[username]    ${password}    suffix=-wrong
    Should Be Equal As Integers    ${status}    401


*** Keywords ***
Secret Must Come From The Environment
    [Documentation]    A missing secret must FAIL the run with instructions — never skip, never fall back
    ...    to a default password written in the file.
    Should Not Be Empty    %{SHOPLAB_PASS=}
    ...    msg=Set the environment variable SHOPLAB_PASS to the practice customer's password (practice-app/src/seed-data.js) before running this suite.

Login With Secret
    [Documentation]    Why this exists: RequestsLibrary logs the JSON body of every request, so the password
    ...    would land in log.html. The log level is switched off only around the one call that needs
    ...    the real value, then restored — the rest of the test still logs normally.
    [Arguments]    ${username}    ${password: Secret}
    Create ShopLab Session    secret_login
    ${previous}=    Set Log Level    NONE
    TRY
        ${resp}=    POST On Session    secret_login    /api/auth/login
        ...    json=${{ {"username": $username, "password": $password.value} }}    expected_status=200
    FINALLY
        Set Log Level    ${previous}
    END
    RETURN    ${resp.json()}[token]

Login Status
    [Documentation]    Same idea for a negative test: returns only the HTTP status, never the body.
    [Arguments]    ${username}    ${password: Secret}    ${suffix}=${EMPTY}
    Create ShopLab Session    secret_login
    ${previous}=    Set Log Level    NONE
    TRY
        ${resp}=    POST On Session    secret_login    /api/auth/login
        ...    json=${{ {"username": $username, "password": $password.value + $suffix} }}    expected_status=anything
    FINALLY
        Set Log Level    ${previous}
    END
    RETURN    ${resp.status_code}
