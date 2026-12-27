"""Lessons 07 and 08 — drive Chrome through the W3C WebDriver protocol: plain HTTP + JSON.

Start the driver yourself first:   chromedriver --port=9515
"""
import base64
import json
import urllib.error
import urllib.request

from hardway import DRIVER_URL
from hardway.wait import wait_until

ELEMENT_KEY = "element-6066-11e4-a52e-4f735466cecf"  # fixed by the W3C spec ("web element identifier")


class WebDriverError(Exception):
    def __init__(self, error, message):
        first = message.splitlines()[0] if message else ""
        super().__init__(first if first.startswith(error) else f"{error}: {first}")  # chromedriver repeats it
        self.error = error


class Browser:
    def __init__(self, driver_url=DRIVER_URL, headless=True, timeout=5.0):
        self.driver_url = driver_url.rstrip("/")
        self.timeout = timeout  # lesson 08: how long find/click/text wait before giving up
        args = ["--window-size=1280,900"] + (["--headless=new"] if headless else [])
        caps = {"capabilities": {"alwaysMatch": {
            "browserName": "chrome", "goog:chromeOptions": {"args": args}}}}
        self.session_id = self._call("POST", "/session", caps)["sessionId"]

    # ---- lesson 07: the protocol -------------------------------------------------------------
    def _call(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.driver_url + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())["value"]
        except urllib.error.HTTPError as err:  # the spec sends errors as JSON with an HTTP error code
            value = json.loads(err.read())["value"]
            raise WebDriverError(value.get("error"), value.get("message", "")) from None

    def _s(self, path=""):
        return f"/session/{self.session_id}{path}"

    def get(self, url):
        self._call("POST", self._s("/url"), {"url": url})

    @property
    def url(self):
        return self._call("GET", self._s("/url"))

    def find_now(self, css):
        """One attempt, no waiting (lesson 07)."""
        return self._call("POST", self._s("/element"), {"using": "css selector", "value": css})[ELEMENT_KEY]

    def find_all(self, css):
        found = self._call("POST", self._s("/elements"), {"using": "css selector", "value": css})
        return [e[ELEMENT_KEY] for e in found]

    def clear_cookies(self):
        self._call("DELETE", self._s("/cookie"))

    def screenshot(self, path):
        with open(path, "wb") as fh:
            fh.write(base64.b64decode(self._call("GET", self._s("/screenshot"))))

    def quit(self):
        try:
            self._call("DELETE", self._s())
        except (WebDriverError, urllib.error.URLError):
            pass

    # ---- lesson 08: every action waits for the element first ----------------------------------
    def find(self, css):
        return wait_until(lambda: self.find_now(css), self.timeout, message=f"element {css!r}")

    def _ready(self, css):
        el = self.find_now(css)
        shown = self._call("GET", self._s(f"/element/{el}/displayed"))
        enabled = self._call("GET", self._s(f"/element/{el}/enabled"))
        return el if shown and enabled else None

    def click(self, css):
        def attempt():  # find again on every try: the old element may have been replaced (stale)
            el = self._ready(css)
            if el:
                self._call("POST", self._s(f"/element/{el}/click"), {})
                return True
            return False
        wait_until(attempt, self.timeout, message=f"{css!r} to be visible and enabled, then click")

    def type(self, css, text):
        def attempt():
            el = self._ready(css)
            if el:
                self._call("POST", self._s(f"/element/{el}/clear"), {})
                self._call("POST", self._s(f"/element/{el}/value"), {"text": text})
                return True
            return False
        wait_until(attempt, self.timeout, message=f"{css!r} to be visible and enabled, then type")

    def text(self, css):
        return self._call("GET", self._s(f"/element/{self.find(css)}/text"))

    def texts(self, css):
        return [self._call("GET", self._s(f"/element/{el}/text")) for el in self.find_all(css)]

    def wait_until_text(self, css):
        """Wait until the element has some visible text; return it."""
        return wait_until(lambda: self._call("GET", self._s(f"/element/{self.find_now(css)}/text")),
                          self.timeout, message=f"{css!r} to have text")

    def wait_for_text(self, css, expected):
        return wait_until(lambda: expected in self._call("GET", self._s(f"/element/{self.find_now(css)}/text")),
                          self.timeout, message=f"{css!r} to contain {expected!r}")

    def wait_for_url(self, part):
        return wait_until(lambda: part in self.url, self.timeout, message=f"URL to contain {part!r}")
