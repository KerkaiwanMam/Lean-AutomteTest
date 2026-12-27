*** Settings ***
Documentation       สิ่งที่ทุก suite ใช้ร่วมกัน: import Browser ที่เดียว, URL, เปิด/ปิด browser
Library             Browser


*** Variables ***
${BASE_URL}         http://localhost:3000


*** Keywords ***
Open Test Browser
    New Browser    chromium    headless=True    channel=chrome

Open Page
    [Arguments]    ${path}=/
    New Page    ${BASE_URL}${path}
