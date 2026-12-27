*** Settings ***
Documentation       ตั้งค่าของทั้งโฟลเดอร์ tests
Resource            ../resources/common.resource
Suite Setup         Open Test Browser
Suite Teardown      Close Browser
Test Teardown       Close Context
