*** Settings ***
Documentation       The ONE place that imports SeleniumLibrary. Every core file imports this resource,
...                 so the library is never imported twice with different arguments (Robot would warn and
...                 silently keep the first set).
Resource            timeouts.resource
Library             SeleniumLibrary    timeout=${DEFAULT_TIMEOUT}    implicit_wait=0s
...                 run_on_failure=Capture Failure Evidence
Variables           ../../../../resources/variables.py
