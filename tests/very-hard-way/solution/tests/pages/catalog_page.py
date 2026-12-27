"""Lesson 09 — the catalog (home) page."""


class CatalogPage:
    SEARCH = '[data-testid="search-input"]'
    SEARCH_BUTTON = '[data-testid="search-button"]'
    SUMMARY = '[data-testid="result-summary"]'
    PRODUCT_NAME = '[data-testid="product-name"]'

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/")
        self.driver.wait_until_text(self.SUMMARY)
        return self

    def search(self, term):
        self.driver.type(self.SEARCH, term)
        self.driver.click(self.SEARCH_BUTTON)
        self.driver.wait_for_url("search=")
        self.driver.wait_until_text(self.SUMMARY)
        return self

    def product_names(self):
        return self.driver.texts(self.PRODUCT_NAME)
