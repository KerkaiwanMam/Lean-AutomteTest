"""Lesson 02 — the smallest automated test: a program whose exit code says pass (0) or fail (not 0)."""
import json
import os
import sys
import urllib.request

BASE_URL = os.environ.get("BASE_URL", "http://localhost:3000")

with urllib.request.urlopen(BASE_URL + "/api/health", timeout=5) as resp:
    body = json.loads(resp.read())

if resp.status != 200 or body.get("status") != "ok":
    print(f"FAIL: expected 200 and status 'ok', got {resp.status} and {body!r}")
    sys.exit(1)
print("PASS: ShopLab is healthy")
