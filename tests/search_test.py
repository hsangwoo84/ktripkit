#!/usr/bin/env python3
"""Browser test for the Pagefind search page (/{lang}/search/).

Checks, per language:
  - no /pagefind/ request on the search page until the box is focused/typed
  - the probe term returns hits, all inside that language's own index
  - localized status text, no horizontal overflow, zero console errors
Also checks a normal page never loads /pagefind/, the empty state, the
suggestion chips, tool shortcut chips and a shared ?q= link.

    python3 tests/search_test.py
"""
from __future__ import annotations

import functools
import http.server
import json
import os
import re
import socketserver
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
PORT = 8777

os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/lib/x86_64-linux-gnu")

from playwright.sync_api import sync_playwright  # noqa: E402

# One probe per language (also the words the brief names).
TERMS = {
    "en": "tax refund",
    "ko": "기후동행카드",
    "ja": "タクシー",
    "zh-tw": "氣候同行卡",
    "zh-cn": "气候同行卡",
    "es": "devolución de impuestos",
    "id": "pengembalian pajak",
}
# Second term per language (used for the "try" chip), expects at least 1 hit.
TERMS2 = {
    "en": "Incheon airport",
    "ko": "티머니",
    "ja": "仁川空港",
    "zh-tw": "仁川機場",
    "zh-cn": "仁川机场",
    "es": "aeropuerto de Incheon",
    "id": "bandara Incheon",
}

failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)
    print("  FAIL", msg)


