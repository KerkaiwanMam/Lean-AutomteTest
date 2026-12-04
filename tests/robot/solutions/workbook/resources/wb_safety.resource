*** Settings ***
Documentation       Workbook 8.6 — a guard that stops a suite before it sends anything to a host that is not
...                 a practice system. Call Assert Safe Target before Create Session / New Page, never after.
...                 The list is short on purpose: adding a host (even staging) is a decision someone makes
...                 knowingly, with the system owner's permission, on the command line:
...                 robot --variable "ALLOWED_HOSTS:localhost,127.0.0.1,staging.shoplab.test" ...
Resource            ../../../resources/api/shoplab_api.resource


*** Variables ***
${ALLOWED_HOSTS}    localhost,127.0.0.1


*** Keywords ***
Assert Safe Target
    [Documentation]    Fails at once if ${url} does not point at an allowed host. Compares the parsed host
    ...    name, not the text of the URL: "127.0.0.1.example.net" and "http://127.0.0.1@example.net/" both
    ...    contain "127.0.0.1" but go to example.net.
    [Arguments]    ${url}
    ${host}=    Evaluate    urllib.parse.urlsplit($url).hostname    modules=urllib.parse
    IF    $host is None
        Fail    Refused: "${url}" has no host name (it must start with http:// or https://)
    END
    @{allowed}=    Evaluate    [h.strip().lower() for h in $ALLOWED_HOSTS.split(',') if h.strip()]
    IF    $host not in $allowed
        # Build the long message first: a second argument to Fail is read as tags, not as more message.
        VAR    ${msg}    Refused: host "${host}" is not on the practice list ${allowed}
        ...    if this is a real system, stop and ask its owner before adding it    separator=${SPACE}—${SPACE}
        Fail    ${msg}
    END

Open Guarded ShopLab Session
    [Documentation]    Create ShopLab Session, but only after the guard has passed.
    [Arguments]    ${alias}=shoplab    ${base_url}=${BASE_URL}
    Assert Safe Target    ${base_url}
    Create Session    ${alias}    ${base_url}    verify=${True}    disable_warnings=1
