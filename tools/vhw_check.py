"""Automatic checks for the course "Test Automation the (Very) Hard Way" (docs/very-hard-way/).

Each lesson step ends with a check. Run the checks of one lesson after you finish its steps:

    python tools/vhw_check.py 05                  # checks of lesson 05, workspace vhw-workspace/
    python tools/vhw_check.py list                # lesson ids and their checks
    python tools/vhw_check.py all --workspace tests/very-hard-way/solution   # instructor: reference solution

Needs ShopLab running (npm --prefix practice-app start); lessons 07+ also need `chromedriver --port=9515`.
Python 3 standard library only. Exit code 0 = every check passed.

The checker runs YOUR code in a subprocess (cwd = workspace) the way the lesson tells you to run it.
It never changes your files. Lessons 05, 06, 09 and 11 switch ShopLab Bug Mode on for a moment, then
reset ShopLab (POST /api/test/reset: seed data + config) so the bugs leave no damage behind.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUMMARY = re.compile(r"(\d+) passed, (\d+) failed, (\d+) errors?")


class Waiting(Exception):
    """A check that has not passed yet. The message tells the learner what is missing."""


class Ctx:
    def __init__(self, workspace, base_url, driver_url, db):
        self.ws = workspace
        self.base_url = base_url
        self.driver_url = driver_url
        self.env = {**os.environ, "BASE_URL": base_url, "DRIVER_URL": driver_url, "SHOPLAB_DB": str(db),
                    "PYTHONPATH": str(workspace), "PYTHONIOENCODING": "utf-8"}

    # -- helpers -------------------------------------------------------------------------------
    def run(self, args, cwd=None, timeout=180, env=None):
        proc = subprocess.run([sys.executable, *args], cwd=cwd or self.ws, env={**self.env, **(env or {})},
                              capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return proc.returncode, proc.stdout + proc.stderr

    def py(self, code, timeout=120):
        """Run a snippet in the workspace; it must print OK. Anything else is shown to the learner."""
        code_, out = self.run(["-c", textwrap.dedent(code)], timeout=timeout)
        if code_ != 0 or "OK" not in out.split():
            raise Waiting(last_lines(out))
        return out

    def runner(self, target, *extra, cwd=None, env=None):
        code, out = self.run(["-m", "hardway.runner", str(target), *extra], cwd=cwd, env=env)
        m = None
        for m in SUMMARY.finditer(out):
            pass
        counts = tuple(int(x) for x in m.groups()) if m else None
        return code, counts, out

    def http(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base_url + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read() or b"null")
        except urllib.error.HTTPError as e:
            return e.code, None

    def bug_mode(self, on):
        """ON: switch the planted bugs on. OFF: reset ShopLab (data + config), because a run with bugs
        leaves damage behind (e.g. BUG-12 never restores stock) that would fail the next clean run."""
        status, _ = (self.http("POST", "/api/test/config", {"bugMode": True}) if on
                     else self.http("POST", "/api/test/reset"))
        if status != 200:
            raise Waiting("could not switch ShopLab Bug Mode (is ShopLab running without NODE_ENV=production?)")


def last_lines(text, n=6):
    lines = [ln for ln in text.strip().splitlines() if ln.strip()]
    return "\n".join(lines[-n:]) if lines else "(no output)"


def need_file(ctx, rel):
    if not (ctx.ws / rel).exists():
        raise Waiting(f"{rel} not found in {ctx.ws}")


def expect_summary(counts, want, out):
    if counts != want:
        got = "no summary line" if counts is None else f"{counts[0]} passed, {counts[1]} failed, {counts[2]} errors"
        raise Waiting(f"expected '{want[0]} passed, {want[1]} failed, {want[2]} errors' but got {got}\n"
                      + last_lines(out))


def suite(files):
    """Write a throw-away test suite into a temp folder and return its path."""
    folder = pathlib.Path(tempfile.mkdtemp(prefix="vhw-"))
    for name, body in files.items():
        (folder / name).write_text(textwrap.dedent(body), encoding="utf-8")
    return folder


def run_suite_target(ctx, keyword, at_least):
    need_file(ctx, "tests")
    code, counts, out = ctx.runner(ctx.ws / "tests", "-k", keyword)
    if counts is None or counts[0] < at_least or code != 0:
        raise Waiting(f"expected at least {at_least} passing tests matching '{keyword}' and exit code 0 "
                      f"(got exit {code})\n" + last_lines(out))


def catches_bugs(ctx, keyword):
    ctx.bug_mode(True)
    try:
        code, counts, out = ctx.runner(ctx.ws / "tests", "-k", keyword)
    finally:
        ctx.bug_mode(False)
    if code != 1 or not counts or counts[1] == 0:
        raise Waiting(f"with Bug Mode ON, tests matching '{keyword}' should FAIL (exit 1) but got exit {code}:\n"
                      + last_lines(out))


# ---- lesson 02 ------------------------------------------------------------------------------
def c02_shoplab(ctx):
    status, body = ctx.http("GET", "/api/health")
    if status != 200:
        raise Waiting(f"ShopLab is not answering at {ctx.base_url} — start it: npm --prefix practice-app start")


def c02_first_check_pass(ctx):
    need_file(ctx, "first_check.py")
    code, out = ctx.run(["first_check.py"])
    if code != 0:
        raise Waiting(f"python first_check.py exited {code}, expected 0\n" + last_lines(out))


def c02_first_check_fail(ctx):
    need_file(ctx, "first_check.py")
    code, out = ctx.run(["first_check.py"], env={"BASE_URL": "http://localhost:9"})
    if code == 0:
        raise Waiting("with BASE_URL=http://localhost:9 (nothing listens there) first_check.py still exited 0 — "
                      "does it read BASE_URL from the environment?")


def c02_expect_equal(ctx):
    need_file(ctx, "hardway/asserts.py")
    ctx.py("""
        from hardway.asserts import expect_equal
        expect_equal(1 + 1, 2)
        try:
            expect_equal("apple", "banana")
        except AssertionError as e:
            msg = str(e)
            assert "apple" in msg and "banana" in msg, f"message should show both values, got: {msg!r}"
        else:
            raise SystemExit("expect_equal('apple', 'banana') did not raise AssertionError")
        print("OK")
    """)


def c02_more_asserts(ctx):
    ctx.py("""
        from hardway.asserts import expect_true, expect_in
        expect_true(True); expect_in(2, [1, 2])
        for call in (lambda: expect_true(False, "nope"), lambda: expect_in(9, [1, 2])):
            try:
                call()
            except AssertionError:
                continue
            raise SystemExit("expect_true/expect_in did not raise AssertionError")
        print("OK")
    """)


# ---- lesson 03 ------------------------------------------------------------------------------
GOOD = {"test_alpha.py": """
    def helper():
        raise RuntimeError("helper() is not a test and must not be called")
    def test_one():
        assert 1 + 1 == 2
    def test_two():
        assert "a" in "abc"
