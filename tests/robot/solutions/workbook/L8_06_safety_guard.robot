*** Settings ***
Documentation       Workbook 8.6 — prove the guard lets practice hosts through and stops everything else
...                 before a request leaves the machine. Needs ShopLab for the first test only.
...                 Try it on a whole suite: robot --variable BASE_URL:https://shop.example.com ... → the suite
...                 setup fails and no test sends a request.
Resource            resources/wb_safety.resource
Suite Setup         Assert Safe Target    ${BASE_URL}
Test Tags           workbook    level8    safety


*** Test Cases ***
Practice Host Passes And The Suite Can Work
    Open Guarded ShopLab Session    guarded
    ${resp}=    GET On Session    guarded    /api/products    expected_status=200
    Should Not Be Empty    ${resp.json()}[items]

Local Spellings Of The Practice Host Pass
    Assert Safe Target    http://localhost:3000
    Assert Safe Target    http://127.0.0.1:3000/api/products
    Assert Safe Target    HTTP://LOCALHOST:3000    # urlsplit lower-cases the host name

Another Host Is Refused With A Message That Says What To Do
    Run Keyword And Expect Error    Refused: host "shop.example.com" is not on the practice list*ask its owner*
    ...    Assert Safe Target    https://shop.example.com/api

Staging Is Refused Until Someone Adds It On Purpose
    Run Keyword And Expect Error    Refused: host "staging.shoplab.test"*
    ...    Assert Safe Target    http://staging.shoplab.test

Look-Alike Hosts Are Refused
    Run Keyword And Expect Error    Refused: host "127.0.0.1.example.net"*
    ...    Assert Safe Target    http://127.0.0.1.example.net/
    Run Keyword And Expect Error    Refused: host "example.net"*
    ...    Assert Safe Target    http://127.0.0.1@example.net/

A URL Without A Scheme Is Refused With The Reason
    Run Keyword And Expect Error    *has no host name*    Assert Safe Target    localhost:3000

The Guard Runs Before Any Request Is Sent
    [Documentation]    The error is the guard's "Refused", not a connection error: nothing was sent.
    Run Keyword And Expect Error    Refused:*
    ...    Open Guarded ShopLab Session    nowhere    https://shop.example.com

Without The Guard The Request Really Goes Out
    [Documentation]    Contrast: no guard, so the request is sent at once. Port 9 on this machine has no
    ...    listener, so it fails with a connection error instead of reaching anything. Measured on Windows 11:
    ...    "ConnectTimeout" after 2 s (other systems may refuse at once with "ConnectionError"), hence *Connect*.
    Run Keyword And Expect Error    *Connect*    GET    http://127.0.0.1:9/    timeout=2

The Refusal Message Does Not Turn Into Tags
    Run Keyword And Expect Error    Refused:*    Assert Safe Target    https://shop.example.com
    Should Be Equal    ${{ sorted($TEST_TAGS) }}    ${{ ['level8', 'safety', 'workbook'] }}

A Host Added On Purpose Passes
    VAR    ${ALLOWED_HOSTS}    localhost,127.0.0.1,staging.shoplab.test    scope=TEST
    Assert Safe Target    http://staging.shoplab.test
