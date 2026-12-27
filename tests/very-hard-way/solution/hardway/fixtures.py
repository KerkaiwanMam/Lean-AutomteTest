"""Lesson 04 — fixtures: setup/teardown that tests ask for by parameter name."""
import inspect

REGISTRY = {}


def fixture(func=None, *, scope="test"):
    """Register a fixture. Use `yield` to split setup (before) from teardown (after)."""
    if scope not in ("test", "session"):
        raise ValueError("scope must be 'test' or 'session'")

    def register(f):
        REGISTRY[f.__name__] = (f, scope)
        return f

    return register(func) if func else register


class FixtureManager:
    """Builds the values a test asks for and tears them down in reverse order."""

    def __init__(self):
        self.session_values = {}
        self.session_teardowns = []

    def _create(self, name, test_values, test_teardowns, chain=()):
        if name in chain:
            raise RuntimeError(f"fixture cycle: {' -> '.join(chain + (name,))}")
        if name not in REGISTRY:
            raise LookupError(f"fixture {name!r} not found")
        func, scope = REGISTRY[name]
        cache = self.session_values if scope == "session" else test_values
        if name in cache:
            return cache[name]
        deps = {p: self._create(p, test_values, test_teardowns, chain + (name,))
                for p in inspect.signature(func).parameters}
        result = func(**deps)
        if inspect.isgenerator(result):
            gen, result = result, next(result)
            (self.session_teardowns if scope == "session" else test_teardowns).append(gen)
        cache[name] = result
        return result

    def args_for(self, test_func):
        """Return (kwargs, teardowns) for one test."""
        values, teardowns = {}, []
        kwargs = {}
        try:
            for p in inspect.signature(test_func).parameters:
                kwargs[p] = self._create(p, values, teardowns)
        except BaseException:
            self.finish(teardowns)
            raise
        return kwargs, teardowns

    @staticmethod
    def finish(teardowns):
        """Run teardowns newest-first; every one runs even if an earlier one fails."""
        errors = []
        for gen in reversed(teardowns):
            try:
                next(gen)
            except StopIteration:
                pass
            except Exception as exc:  # noqa: BLE001 — report, keep tearing down
                errors.append(exc)
        teardowns.clear()
        if errors:
            raise errors[0]

    def close_session(self):
        self.finish(self.session_teardowns)
