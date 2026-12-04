*** Settings ***
Documentation       Aggregator of the core layer. Screen keyword files import this ONE line.
...                 Rule: this file holds Resource lines only — never a keyword of its own, or it turns
...                 into the common_keywords.resource that nobody dares to edit.
Resource            timeouts.resource
Resource            selenium.resource
Resource            browser.resource
Resource            waits.resource
Resource            elements.resource
