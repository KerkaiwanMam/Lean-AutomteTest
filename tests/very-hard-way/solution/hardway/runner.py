"""Lessons 03, 04, 10 — the test runner.

    python -m hardway.runner tests                 # every tests/test_*.py
    python -m hardway.runner tests/test_api_cart.py
    python -m hardway.runner tests -k login        # only tests whose id contains "login"
    python -m hardway.runner tests --junit report.xml

Exit codes: 0 all passed · 1 at least one failure or error · 5 no tests collected.
"""
import argparse
import importlib.util
import pathlib
import sys
import time
import traceback

from hardway.fixtures import REGISTRY, FixtureManager

# The test that is running now. Fixture teardowns read CURRENT["failed"] (lesson 10: screenshot on failure).
CURRENT = {"id": None, "failed": False}


def load_module(path):
    """Import a .py file by path; its folder goes on sys.path so `from pages.x import Y` works."""
    folder = str(path.parent.resolve())
    if folder not in sys.path:
        sys.path.insert(0, folder)
    spec = importlib.util.spec_from_file_location(f"hardway_tests.{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def collect(target):
    target = pathlib.Path(target)
    folder = target if target.is_dir() else target.parent
    files = sorted(folder.glob("test_*.py")) if target.is_dir() else [target]
    return folder, files


def run_one(test_id, func, manager):
    CURRENT.update(id=test_id, failed=False)
    started = time.perf_counter()
    outcome, message = "passed", ""
    teardowns = []
    try:
        kwargs, teardowns = manager.args_for(func)
        func(**kwargs)
    except AssertionError as exc:
        outcome, message = "failed", str(exc) or "assertion failed"
    except Exception as exc:  # noqa: BLE001 — any other exception is an error, not a failure
        outcome, message = "error", f"{type(exc).__name__}: {exc}"
    CURRENT["failed"] = outcome != "passed"
    try:
        manager.finish(teardowns)
    except Exception as exc:  # noqa: BLE001
        if outcome == "passed":
            outcome, message = "error", f"teardown: {type(exc).__name__}: {exc}"
    return {"id": test_id, "outcome": outcome, "message": message,
            "time": time.perf_counter() - started}


def run(target, keyword=None, junit=None, out=sys.stdout):
    started = time.perf_counter()
    folder, files = collect(target)
    REGISTRY.clear()
    results = []
    fixtures_file = folder / "fixtures.py"
    if fixtures_file.exists():
        try:
            load_module(fixtures_file)
        except Exception:  # noqa: BLE001
            results.append({"id": "fixtures.py", "outcome": "error",
                            "message": traceback.format_exc(limit=1).strip().splitlines()[-1], "time": 0.0})
    manager = FixtureManager()
    for path in files:
        try:
            module = load_module(path)
        except Exception:  # noqa: BLE001 — a broken file is one error, the run goes on
            results.append({"id": f"{path.name}::<import>", "outcome": "error",
                            "message": traceback.format_exc().strip().splitlines()[-1], "time": 0.0})
            continue
        for name, func in vars(module).items():
            if not (name.startswith("test_") and callable(func)):
                continue
            test_id = f"{path.name}::{name}"
            if keyword and keyword not in test_id:
                continue
            results.append(run_one(test_id, func, manager))
    try:
        manager.close_session()
    except Exception as exc:  # noqa: BLE001
        results.append({"id": "<session teardown>", "outcome": "error", "message": str(exc), "time": 0.0})

    for r in results:
        print(f"{r['outcome'].upper():6} {r['id']}", file=out)
        if r["message"]:
            print(f"       {r['message']}", file=out)
    counts = {k: sum(r["outcome"] == k for r in results) for k in ("passed", "failed", "error")}
    elapsed = time.perf_counter() - started
    print(f"== {counts['passed']} passed, {counts['failed']} failed, {counts['error']} errors "
          f"in {elapsed:.2f}s ==", file=out)
    if junit:
        from hardway.report import write_junit
        write_junit(results, junit, suite_name=pathlib.Path(target).name, elapsed=elapsed)
    if not results:
        return 5
    return 0 if counts["failed"] == counts["error"] == 0 else 1


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m hardway.runner")
    parser.add_argument("target", help="a folder of test_*.py files, or one file")
    parser.add_argument("-k", dest="keyword", help="run only tests whose id contains this text")
    parser.add_argument("--junit", help="write a JUnit XML report to this path")
    args = parser.parse_args(argv)
    return run(args.target, args.keyword, args.junit)


if __name__ == "__main__":
    # `python -m hardway.runner` runs this file as the module "__main__". A fixture that does
    # `from hardway.runner import CURRENT` imports it AGAIN as "hardway.runner": two modules, two
    # CURRENT dicts. Run main() from the imported module so everyone shares the same CURRENT.
    from hardway.runner import main as shared_main
    sys.exit(shared_main())
