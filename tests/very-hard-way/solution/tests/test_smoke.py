"""Lesson 03 — the first test file the runner discovers."""
import json
import os
import urllib.request

from hardway.asserts import expect_equal, expect_true

BASE = os.environ.get("BASE_URL", "http://localhost:3000")


def get_json(path):
    with urllib.request.urlopen(BASE + path, timeout=5) as resp:
        return resp.status, json.loads(resp.read())


def test_health_is_ok():
    status, body = get_json("/api/health")
    expect_equal(status, 200, "status code")
    expect_equal(body["status"], "ok", "health status")


def test_catalog_has_products():
    _, body = get_json("/api/products")
    expect_true(body["total"] > 0, f"expected products in the catalog, got total={body['total']}")
