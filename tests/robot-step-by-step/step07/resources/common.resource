*** Settings ***
Documentation       สิ่งที่ทุก suite ใช้ร่วมกัน: import Browser ที่เดียว, ค่าตั้งจาก variables.py, เปิด browser
Library             Browser
Variables           variables.py


*** Keywords ***
Open Test Browser
    New Browser    chromium    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}

Open Page
    [Arguments]    ${path}=/
    New Page    ${BASE_URL}${path}
