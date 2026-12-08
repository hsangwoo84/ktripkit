#!/usr/bin/env python3
"""IndexNow ping — submit K-TripKit URLs to Bing and Naver.

    python3 tools/ping_indexnow.py                 # every URL in public/sitemap.xml
    python3 tools/ping_indexnow.py --dry-run       # show the payload only
    python3 tools/ping_indexnow.py --engine bing   # one engine only (bing|naver)
    python3 tools/ping_indexnow.py --check-key     # GET https://ktripkit.com/<key>.txt
    python3 tools/ping_indexnow.py --url /en/ --url /ko/tools/tax-refund/

The key lives in src/indexnow.txt and is published as public/<key>.txt by
tools/build.py, so https://ktripkit.com/<key>.txt answers 200 with the key.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY_FILE = ROOT / "src" / "indexnow.txt"
SITEMAP = ROOT / "public" / "sitemap.xml"
HOST = "ktripkit.com"
BASE = f"https://{HOST}"

# Cloudflare's bot rules answer the bare urllib user agent with 403, so every
# request here names the site — the same string IndexNow itself sends.
UA = "K-TripKit-indexnow/1.0 (+https://ktripkit.com)"

ENGINES = {
    "bing": "https://api.indexnow.org/indexnow",
    "naver": "https://searchadvisor.naver.com/indexnow",
}


def key() -> str:
    raw = KEY_FILE.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[a-f0-9]{32}", raw):
        sys.exit(f"IndexNow key must be 32 lowercase hex chars: {raw!r}")
    return raw


def sitemap_urls() -> list[str]:
    xml = SITEMAP.read_text(encoding="utf-8")
    return [u.strip() for u in re.findall(r"<loc>(.*?)</loc>", xml)]


def payload(urls: list[str]) -> dict:
    k = key()
    return {"host": HOST, "key": k, "keyLocation": f"{BASE}/{k}.txt", "urlList": urls}


def post(endpoint: str, body: dict) -> tuple[int, str]:
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(endpoint, data=data, method="POST", headers={
        "Content-Type": "application/json; charset=utf-8",
        "User-Agent": UA,
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return res.status, (res.read() or b"").decode("utf-8", "replace")[:400]
    except urllib.error.HTTPError as e:
        return e.code, (e.read() or b"").decode("utf-8", "replace")[:400]


def check_key() -> int:
    url = f"{BASE}/{key()}.txt"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as res:
            text = res.read().decode("utf-8", "replace").strip()
            print(f"{url} -> {res.status} {text!r}")
            return 0 if res.status == 200 and text == key() else 1
    except urllib.error.HTTPError as e:
        print(f"{url} -> HTTP {e.code}")
        return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check-key", action="store_true")
    ap.add_argument("--engine", choices=sorted(ENGINES), action="append")
    ap.add_argument("--url", action="append", help="path(s) relative to the host, e.g. /en/")
    args = ap.parse_args()

    if args.check_key:
        return check_key()

    urls = [BASE + u for u in args.url] if args.url else sitemap_urls()
    if not urls:
        sys.exit("no URLs to submit")
    if len(urls) > 10000:
        sys.exit("IndexNow accepts at most 10,000 URLs per request")
    body = payload(urls)
    print(f"{len(urls)} URL(s), key {body['key']}, keyLocation {body['keyLocation']}")
    if args.dry_run:
        print(json.dumps(body, ensure_ascii=False, indent=2))
        return 0

    rc = 0
    for name in (args.engine or sorted(ENGINES)):
        status, text = post(ENGINES[name], body)
        ok = status in (200, 202)
        print(f"{name:6} {ENGINES[name]} -> {status} {'OK' if ok else 'FAILED'} {text}")
        if not ok:
            rc = 1
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
