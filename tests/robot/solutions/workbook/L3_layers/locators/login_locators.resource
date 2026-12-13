*** Settings ***
Documentation       Layer: locators — data only, no keywords. One file per screen, paired with pages/login_keywords.resource.


*** Variables ***
# Login form fields have stable ids AND data-testid. data-testid is kept for tests on purpose, so it wins.
${LOGIN_USERNAME}           css:[data-testid="username"]
${LOGIN_PASSWORD}           css:[data-testid="password"]
${LOGIN_BUTTON}             css:[data-testid="login-button"]
${LOGIN_ERROR}              css:[data-testid="login-error"]
# Header after login shows "👤 <username>" — read with Element Should Contain, never compare the emoji
${NAV_USERNAME}             css:[data-testid="nav-username"]
# Message under one field; {field} = username | password (added for Exercise 3.6)
${LOGIN_FIELD_ERROR}        css:[data-testid="error-{field}"]
