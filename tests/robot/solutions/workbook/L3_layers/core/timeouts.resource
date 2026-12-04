*** Settings ***
Documentation       Layer: core — every timeout of the project, each one named and explained. Variables only.


*** Variables ***
# Ceiling for a result we must be sure about (a check). Normally passes as soon as the page is ready;
# if runs are often close to this value, the system got slower — investigate, do not raise the number.
${DEFAULT_TIMEOUT}          10s
# The lab's dynamic-loading call takes 2.5 s and the delayed button enables after 3 s: 8 s is the
# worst case plus margin, not the time every test waits.
${LAB_LOADING_TIMEOUT}      8s
# "Stable" = the count did not change for this long. Longer than one render cycle of the grid.
${STABLE_FOR}               0.5s
${STABLE_MAX_ROUNDS}        20
