"""Lesson 06 — read-only database checks with sqlite3."""
import os
import pathlib
import sqlite3

DB_PATH = os.environ.get("SHOPLAB_DB", "../practice-app/data/shoplab.db")


def query(sql, params=()):
    """Run one SELECT on a read-only connection and return rows as dicts."""
    uri = pathlib.Path(DB_PATH).resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True, timeout=5)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(row) for row in conn.execute(sql, params)]
    finally:
        conn.close()