""", "not_a_test.py": "raise SystemExit('files not named test_*.py must not be imported')\n"}

MIXED = {"test_mixed.py": """
    def test_pass_first():
        pass
    def test_fails():
        assert 1 == 2, "one is not two"
    def test_errors():
        return 1 / 0
    def test_pass_last():
        pass
"""}


def c03_discovery(ctx):
    need_file(ctx, "hardway/runner.py")
    code, counts, out = ctx.runner(suite(GOOD))
    expect_summary(counts, (2, 0, 0), out)
    if code != 0:
        raise Waiting(f"all tests passed, exit code should be 0, got {code}")


def c03_isolation(ctx):
    code, counts, out = ctx.runner(suite(MIXED))
    expect_summary(counts, (2, 1, 1), out)
    if code != 1:
        raise Waiting(f"a failed run must exit 1, got {code}")


def c03_broken_file(ctx):
    folder = suite({"test_broken.py": "def test_x(:\n", "test_ok.py": "def test_ok():\n    pass\n"})
    code, counts, out = ctx.runner(folder)
    expect_summary(counts, (1, 0, 1), out)


def c03_no_tests(ctx):
    code, counts, out = ctx.runner(suite({}))
    if code != 5:
        raise Waiting(f"a folder with no tests must exit 5 (like pytest), got {code}\n" + last_lines(out))


def c03_keyword(ctx):
    code, counts, out = ctx.runner(suite(MIXED), "-k", "pass_")
    expect_summary(counts, (2, 0, 0), out)


def c03_smoke(ctx):
    need_file(ctx, "tests/test_smoke.py")
    code, counts, out = ctx.runner(ctx.ws / "tests" / "test_smoke.py")
    if code != 0 or not counts or counts[0] < 2:
        raise Waiting("tests/test_smoke.py should have at least 2 passing tests\n" + last_lines(out))


# ---- lesson 04 ------------------------------------------------------------------------------
FIXTURE_SUITE = {"fixtures.py": """
    import pathlib
    from hardway.fixtures import fixture
    LOG = pathlib.Path(__file__).with_name("log.txt")
    def log(msg):
        with open(LOG, "a") as fh:
            fh.write(msg + "\\n")
    @fixture(scope="session")
    def config():
        log("config-setup")
        yield {"n": 1}
        log("config-teardown")
    @fixture
    def user(config):
        log("user-setup")
        yield "u"
        log("user-teardown")
