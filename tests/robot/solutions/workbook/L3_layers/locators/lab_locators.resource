*** Settings ***
Documentation       Layer: locators for the Elements Lab page (/lab) — sections 2 (dynamic loading),
...                 3 (dynamic ids) and 14 (transient toast).


*** Variables ***
# Section 2 — dynamic loading. These ids are stable, so ids are fine here.
${START_LOADING}            id:start-loading
${LOADING_SPINNER}          id:loading-indicator
${LOADED_TEXT}              id:loaded-text
${DELAYED_ENABLE}           id:delayed-enable
${APPEARED_TEXT}            id:appeared
${START_PROGRESS}           id:start-progress
${PROGRESS_TEXT}            id:progress-text

# Section 3 — id and class change on every page load (btn-x7k2q9). Use what the user sees instead:
# the button text and the input's aria-label, scoped to the section so another "Save changes" elsewhere
# on the page can never match.
${SAVE_CHANGES_BUTTON}      xpath://section[@id="dynamic-ids"]//button[normalize-space()="Save changes"]
${NICKNAME_INPUT}           xpath://section[@id="dynamic-ids"]//input[@aria-label="Nickname"]
${SAVE_CLICKS}              id:dynamic-clicks

# Section 14 — toast that disappears after 2 s
${SHOW_TOAST}               id:show-toast
