"""Notify IndexNow when either public electricity page changes."""

import hashlib
import json
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ORIGIN = "https://fonsora.net"
PAGES = ("/examples/western-electricity/", "/data/western-electricity/electricity-generation/")
KEY = "609602e364aef54df4814a778537f861"
STATE = Path(".github/indexnow-state.json")
AGENT = "FonsoraReleaseVerifier/indexnow"


class Canonical(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "link" and "canonical" in fields.get("rel", "").split():
            self.links.append(fields.get("href"))


def fingerprint(url):
    request = Request(url, headers={"User-Agent": AGENT})
    try:
        with urlopen(request, timeout=30) as response:
            if response.geturl() != url or response.headers.get_content_type() != "text/html":
                raise ValueError(f"Unexpected page response for {url}")
            body = response.read(256_001)
    except HTTPError as error:
        if error.code in (404, 410):
            return "removed"
        raise
    canonical = Canonical()
    canonical.feed(body.decode("utf-8"))
    start, end = body.find(b"<main"), body.find(b"</main>")
    if len(body) > 256_000 or canonical.links != [url] or not 0 <= start < end:
        raise ValueError(f"Missing or unexpected canonical content at {url}")
    return hashlib.sha256(body[start:end]).hexdigest()


def main():
    previous = json.loads(STATE.read_text()) if STATE.exists() else {}
    changed = {}
    for path in PAGES:
        url = ORIGIN + path
        current = fingerprint(url)
        prior = previous.get(url, {}).get("fingerprint", "removed")
        if current != prior:
            changed[url] = current
    if not changed:
        print("No published page changes since the last acknowledgment.")
        return

    ownership_url = f"{ORIGIN}/{KEY}.txt"
    with urlopen(Request(ownership_url, headers={"User-Agent": AGENT}), timeout=30) as response:
        if response.geturl() != ownership_url or response.read(100) != KEY.encode():
            raise ValueError("IndexNow ownership file does not match the site's key.")
    payload = {"host": "fonsora.net", "key": KEY, "urlList": list(changed)}
    request = Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json", "User-Agent": AGENT})
    with urlopen(request, timeout=30) as response:
        if response.status not in (200, 202):
            raise ValueError(f"Unexpected IndexNow status {response.status}")
        status = response.status
    for url, digest in changed.items():
        previous[url] = {"fingerprint": digest, "http_status": status,
                         "acknowledged_at": datetime.now(timezone.utc).isoformat()}
        print(f"IndexNow HTTP {status} for {url}")
    STATE.write_text(json.dumps(previous, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
