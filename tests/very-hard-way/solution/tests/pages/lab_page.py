"""Lesson 09 — the /lab page (card 2: dynamic loading)."""


class LabPage:
    DELAYED_BUTTON = "#delayed-enable"
    LATE_ELEMENT = "#appeared"
    START_LOADING = "#start-loading"
    LOADED_TEXT = "#loaded-text"

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/lab")
        return self

    def click_delayed_button(self):
        self.driver.click(self.DELAYED_BUTTON)  # disabled for 3 s; click() waits until it is enabled
        return self.driver.text(self.DELAYED_BUTTON)

    def late_element_text(self):
        return self.driver.text(self.LATE_ELEMENT)

    def load_content(self):
        self.driver.click(self.START_LOADING)
        self.driver.wait_for_text(self.LOADED_TEXT, "Hello World!")
        return self.driver.text(self.LOADED_TEXT)
