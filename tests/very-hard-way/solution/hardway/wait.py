"""Lesson 08 — waiting for a condition instead of sleeping for a guess."""
import time


def wait_until(condition, timeout=5.0, interval=0.1, message="condition", ignore=(Exception,)):
    """Call condition() until it returns something truthy; return that value.

    Exceptions listed in `ignore` count as "not yet" (e.g. the element is not in the DOM yet).
    After `timeout` seconds raise TimeoutError that says what we waited for and the last error seen.
    """
    deadline = time.monotonic() + timeout
    last_error = None
    while True:
        try:
            value = condition()
            if value:
                return value
        except ignore as exc:
            last_error = exc
        if time.monotonic() >= deadline:
            detail = f"; last error: {type(last_error).__name__}: {last_error}" if last_error else ""
            raise TimeoutError(f"timed out after {timeout}s waiting for {message}{detail}")
        time.sleep(interval)
