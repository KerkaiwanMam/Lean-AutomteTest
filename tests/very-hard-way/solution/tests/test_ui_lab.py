"""Lesson 08 (rewritten in lesson 09) — dynamic pages: no time.sleep, only waiting for conditions."""
from hardway.asserts import expect_equal
from pages.lab_page import LabPage


def test_delayed_button_can_be_clicked(driver, base_url):
    expect_equal(LabPage(driver, base_url).open().click_delayed_button(), "Clicked!", "button text after click")


def test_element_that_appears_later(driver, base_url):
    expect_equal(LabPage(driver, base_url).open().late_element_text(), "I have appeared!", "text of the late element")


def test_dynamic_loading(driver, base_url):
    expect_equal(LabPage(driver, base_url).open().load_content(), "Hello World! Content loaded.", "loaded text")
