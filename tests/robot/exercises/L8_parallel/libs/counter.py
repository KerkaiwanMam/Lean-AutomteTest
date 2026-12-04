"""Helpers for Workbook level 8 (pabot). Each function is one Robot keyword.

They stand in for real shared resources: a file every process writes to, a test account that only one
test may use at a time. State files go under results/l8-state/ (git-ignored), never next to the tests.
"""
import os
import time
from pathlib import Path


def bump_counter(path, pause=0.05):
    """Read the number in ``path``, wait ``pause`` seconds (the "work"), then write number + 1.

    Read-modify-write with a gap in the middle: correct when one process runs it, wrong when several do.
    Deliberately unprotected — protecting it is exercise 8.2.
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    n = int(p.read_text() or 0) if p.exists() else 0
    time.sleep(float(pause))
    p.write_text(str(n + 1))


def read_counter(path):
    p = Path(path)
    return int(p.read_text() or 0) if p.exists() else 0


def append_line(path, text, wait_seconds=10.0):
    """Append one line, safe when several pabot processes append to the same file at the same moment.

    Plain open("a") is not enough: on Windows, Python appends by seeking to the end and then writing,
    so two processes writing in the same millisecond can overwrite each other's line (seen while building
    this exercise: 6 tests, 3 lines). A lock file created with O_EXCL acts as a cross-process mutex.
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    lock = p.with_name(p.name + ".lock")
    deadline = time.monotonic() + float(wait_seconds)
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except (FileExistsError, PermissionError):  # Windows raises PermissionError while the old lock is being deleted
            if time.monotonic() > deadline:
                raise AssertionError(f"Could not lock {p} within {wait_seconds} s — delete {lock} if no run is active")
            time.sleep(0.01)
    try:
        with p.open("a", encoding="utf-8") as f:
            f.write(f"{text}\n")
    finally:
        os.close(fd)
        os.remove(lock)


def simulate_order_with_account(log_path, account, seconds=1.0):
    """Pretend to place an order while logged in as ``account``; log "account,start,end" (epoch seconds).

    Two lines for the same account whose time ranges overlap = two tests used one account at once.
    """
    start = time.time()
    time.sleep(float(seconds))
    append_line(log_path, f"{account},{start:.3f},{time.time():.3f}")