def serve() -> socketserver.TCPServer:
    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    handler = functools.partial(Handler, directory=str(PUBLIC))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main() -> int:
    if not (PUBLIC / "pagefind" / "pagefind-entry.json").exists():
        print("public/pagefind missing — run tools/build.py first")
        return 2
    httpd = serve()
    base = f"http://127.0.0.1:{PORT}"
    summary: list[tuple[str, str, int, int, str]] = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for lang, term in TERMS.items():
            ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                      is_mobile=True, has_touch=True, locale="en-US")
            page = ctx.new_page()
            errors: list[str] = []
            reqs: list[str] = []
            page.on("console", lambda m: errors.append(f"console:{m.type}:{m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(f"pageerror:{exc}"))
            page.on("request", lambda r: reqs.append(r.url) if "/pagefind/" in r.url else None)
            page.goto(f"{base}/{lang}/search/", wait_until="networkidle")
            page.wait_for_timeout(400)

            # 1. lazy: nothing from /pagefind/ before the visitor interacts
            if reqs:
                fail(f"/{lang}/search/: loaded pagefind before interaction: {reqs[:3]}")
            if page.evaluate("document.documentElement.scrollWidth - window.innerWidth") > 1:
                fail(f"/{lang}/search/: horizontal overflow")
            robots = page.get_attribute('meta[name="robots"]', "content")
            if robots != "noindex,follow":
                fail(f"/{lang}/search/: robots {robots!r}")

            # 2. focus + type the probe term
            input_el = page.locator("#site-search")
            input_el.click()
            input_el.fill(term)
            try:
                page.wait_for_selector(".search-hit", timeout=15000)
            except Exception:  # noqa: BLE001
                fail(f"/{lang}/search/: no hits for {term!r} — status {page.inner_text('#search-status')!r}")
                ctx.close()
                continue
            page.wait_for_timeout(300)
            hits = page.locator(".search-hit")
            n = hits.count()
            hrefs = page.eval_on_selector_all(".search-hit", "els => els.map(a => a.getAttribute('href'))")
            wrong = [h for h in hrefs if not (h or "").startswith(f"/{lang}/")]
            if wrong:
                fail(f"/{lang}/search/: cross-language hit(s) {wrong[:3]}")
            if n == 0:
                fail(f"/{lang}/search/: 0 hit cards for {term!r}")
            if not page.locator(".search-hit-excerpt mark").count():
                fail(f"/{lang}/search/: excerpts carry no <mark> for {term!r}")
            status = page.inner_text("#search-status")
            if term.lower() not in status.lower() and lang not in ("ja", "zh-tw", "zh-cn", "ko"):
                fail(f"/{lang}/search/: status lacks query: {status!r}")
            for e in errors:
                # third-party noise from the site-wide partner tag (blocked CORS
                # on a localhost origin) is not a search error
                if any(k in e for k in ("favicon", "emrldtp", "Access to fetch", "ERR_FAILED", "config is not valid")):
                    continue
                fail(f"/{lang}/search/: {e}")

            # 3. second probe via the "try" chip
            n2 = 0
            chip = page.locator(f'.search-chips [data-q="{TERMS2[lang]}"]')
            if chip.count() != 1:
                fail(f"/{lang}/search/: try chip {TERMS2[lang]!r} missing")
            else:
                chip.first.click()
                page.wait_for_timeout(1800)
                n2 = page.locator(".search-hit").count()
                if n2 == 0:
                    fail(f"/{lang}/search/: 0 hits for chip {TERMS2[lang]!r}")

            # 4. tool shortcut chips link to this language's tool pages
            sc = page.eval_on_selector_all(".search-shortcut", "els => els.map(a => a.getAttribute('href'))")
            if len(sc) < 4 or any(not h.startswith(f"/{lang}/tools/") for h in sc):
                fail(f"/{lang}/search/: shortcut chips {sc}")

            summary.append((lang, term, n, n2, status))
            print(f"  {lang:5} {term!r}: {n} hits (top 20 shown) | chip {TERMS2[lang]!r}: {n2} hits | status: {status}")
            ctx.close()

        # 5. English: empty state, shared ?q= link, and a normal page never loads pagefind
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, locale="en-US")
        page = ctx.new_page()
        reqs = []
        page.on("request", lambda r: reqs.append(r.url) if "/pagefind/" in r.url else None)
        page.goto(f"{base}/en/search/?q=tax+refund", wait_until="networkidle")
        page.wait_for_selector(".search-hit", timeout=15000)
        if page.input_value("#site-search") != "tax refund":
            fail("shared ?q= link did not fill the box")
        page.fill("#site-search", "zzqqxxyy")
        page.wait_for_timeout(1500)
        status = page.inner_text("#search-status")
        if "no results" not in status.lower():
            fail(f"empty state status {status!r}")
        if page.locator(".search-hit").count():
            fail("empty state still shows hits")
        if "zzqqxxyy" not in page.url:
            fail(f"query not kept in the URL: {page.url}")

        reqs.clear()
        page.goto(f"{base}/en/", wait_until="networkidle")
        page.wait_for_timeout(500)
        if reqs:
            fail(f"home page loaded pagefind: {reqs[:3]}")
        if page.locator(".head-search").count() != 1:
            fail("header search link missing")
        else:
            page.click(".head-search")
            page.wait_for_load_state("networkidle")
            if "/en/search/" not in page.url:
                fail(f"header search link -> {page.url}")
        # on the search page "/" focuses the box
        if "/en/search/" in page.url:
            page.mouse.click(20, 500)
            page.keyboard.press("/")
            page.wait_for_timeout(150)
            if page.evaluate("document.activeElement && document.activeElement.id") != "site-search":
                fail("\"/\" on the search page did not focus the box")
        # "/" inside a field is typed, not hijacked; Ctrl/Cmd+K opens search from a page
        page.goto(f"{base}/en/courses/", wait_until="networkidle")
        page.click("#course-search")
        page.keyboard.type("a/b")
        if "/en/search/" in page.url:
            fail("typing / inside a field navigated to search")
        page.mouse.click(20, 400)
        page.keyboard.press("Control+k")
        try:
            page.wait_for_url("**/en/search/**", timeout=5000)
        except Exception:  # noqa: BLE001
            fail(f"Ctrl+K did not open search -> {page.url}")
        ctx.close()
        browser.close()

    httpd.shutdown()
    print(f"languages tested: {len(summary)}")
    print(f"failures: {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
