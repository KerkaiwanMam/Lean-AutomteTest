"""Lesson 09 — the test reads like the user story; selectors live in pages/."""
from hardway.asserts import expect_equal
from pages.catalog_page import CatalogPage


def test_search_ignores_case(driver, base_url):
    lower = CatalogPage(driver, base_url).open().search("keyboard").product_names()
    upper = CatalogPage(driver, base_url).open().search("KEYBOARD").product_names()
    expect_equal(upper, lower, "results for KEYBOARD vs keyboard")
    expect_equal(lower, ["Mechanical Keyboard"], "results for keyboard")
