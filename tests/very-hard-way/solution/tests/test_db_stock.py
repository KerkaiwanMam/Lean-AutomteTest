"""Lesson 06 — act through the API, check the truth in the database."""
from hardway.asserts import expect_equal
from hardway.db import query

MOUSE_ID = 1  # ELEC-001 Wireless Mouse, stock 50 in the seed data


def stock_of(product_id):
    return query("SELECT stock FROM products WHERE id = ?", (product_id,))[0]["stock"]


def test_order_is_saved_with_its_items(cod_order):
    order = cod_order(MOUSE_ID, 2)
    rows = query("SELECT product_id, qty FROM order_items WHERE order_id = ?", (order["id"],))
    expect_equal(rows, [{"product_id": MOUSE_ID, "qty": 2}], "order_items rows")


def test_cancel_restores_stock(customer, cod_order):
    before = stock_of(MOUSE_ID)
    order = cod_order(MOUSE_ID, 3)
    expect_equal(stock_of(MOUSE_ID), before - 3, "stock after the order")
    expect_equal(customer.post(f"/api/orders/{order['id']}/cancel").status, 200, "cancel status code")
    expect_equal(stock_of(MOUSE_ID), before, "stock after cancelling")
