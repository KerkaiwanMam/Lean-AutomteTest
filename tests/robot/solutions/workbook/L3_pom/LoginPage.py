"""Workbook 3.6 — style 2 of 3: the login page as a Python class (Page Object).

Locators and actions of ONE page live in one class. The class does not open the browser and does
not import SeleniumLibrary itself: it borrows the instance the suite already imported, so there is
still exactly one SeleniumLibrary with one set of settings.

scope="GLOBAL" is safe here because the class keeps no state between keywords (only constants).
A page object that remembers something (the last search term, a row count) needs scope="TEST",
or one test leaks into the next.
"""
from robot.api.deco import keyword, library
from robot.libraries.BuiltIn import BuiltIn


@library(scope="GLOBAL", auto_keywords=False)
class LoginPage:
    """Keywords for /login. Locators prefer data-testid: it exists for tests and does not change with styling."""

    PATH = "/login"
    USERNAME = 'css:[data-testid="username"]'
    PASSWORD = 'css:[data-testid="password"]'
    SUBMIT = 'css:[data-testid="login-button"]'
    ERROR_BOX = 'css:[data-testid="login-error"]'
    NAV_USERNAME = 'css:[data-testid="nav-username"]'
    FIELD_ERROR = 'css:[data-testid="error-{field}"]'

    @property
    def _sl(self):
        # Looked up on every call: the library instance exists only after the suite imported it
        return BuiltIn().get_library_instance("SeleniumLibrary")

    @keyword
    def open_login_page(self):
        base_url = BuiltIn().get_variable_value("${BASE_URL}")
        self._sl.go_to(f"{base_url}{self.PATH}")
        self._sl.wait_until_element_is_visible(self.USERNAME)

    @keyword
    def log_in_as(self, username: str, password: str):
        """Fills and submits the form. input_password keeps the password out of the log."""
        self.open_login_page()
        self._sl.input_text(self.USERNAME, username)
        self._sl.input_password(self.PASSWORD, password)
        self._sl.click_button(self.SUBMIT)

    @keyword
    def submit_empty_form(self):
        self.open_login_page()
        self._sl.click_button(self.SUBMIT)

    @keyword
    def logged_in_user_should_be(self, username: str):
        self._sl.wait_until_element_is_visible(self.NAV_USERNAME)
        self._sl.element_should_contain(self.NAV_USERNAME, username)

    @keyword
    def login_error_should_be(self, message: str):
        self._sl.wait_until_element_is_visible(self.ERROR_BOX)
        self._sl.element_text_should_be(self.ERROR_BOX, message)

    @keyword
    def field_error_should_be(self, field: str, message: str):
        """field = username | password (the part after "error-" in data-testid)."""
        locator = self.FIELD_ERROR.format(field=field)
        self._sl.wait_until_element_contains(locator, message)
        self._sl.element_text_should_be(locator, message)
