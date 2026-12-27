"""Lessons 07 and 09 — UI tests through our own WebDriver client and page objects."""
from hardway.asserts import expect_equal
from hardway.wait import wait_until
from pages.login_page import LoginPage


def test_customer_lands_on_catalog_after_login(driver, base_url, customer):
    LoginPage(driver, base_url).open().login(customer.username, customer.password)
    # not wait_for_url(base_url + "/"): ".../login" contains that too, so it would pass at once
    wait_until(lambda: "/login" not in driver.url, driver.timeout, message="to leave the login page")
    expect_equal(driver.url, base_url + "/", "page after login")


def test_wrong_password_shows_generic_error(driver, base_url, customer):
    page = LoginPage(driver, base_url).open().login(customer.username, "wrong-password")
    expect_equal(page.error_text(), "Invalid username or password", "login error text")