""", "test_fx.py": """
    from fixtures import log
    def test_a(user, config):
        log("test_a")
        assert user == "u" and config["n"] == 1
    def test_b(user):
        log("test_b")
        assert False, "fails on purpose"
    def test_c():
        log("test_c")
    def test_d(no_such_fixture):
        log("test_d")
"""}
EXPECTED_LOG = ["config-setup", "user-setup", "test_a", "user-teardown", "user-setup", "test_b",
                "user-teardown", "test_c", "config-teardown"]


def fixture_run(ctx):
    if not hasattr(ctx, "_fx"):
        need_file(ctx, "hardway/fixtures.py")
        folder = suite(FIXTURE_SUITE)
        code, counts, out = ctx.runner(folder)
        log_file = folder / "log.txt"
        ctx._fx = (counts, out, log_file.read_text().split() if log_file.exists() else [])
    return ctx._fx


def c04_inject(ctx):
    counts, out, log = fixture_run(ctx)
    if "test_a" not in log or counts is None or counts[0] < 1:
        raise Waiting("test_a(user, config) should receive the fixture values and pass\n" + last_lines(out))


def c04_per_test(ctx):
    _, _, log = fixture_run(ctx)
    if log.count("user-setup") != 2 or log.count("config-setup") != 1:
        raise Waiting(f"expected a test-scoped fixture set up once per test (2x) and a session fixture once; "
                      f"log was {log}")


def c04_teardown(ctx):
    _, _, log = fixture_run(ctx)
    if log != EXPECTED_LOG:
        raise Waiting(f"expected setup/teardown order\n  {EXPECTED_LOG}\nbut the log was\n  {log}")


def c04_unknown(ctx):
    counts, out, _ = fixture_run(ctx)
    expect_summary(counts, (2, 1, 1), out)


def c04_base_url(ctx):
    need_file(ctx, "tests/fixtures.py")
    folder = pathlib.Path(tempfile.mkdtemp(prefix="vhw-"))
    shutil.copy(ctx.ws / "tests" / "fixtures.py", folder / "fixtures.py")
    (folder / "test_probe.py").write_text(
        "import os\ndef test_base_url(base_url):\n    assert base_url == os.environ['BASE_URL'], base_url\n")
    code, counts, out = ctx.runner(folder)
    expect_summary(counts, (1, 0, 0), out)


# ---- lesson 05 ------------------------------------------------------------------------------
def c05_get(ctx):
    need_file(ctx, "hardway/api.py")
    ctx.py("""
        import os
        from hardway.api import HttpClient
        r = HttpClient(os.environ["BASE_URL"]).get("/api/health")
        assert r.status == 200 and r.json()["status"] == "ok", r
        print("OK")
    """)


def c05_no_raise(ctx):
    ctx.py("""
        import os
        from hardway.api import HttpClient
        r = HttpClient(os.environ["BASE_URL"]).get("/api/products/999999")
        assert r.status == 404, f"expected status 404, got {r.status}"
        assert r.json()["error"]["code"] == "NOT_FOUND", r.json()
        print("OK")
    """)


def c05_cookies(ctx):
    ctx.py("""
        import os
        from hardway.api import HttpClient
        base = os.environ["BASE_URL"]
        user = HttpClient(base).post("/api/test/users", json={}).json()
        c = HttpClient(base)
        r = c.post("/api/auth/login", json={"username": user["username"], "password": user["password"]})
        assert r.status == 200, f"login: {r.status}"
        me = c.get("/api/auth/me")
        assert me.status == 200, f"/api/auth/me after login should be 200 (cookie kept), got {me.status}"
        other = HttpClient(base).get("/api/auth/me")
        assert other.status == 401, f"a second client must not share cookies: got {other.status}"
        print("OK")
    """)


def c05_tests(ctx):
    run_suite_target(ctx, "test_api_", 3)


def c05_bugs(ctx):
    catches_bugs(ctx, "test_api_")


# ---- lesson 06 ------------------------------------------------------------------------------
def c06_query(ctx):
    need_file(ctx, "hardway/db.py")
    ctx.py("""
        from hardway.db import query
        rows = query("SELECT COUNT(*) AS n FROM products")
        assert isinstance(rows, list) and isinstance(rows[0], dict), f"expected a list of dicts, got {rows!r}"
        assert rows[0]["n"] > 0, rows
        sku = query("SELECT sku FROM products WHERE id = ?", (1,))
        assert sku == [{"sku": "ELEC-001"}], sku
        print("OK")
    """)


def c06_readonly(ctx):
    ctx.py("""
        import sqlite3
        from hardway.db import query
        try:
            query("UPDATE products SET stock = stock WHERE id = -1")
        except sqlite3.OperationalError as e:
            assert "readonly" in str(e), e
            print("OK")
        else:
            raise SystemExit("an UPDATE went through: open the database read-only (mode=ro)")
    """)


def c06_tests(ctx):
    run_suite_target(ctx, "test_db_", 2)


def c06_bugs(ctx):
    catches_bugs(ctx, "test_db_")


# ---- lesson 07 ------------------------------------------------------------------------------
def c07_driver(ctx):
    try:
        with urllib.request.urlopen(ctx.driver_url + "/status", timeout=5) as r:
            ready = json.loads(r.read())["value"]["ready"]
    except (OSError, ValueError, KeyError):
        ready = False
    if not ready:
        raise Waiting(f"no ready chromedriver at {ctx.driver_url} — start it: chromedriver --port=9515")


def c07_session(ctx):
    need_file(ctx, "hardway/webdriver.py")
    ctx.py("""
        import os
        from hardway.webdriver import Browser
        b = Browser()
        try:
            b.get(os.environ["BASE_URL"] + "/login")
            assert b.url.endswith("/login"), b.url
        finally:
            b.quit()
        print("OK")
    """)


def c07_error(ctx):
    ctx.py("""
        import os
        from hardway.webdriver import Browser, WebDriverError
        b = Browser()
        try:
            b.get(os.environ["BASE_URL"] + "/login")
            try:
                b.find_now("#there-is-no-such-element")
            except WebDriverError as e:
                assert e.error == "no such element", e.error
            else:
                raise SystemExit("find_now() of a missing element did not raise WebDriverError")
        finally:
            b.quit()
        print("OK")
    """)


def c07_login(ctx):
    ctx.py("""
        import os, time
        from hardway.api import HttpClient
        from hardway.webdriver import Browser
        base = os.environ["BASE_URL"]
        user = HttpClient(base).post("/api/test/users", json={}).json()
        b = Browser()
        try:
            b.get(base + "/login")
            time.sleep(1)   # the checker may sleep; your tests should not (lesson 08)
            b.type('[data-testid="username"]', user["username"])
            b.type('[data-testid="password"]', user["password"])
            b.click('[data-testid="login-button"]')
            for _ in range(50):
                if "/login" not in b.url:
                    break
                time.sleep(0.1)
            assert "/login" not in b.url, f"still on {b.url} after login"
            b.screenshot("vhw-check.png")
            with open("vhw-check.png", "rb") as fh:
                assert fh.read(8) == b"\\x89PNG\\r\\n\\x1a\\n", "screenshot() did not write a PNG file"
        finally:
            b.quit()
            if os.path.exists("vhw-check.png"):
                os.remove("vhw-check.png")
        print("OK")
    """)


def c07_tests(ctx):
    run_suite_target(ctx, "test_ui_login", 2)


# ---- lesson 08 ------------------------------------------------------------------------------
def c08_wait_value(ctx):
    need_file(ctx, "hardway/wait.py")
    ctx.py("""
        from hardway.wait import wait_until
        calls = []
        def cond():
            calls.append(1)
            if len(calls) < 3:
                raise LookupError("not yet")
            return "ready"
        assert wait_until(cond, timeout=2, interval=0.01) == "ready"
        print("OK")
    """)


def c08_wait_timeout(ctx):
    ctx.py("""
        import time
        from hardway.wait import wait_until
        t0 = time.monotonic()
        try:
            wait_until(lambda: False, timeout=0.5, interval=0.05, message="the moon to turn blue")
        except TimeoutError as e:
            took = time.monotonic() - t0
            assert 0.4 <= took <= 1.5, f"timeout=0.5 but waited {took:.2f}s"
            assert "the moon to turn blue" in str(e), f"say what you waited for: {e}"
            print("OK")
        else:
            raise SystemExit("wait_until(lambda: False) did not raise TimeoutError")
    """)


def c08_autowait(ctx):
    ctx.py("""
        import os
        from hardway.webdriver import Browser
        b = Browser()
        try:
            b.get(os.environ["BASE_URL"] + "/lab")
            b.click("#delayed-enable")       # disabled for 3 s
            assert b.text("#delayed-enable") == "Clicked!", b.text("#delayed-enable")
            assert b.text("#appeared") == "I have appeared!"
        finally:
            b.quit()
        print("OK")
    """)


def c08_no_sleep(ctx):
    need_file(ctx, "tests")
    bad = [f"{p.relative_to(ctx.ws)}:{i}" for p in sorted((ctx.ws / "tests").rglob("*.py"))
           for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1)
           if re.search(r"\bsleep\s*\(", line) and not line.lstrip().startswith("#")]
    if bad:
        raise Waiting("time.sleep() found in tests — wait for a condition instead: " + ", ".join(bad))


def c08_stable(ctx):
    for i in range(3):
        code, counts, out = ctx.runner(ctx.ws / "tests", "-k", "test_ui_lab")
        if code != 0 or not counts or counts[0] < 2:
            raise Waiting(f"run {i + 1} of 3: tests/test_ui_lab.py must pass every time (2+ tests)\n"
                          + last_lines(out))


# ---- lesson 09 ------------------------------------------------------------------------------
SELECTOR = re.compile(r"""data-testid|["'][#.\[][\w\[]|find_now\(|find_all\(""")


