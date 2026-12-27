"""Lesson 09 — every selector of the login page lives here, nowhere else."""


class LoginPage:
    USERNAME = '[data-testid="username"]'
    PASSWORD = '[data-testid="password"]'
    SUBMIT = '[data-testid="login-button"]'
    ERROR = '[data-testid="login-error"]'

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/login")
        return self

    def login(self, username, password):
        self.driver.type(self.USERNAME, username)
        self.driver.type(self.PASSWORD, password)
        self.driver.click(self.SUBMIT)
        return self

    def error_text(self):
        self.driver.wait_until_text(self.ERROR)
        return self.driver.text(self.ERROR)
