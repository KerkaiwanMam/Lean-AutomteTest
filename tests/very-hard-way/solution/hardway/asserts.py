"""Lesson 02 — assertions that explain themselves."""


def expect_equal(actual, expected, what="value"):
    """Fail with a message that shows both sides, so the report alone explains the failure."""
    if actual != expected:
        raise AssertionError(f"{what}: expected {expected!r} but got {actual!r}")


def expect_true(condition, message="expected a true condition"):
    if not condition:
        raise AssertionError(message)


def expect_in(member, container, what="value"):
    if member not in container:
        raise AssertionError(f"{what}: expected {member!r} to be in {container!r}")