def c09_pages(ctx):
    pages = [p for p in (ctx.ws / "tests" / "pages").glob("*.py") if p.name != "__init__.py"] \
        if (ctx.ws / "tests" / "pages").is_dir() else []
    if len(pages) < 2:
        raise Waiting("expected at least 2 page objects in tests/pages/ (e.g. login_page.py, catalog_page.py)")


def c09_no_selectors(ctx):
    bad = [f"{p.name}:{i}" for p in sorted((ctx.ws / "tests").glob("test_ui_*.py"))
           for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1)
           if SELECTOR.search(line) and not line.lstrip().startswith("#")]
    if bad:
        raise Waiting("selectors belong in tests/pages/, not in test files: " + ", ".join(bad))


def c09_tests(ctx):
    run_suite_target(ctx, "test_ui_", 6)


def c09_bugs(ctx):
    catches_bugs(ctx, "test_ui_")


# ---- lesson 10 ------------------------------------------------------------------------------
def c10_junit(ctx):
    folder = suite(MIXED)
    report = folder / "report.xml"
    ctx.runner(folder, "--junit", str(report))
    if not report.exists():
        raise Waiting("--junit report.xml did not write a file")
    try:
        root = ET.parse(report).getroot()
    except ET.ParseError as e:
        raise Waiting(f"report.xml is not valid XML: {e}") from None
    suite_el = root if root.tag == "testsuite" else root.find("testsuite")
    if suite_el is None:
        raise Waiting(f"expected a <testsuite> element, root was <{root.tag}>")
    got = {k: suite_el.get(k) for k in ("tests", "failures", "errors")}
    if got != {"tests": "4", "failures": "1", "errors": "1"}:
        raise Waiting(f"expected tests=4 failures=1 errors=1 on <testsuite>, got {got}")
    cases = suite_el.findall("testcase")
    failed = [c for c in cases if c.find("failure") is not None]
    if len(cases) != 4 or len(failed) != 1 or not failed[0].get("name", "").endswith("test_fails"):
        raise Waiting("expected 4 <testcase> elements and <failure> inside the one named test_fails")
    if "one is not two" not in (failed[0].find("failure").get("message") or ""):
        raise Waiting("<failure message=...> should carry the assertion message ('one is not two')")


