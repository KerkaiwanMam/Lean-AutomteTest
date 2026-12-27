"""Shared fixtures, loaded by hardway.runner before any test file (lessons 04, 05, 07, 10)."""
import os
import pathlib
import re

from hardway import BASE_URL
from hardway.api import HttpClient
from hardway.fixtures import fixture
from hardway.runner import CURRENT
from hardway.webdriver import Browser


@fixture(scope="session")
def base_url():
    return BASE_URL


@fixture
def api(base_url):
    """A fresh client (no cookies) for every test."""
    return HttpClient(base_url)


@fixture
def customer(base_url):
    """A brand-new customer account per test, so tests never share a cart."""
    created = HttpClient(base_url).post("/api/test/users", json={}).json()
    client = HttpClient(base_url)
    resp = client.post("/api/auth/login", json={"username": created["username"], "password": created["password"]})
    assert resp.status == 200, f"login of fresh user failed: {resp}"
    client.username = created["username"]
    client.password = created["password"]
    return client


ADDRESS = {"fullName": "Test Buyer", "phone": "0812345678", "line1": "1 Test Road",
           "district": "Pathum Wan", "province": "Bangkok", "postcode": "10330"}


@fixture
def cod_order(customer):
    """A factory: cod_order(product_id, qty) places a cash-on-delivery order for `customer`.
    Every order it placed is cancelled after the test, so stock does not drain run after run."""
    placed = []

    def place(product_id, qty):
        assert customer.post("/api/cart/items", json={"productId": product_id, "qty": qty}).status == 201
        resp = customer.post("/api/orders", json={"address": ADDRESS, "shippingMethod": "standard",
                                                  "paymentMethod": "cod"})
        assert resp.status == 201, f"POST /api/orders: {resp}"
        placed.append(resp.json())
        return resp.json()

    yield place
    for order in placed:
        customer.post(f"/api/orders/{order['id']}/cancel")  # 409 if the test cancelled it already: fine


@fixture(scope="session")
def browser():
    b = Browser(headless=os.environ.get("HEADED") != "1")
    yield b
    b.quit()


@fixture
def driver(browser):
    """The session browser with no cookies left from the last test, plus a screenshot
    in artifacts/ when the test fails (lesson 10)."""
    browser.clear_cookies()
    yield browser
    if CURRENT["failed"]:
        pathlib.Path("artifacts").mkdir(exist_ok=True)
        name = re.sub(r"[^\w.-]", "_", CURRENT["id"].split("::")[-1])
        browser.screenshot(f"artifacts/{name}.png")
