"""Lesson 05 — API tests with our own HTTP client."""
from hardway.asserts import expect_equal

KEYBOARD_ID = 2  # ELEC-002 Mechanical Keyboard, stock 20 in the seed data


def test_unknown_product_is_404(api):
    resp = api.get("/api/products/999999")
    expect_equal(resp.status, 404, "status code")


def test_add_to_cart(customer):
    resp = customer.post("/api/cart/items", json={"productId": KEYBOARD_ID, "qty": 2})
    expect_equal(resp.status, 201, "status code")
    expect_equal(resp.json()["items"][0]["qty"], 2, "qty in cart")


def test_cart_rejects_quantity_above_10(customer):
    resp = customer.post("/api/cart/items", json={"productId": KEYBOARD_ID, "qty": 11})
    expect_equal(resp.status, 400, "status code for qty 11")


def test_login_error_does_not_reveal_username(api, customer):
    # a fresh user, not the shared seed user "jane": 5 wrong passwords lock an account,
    # so after a few runs every test that logs in as jane would fail
    unknown = api.post("/api/auth/login", json={"username": "nobody-here", "password": "x"})
    wrong = api.post("/api/auth/login", json={"username": customer.username, "password": "wrong-password"})
    expect_equal(unknown.json()["error"]["message"], wrong.json()["error"]["message"],
                 "message for unknown user vs wrong password")