def c10_screenshot(ctx):
    need_file(ctx, "tests/fixtures.py")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="vhw-"))
    shutil.copytree(ctx.ws / "tests", tmp / "tests")
    (tmp / "tests" / "test_zz_vhw_probe.py").write_text(
        "def test_vhw_probe(driver, base_url):\n"
        "    driver.get(base_url + '/login')\n"
        "    assert False, 'probe fails on purpose'\n", encoding="utf-8")
    code, counts, out = ctx.runner(tmp / "tests", "-k", "vhw_probe", cwd=tmp)
    pngs = list((tmp / "artifacts").glob("*.png")) if (tmp / "artifacts").is_dir() else []
    if counts != (0, 1, 0) or not pngs:
        raise Waiting("a failing UI test should leave a screenshot in artifacts/*.png "
                      f"(found {len(pngs)})\n" + last_lines(out))


# ---- lesson 11 (capstone) -------------------------------------------------------------------
def c11_green(ctx):
    for i in range(2):
        code, counts, out = ctx.runner(ctx.ws / "tests")
        if code != 0 or not counts or counts[0] < 12:
            raise Waiting(f"run {i + 1} of 2: the whole suite must pass (12+ tests) on a clean ShopLab\n"
                          + last_lines(out))


def c11_red(ctx):
    report = pathlib.Path(tempfile.mkdtemp(prefix="vhw-")) / "bugs.xml"
    ctx.bug_mode(True)
    try:
        code, counts, out = ctx.runner(ctx.ws / "tests", "--junit", str(report))
    finally:
        ctx.bug_mode(False)
    if not report.exists():
        raise Waiting("no JUnit report written")
    failing = [c for c in ET.parse(report).getroot().iter("testcase") if c.find("failure") is not None]
    files = {c.get("classname") for c in failing}
    if len(failing) < 4 or len(files) < 3:
        raise Waiting(f"with Bug Mode ON expected 4+ failing tests in 3+ files (api, db, ui); got "
                      f"{len(failing)} in {sorted(files)}")


