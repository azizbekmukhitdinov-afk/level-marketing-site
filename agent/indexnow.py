#!/usr/bin/env python3
"""Tell Yandex and Bing (IndexNow) about site pages. No args: every URL in docs/sitemaps/*.xml; or pass URLs."""
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = (ROOT / "agent" / "indexnow.key").read_text().strip()
urls = sys.argv[1:] or [u for f in sorted((ROOT / "docs" / "sitemaps").glob("*.xml")) for u in re.findall(r"<loc>([^<]+)</loc>", f.read_text())]
for part in (urls[i:i + 9000] for i in range(0, len(urls), 9000)):  # the protocol takes up to 10 000 addresses at a time
    body = json.dumps({"host": "levelm.uz", "key": KEY, "keyLocation": f"https://levelm.uz/{KEY}.txt", "urlList": part}).encode()
    for endpoint in ("https://yandex.com/indexnow", "https://api.indexnow.org/indexnow"):
        req = urllib.request.Request(endpoint, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print(endpoint, r.status, len(part), "urls")
        except urllib.error.HTTPError as e:
            print(endpoint, e.code, e.read()[:200])
        except OSError as e:  # dropped connection or timeout: report and try the next endpoint
            print(endpoint, "error:", e)
