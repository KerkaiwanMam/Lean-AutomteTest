"""Lesson 05 — an HTTP client (named api.py, not http.py: that name would hide the standard library's http package) on top of urllib that keeps cookies and never raises on 4xx/5xx."""
import http.cookiejar
import json
import urllib.error
import urllib.parse
import urllib.request

from hardway import BASE_URL


class Response:
    def __init__(self, status, headers, body):
        self.status = status
        self.headers = headers
        self.body = body

    @property
    def text(self):
        return self.body.decode("utf-8", errors="replace")

    def json(self):
        return json.loads(self.body) if self.body else None

    def __repr__(self):
        return f"<Response {self.status} {self.text[:80]!r}>"


class HttpClient:
    def __init__(self, base_url=BASE_URL, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.cookies = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies))

    def request(self, method, path, json_body=None, params=None, headers=None):
        url = self.base_url + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        data = None
        all_headers = {"Accept": "application/json", **(headers or {})}
        if json_body is not None:
            data = json.dumps(json_body).encode("utf-8")
            all_headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, method=method, headers=all_headers)
        try:
            with self.opener.open(req, timeout=self.timeout) as resp:
                return Response(resp.status, dict(resp.headers), resp.read())
        except urllib.error.HTTPError as err:  # 4xx/5xx is an answer to check, not a crash
            return Response(err.code, dict(err.headers), err.read())

    def get(self, path, params=None):
        return self.request("GET", path, params=params)

    def post(self, path, json=None):  # noqa: A002 — same keyword as popular clients
        return self.request("POST", path, json_body=json)

    def patch(self, path, json=None):  # noqa: A002
        return self.request("PATCH", path, json_body=json)

    def delete(self, path):
        return self.request("DELETE", path)