LESSONS = {
    "02": ("Assertions and exit codes", [
        ("ShopLab answers at BASE_URL", c02_shoplab),
        ("first_check.py exits 0 against a healthy ShopLab", c02_first_check_pass),
        ("first_check.py exits non-zero when the check cannot pass", c02_first_check_fail),
        ("expect_equal() passes on equal values and explains a mismatch", c02_expect_equal),
        ("expect_true() and expect_in() raise AssertionError", c02_more_asserts)]),
    "03": ("The test runner", [
        ("runner finds test_* functions in test_*.py files only", c03_discovery),
        ("a failure or an error does not stop the other tests", c03_isolation),
        ("a file that cannot be imported counts as an error, not a crash", c03_broken_file),
        ("an empty run exits with code 5", c03_no_tests),
        ("-k selects tests by name", c03_keyword),
        ("tests/test_smoke.py passes", c03_smoke)]),
    "04": ("Fixtures", [
        ("fixture values are injected by parameter name", c04_inject),
        ("test fixtures run per test, session fixtures once", c04_per_test),
        ("teardown runs after every test, even a failing one, in the right order", c04_teardown),
        ("an unknown fixture is an error for that test only", c04_unknown),
        ("tests/fixtures.py provides base_url", c04_base_url)]),
    "05": ("HTTP client and API tests", [
        ("HttpClient.get() returns status and JSON", c05_get),
        ("a 404 is a Response, not an exception", c05_no_raise),
        ("one client keeps its cookies; two clients do not share them", c05_cookies),
        ("tests/test_api_*.py pass (3+ tests)", c05_tests),
        ("API tests fail when ShopLab Bug Mode is ON", c05_bugs)]),
    "06": ("Database checks", [
        ("query() returns rows as dicts and takes parameters", c06_query),
        ("the connection is read-only", c06_readonly),
        ("tests/test_db_*.py pass (2+ tests)", c06_tests),
        ("DB tests fail when ShopLab Bug Mode is ON", c06_bugs)]),
    "07": ("WebDriver by hand", [
        ("chromedriver is ready at DRIVER_URL", c07_driver),
        ("Browser() opens a session and navigates", c07_session),
        ("a missing element raises WebDriverError('no such element')", c07_error),
        ("type, click and screenshot work (login flow)", c07_login),
        ("tests/test_ui_login.py passes (2+ tests)", c07_tests)]),
    "08": ("Waiting", [
        ("wait_until() retries until a value comes back", c08_wait_value),
        ("wait_until() times out on time and says what it waited for", c08_wait_timeout),
        ("click() and text() wait for slow elements by themselves", c08_autowait),
        ("no time.sleep() in tests/", c08_no_sleep),
        ("tests/test_ui_lab.py passes 3 runs in a row", c08_stable)]),
    "09": ("Page objects", [
        ("tests/pages/ holds 2+ page objects", c09_pages),
        ("no selectors in tests/test_ui_*.py", c09_no_selectors),
        ("tests/test_ui_*.py pass (6+ tests)", c09_tests),
        ("UI tests fail when ShopLab Bug Mode is ON", c09_bugs)]),
    "10": ("Reports for CI", [
        ("--junit writes a JUnit XML report CI can read", c10_junit),
        ("a failing UI test leaves a screenshot in artifacts/", c10_screenshot)]),
    "11": ("Capstone", [
        ("the whole suite is green twice in a row on a clean ShopLab", c11_green),
        ("with Bug Mode ON 4+ tests fail across api, db and ui files", c11_red)]),
}


def run_lesson(ctx, lesson_id):
    title, checks = LESSONS[lesson_id]
    print(f"\nLesson {lesson_id} — {title}")
    ok = True
    for name, check in checks:
        started = time.monotonic()
        try:
            check(ctx)
            print(f"  [ OK ] {name}  ({time.monotonic() - started:.1f}s)")
        except Waiting as w:
            ok = False
            print(f"  [WAIT] {name}")
            print(textwrap.indent(str(w), "         "))
        except subprocess.TimeoutExpired:
            ok = False
            print(f"  [WAIT] {name}\n         timed out — is something hanging (a browser, a server)?")
    return ok


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("lesson", help="02..11, 'all' or 'list'")
    parser.add_argument("--workspace", default="vhw-workspace", help="folder with hardway/ and tests/ (default: vhw-workspace)")
    parser.add_argument("--base-url", default=os.environ.get("BASE_URL", "http://localhost:3000"))
    parser.add_argument("--driver-url", default=os.environ.get("DRIVER_URL", "http://localhost:9515"))
    parser.add_argument("--db", default=os.environ.get("SHOPLAB_DB", str(ROOT / "practice-app" / "data" / "shoplab.db")))
    args = parser.parse_args(argv)

    if args.lesson == "list":
        for lid, (title, checks) in LESSONS.items():
            print(f"{lid}  {title}")
            for name, _ in checks:
                print(f"      - {name}")
        return 0
    ids = list(LESSONS) if args.lesson == "all" else [args.lesson.zfill(2)]
    unknown = [i for i in ids if i not in LESSONS]
    if unknown:
        parser.error(f"unknown lesson {unknown[0]} — use one of {', '.join(LESSONS)}")
    workspace = pathlib.Path(args.workspace)
    workspace = (workspace if workspace.is_absolute() else ROOT / workspace).resolve()
    if not workspace.is_dir():
        print(f"workspace {workspace} not found — create it first (lesson 01, Tips)")
        return 2
    ctx = Ctx(workspace, args.base_url.rstrip("/"), args.driver_url.rstrip("/"), pathlib.Path(args.db).resolve())
    results = [run_lesson(ctx, i) for i in ids]
    passed = sum(results)
    print(f"\n{passed}/{len(results)} lesson(s) complete")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
