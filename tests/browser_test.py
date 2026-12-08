#!/usr/bin/env python3
"""Browser verification with Playwright: layout, console, tools, CLS, screenshots."""
from __future__ import annotations

import functools
import http.server
import os
import socketserver
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
WORKSPACE = ROOT.parent.parent
DOWN = WORKSPACE / "downloads"
PORT = 8765

os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/lib/x86_64-linux-gnu")

from playwright.sync_api import sync_playwright  # noqa: E402

failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)
    print("  FAIL", msg)


def serve() -> socketserver.TCPServer:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(PUBLIC))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


CLS_INIT = """
window.__cls = 0;
new PerformanceObserver((list) => {
  for (const e of list.getEntries()) { if (!e.hadRecentInput) window.__cls += e.value; }
}).observe({type: 'layout-shift', buffered: true});
"""


def visit(page, path: str, width: int):
    errors: list[str] = []
    page.on("console", lambda m: errors.append(f"console:{m.type}:{m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda exc: errors.append(f"pageerror:{exc}"))
    page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="networkidle")
    page.wait_for_timeout(500)
    overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
    if overflow > 1:
        fail(f"{path} @{width}: horizontal overflow {overflow}px")
    cls = page.evaluate("window.__cls || 0")
    if cls > 0.01:
        fail(f"{path} @{width}: CLS {cls:.4f}")
    for e in errors:
        if "favicon" in e:
            continue
        fail(f"{path} @{width}: {e}")
    return cls


def main() -> int:
    httpd = serve()
    DOWN.mkdir(parents=True, exist_ok=True)
    pages = ["/", "/en/", "/ja/", "/zh-tw/", "/zh-cn/", "/ko/",
             "/en/tools/", "/en/tools/ticketing-clock/", "/ja/tools/concert-venues/",
             "/zh-tw/tools/diet-card/", "/zh-cn/tools/tax-refund/", "/en/tools/transit-card/",
             "/en/tools/airport-transfer/", "/ja/tools/airport-transfer/", "/en/courses/",
             "/zh-tw/courses/", "/en/guides/", "/en/guides/seoul-kpop-concert-survival/",
             "/ja/guides/climate-card-vs-tmoney/", "/zh-cn/guides/google-maps-korea/",
             "/zh-tw/guides/olive-young-tax-refund/", "/en/guides/money-payments-korea/",
             "/ja/guides/korea-essentials-1330/", "/ko/tools/tax-refund/", "/ko/courses/",
             "/ko/guides/korea-essentials-1330/", "/en/feedback/", "/ja/feedback/",
             "/zh-tw/feedback/", "/zh-cn/feedback/", "/ko/feedback/", "/en/about/", "/en/privacy/"]
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        for width, height in ((1280, 900), (390, 844)):
            ctx = browser.new_context(viewport={"width": width, "height": height},
                                      device_scale_factor=2 if width < 500 else 1,
                                      is_mobile=width < 500, has_touch=width < 500,
                                      locale="en-US")
            ctx.add_init_script(CLS_INIT)
            page = ctx.new_page()
            for path in pages:
                visit(page, path, width)
            ctx.close()

        # ---------- home-screen shortcut on Samsung Internet (reported bug)
        SAM_UA = ("Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) "
                  "SamsungBrowser/23.0 Chrome/116.0.0.0 Mobile Safari/537.36")
        sam = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, user_agent=SAM_UA, locale="ko-KR")
        page = sam.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.wait_for_timeout(5200)
        if not page.is_visible("#pwa-banner"):
            fail("shortcut banner did not appear on Samsung Internet")
        else:
            label = page.inner_text("#pwa-banner-install")
            if label.strip() != "방법 보기":
                fail(f"banner action label {label!r} (want 방법 보기)")
            page.click("#pwa-banner-install")
            page.wait_for_timeout(400)
            if not page.is_visible("#add-sheet"):
                fail("shortcut sheet did not open")
            tabs = page.eval_on_selector_all("#add-tabs [data-device]", "e => e.map(x => x.textContent.trim())")
            if len(tabs) != 5:
                fail(f"shortcut sheet tabs {tabs}")
            steps = page.eval_on_selector_all("#add-steps li", "e => e.map(x => x.textContent.trim())")
            if len(steps) != 2:
                fail(f"shortcut sheet steps {steps}")
            if page.get_attribute("#add-tabs [data-device=samsung]", "aria-selected") != "true":
                fail("Samsung Internet tab not preselected on a Samsung UA")
            if "현재 페이지 추가" not in page.inner_text("#add-steps"):
                fail("Samsung Internet path missing from the steps")
            if page.inner_text("#add-close").strip() != "확인":
                fail(f"confirm button {page.inner_text('#add-close')!r}")
            page.click("#add-tabs [data-device=ios]")
            page.wait_for_timeout(200)
            if "홈 화면에 추가" not in page.inner_text("#add-steps"):
                fail("device tab switch did not change the steps")
            page.screenshot(path=str(DOWN / "ktripkit-shortcut-sheet-mobile.png"))
            page.click("#add-close")
            page.wait_for_timeout(250)
            if page.is_visible("#add-sheet"):
                fail("confirm did not close the shortcut sheet")
            page.wait_for_timeout(3000)
            page.screenshot(path=str(DOWN / "ktripkit-shortcut-banner-mobile.png"))

        # ---------- mobile menu
        page.click("#nav-toggle")
        page.wait_for_timeout(250)
        if not page.is_visible("#mnav"):
            fail("mobile menu did not open")
        links = page.eval_on_selector_all("#mnav a", "e => e.filter(a => a.getBoundingClientRect().height > 0).length")
        if links != 5:
            fail(f"mobile menu links {links}")
        page.click("#mnav a[href='/ko/guides/']")
        page.wait_for_load_state("networkidle")
        if "/ko/guides/" not in page.url:
            fail(f"mobile menu navigation -> {page.url}")
        sam.close()

        # ---------- screenshots
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="en-US")
        page = ctx.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.wait_for_timeout(600)
        page.screenshot(path=str(DOWN / "ktripkit-home-desktop.png"), full_page=True)
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/tax-refund/", wait_until="networkidle")
        page.fill("#tr-amount", "120000")
        page.wait_for_timeout(400)
        page.screenshot(path=str(DOWN / "ktripkit-tool-tax-desktop.png"), full_page=True)
        page.goto(f"http://127.0.0.1:{PORT}/en/guides/seoul-kpop-concert-survival/", wait_until="networkidle")
        page.screenshot(path=str(DOWN / "ktripkit-guide-desktop.png"), full_page=True)
        page.goto(f"http://127.0.0.1:{PORT}/en/courses/", wait_until="networkidle")
        page.click('[data-course="seoul-kpop-day"] summary')
        page.wait_for_timeout(300)
        page.screenshot(path=str(DOWN / "ktripkit-courses-desktop.png"), full_page=True)
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/airport-transfer/", wait_until="networkidle")
        page.wait_for_timeout(300)
        page.screenshot(path=str(DOWN / "ktripkit-airport-desktop.png"), full_page=True)
        ctx.close()

        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, locale="en-US")
        page = ctx.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/", wait_until="networkidle")
        page.wait_for_timeout(500)
        page.screenshot(path=str(DOWN / "ktripkit-tools-mobile.png"), full_page=True)
        page.goto(f"http://127.0.0.1:{PORT}/ja/tools/ticketing-clock/", wait_until="networkidle")
        page.fill("#tc-date", "2026-12-31")
        page.fill("#tc-time", "20:00")
        page.select_option("#tc-tz", "Asia/Tokyo")
        page.wait_for_timeout(1200)
        page.screenshot(path=str(DOWN / "ktripkit-ticket-mobile.png"), full_page=True)
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/diet-card/", wait_until="networkidle")
        page.check("[data-diet=shellfish]")
        page.check("[data-diet=peanut]")
        page.click("#dc-show")
        page.wait_for_timeout(300)
        page.screenshot(path=str(DOWN / "ktripkit-diet-card-mobile.png"))
        ctx.close()

        # ---------- functional + JS unit tests
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="en-US")
        page = ctx.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/ticketing-clock/", wait_until="networkidle")
        page.fill("#tc-date", "2026-12-31")
        page.fill("#tc-time", "20:00")
        page.select_option("#tc-tz", "America/New_York")
        page.wait_for_timeout(1200)
        days = page.inner_text("#cd-d")
        if not days.isdigit():
            fail(f"ticket countdown did not start: {days!r}")
        kst = page.inner_text("#tc-times")
        if "KST" not in kst and "Seoul" not in kst and "Jan" not in kst:
            fail(f"ticket times not rendered: {kst!r}")
        if "2026-12-31" not in page.url and "d=2026-12-31" not in page.url:
            fail(f"ticket URL not restored: {page.url}")

        page.goto(f"http://127.0.0.1:{PORT}/en/tools/tax-refund/", wait_until="networkidle")
        page.fill("#tr-amount", "120000")
        page.wait_for_timeout(300)
        got = page.inner_text("#tr-refund")
        if "7,000" not in got:
            fail(f"tax refund 120000 -> {got!r}")
        if "Yes" not in page.inner_text("#tr-detail"):
            fail("tax refund instant status not shown")
        vectors = page.evaluate("""() => {
          const r = window.KTK.tax.refundFor;
          return [14999,15000,29999,30000,74999,75000,100000,999999,1000000,6000000].map(r);
        }""")
        want = [0, 1000, 1000, 2000, 3000, 5000, 7000, 68000, 75000, 490900]
        if vectors != want:
            fail(f"JS refund vectors {vectors} != {want}")

        page.goto(f"http://127.0.0.1:{PORT}/en/tools/transit-card/", wait_until="networkidle")
        page.select_option("#ts-days", "3")
        page.fill("#ts-rides", "4")
        page.wait_for_timeout(300)
        c = page.inner_text("#cmp-climate-total")
        t = page.inner_text("#cmp-tmoney-total")
        if "13,000" not in c or "21,600" not in t:
            fail(f"transit 3d/4 rides climate={c!r} tmoney={t!r}")
        verdict = page.inner_text("#ts-verdict")
        if "Climate" not in verdict and "気候" not in verdict:
            fail(f"transit verdict: {verdict!r}")
        tri = page.evaluate("""() => {
          const f = window.KTK.transit;
          return [f(1,2,false,false), f(2,3,false,true), f(7,4,true,false)].map(x => [x.climate, x.tmoney]);
        }""")
        if tri[0] != [8000, 6100]:
            fail(f"transit vector 1d/2/ no card: {tri[0]}")
        if tri[1] != [8000, 9300]:
            fail(f"transit vector 2d/3/ have card: {tri[1]}")
        if tri[2] != [32500, 55900]:
            fail(f"transit vector 7d/4/airport: {tri[2]}")

        page.goto(f"http://127.0.0.1:{PORT}/ja/tools/concert-venues/", wait_until="networkidle")
        page.click("[data-venue=gocheok]")
        page.wait_for_timeout(200)
        panel = page.inner_text("#venue-panel")
        if "高尺" not in panel:
            fail("venue panel did not switch to Gocheok")
        page.click("[data-base=gangnam]")
        page.wait_for_timeout(150)
        if "江南" not in page.inner_text("#venue-panel"):
            fail("venue base did not switch to Gangnam")

        page.goto(f"http://127.0.0.1:{PORT}/zh-cn/tools/diet-card/", wait_until="networkidle")
        page.check("[data-diet=pork]")
        page.click("#dc-show")
        page.wait_for_timeout(200)
        if not page.is_visible("#dc-overlay"):
            fail("diet card overlay did not open")
        card = page.inner_text("#dc-card-list")
        if "돼지고기" not in card:
            fail(f"diet card Korean text missing: {card[:60]!r}")
        page.keyboard.press("Escape")
        page.wait_for_timeout(150)
        if page.is_visible("#dc-overlay"):
            fail("diet card overlay did not close on Escape")

        page.goto(f"http://127.0.0.1:{PORT}/en/tools/airport-transfer/", wait_until="networkidle")
        page.wait_for_timeout(300)
        opts = page.evaluate("window.KTK.airport('T1','myeongdong',2,'15:00')")
        ids = [o["id"] for o in opts["options"]]
        if ids != ["arex", "bus", "taxi"]:
            fail(f"airport options {ids}")
        if opts["options"][0]["fare"] != 6300:
            fail(f"airport AREX fare {opts['options'][0]['fare']}")
        late = page.evaluate("window.KTK.airport('T1','hongdae',2,'23:50')")
        if not late["late"] or not late["options"][0].get("unavailable"):
            fail("airport late-arrival warning not applied")
        page.select_option("#at-airport", "GMP")
        page.wait_for_timeout(200)
        if "Gimpo" not in page.inner_text("#at-out") and "thus" not in page.inner_text("#at-out"):
            fail("Gimpo option not rendered")

        page.goto(f"http://127.0.0.1:{PORT}/en/courses/", wait_until="networkidle")
        total = len(page.query_selector_all("[data-course]"))
        if total < 8:
            fail(f"courses rendered {total}")
        page.click('[data-filter="theme"][data-value="kpop"]')
        page.wait_for_timeout(250)
        visible = page.eval_on_selector_all("[data-course]", "els => els.filter(e => !e.hidden).length")
        if visible != 2:
            fail(f"theme filter kpop -> {visible} visible")
        page.fill("#course-search", "busan")
        page.wait_for_timeout(300)
        visible = page.eval_on_selector_all("[data-course]", "els => els.filter(e => !e.hidden).length")
        if visible != 0:
            fail(f"search+filter should be 0, got {visible}")
        page.click("#course-reset")
        page.fill("#course-search", "Gwangjang")
        page.wait_for_timeout(300)
        visible = page.eval_on_selector_all("[data-course]", "els => els.filter(e => !e.hidden).length")
        if visible != 1:
            fail(f"search Gwangjang -> {visible} visible")
        page.click('[data-course="seoul-food-day"] summary')
        page.wait_for_timeout(200)
        if not page.is_visible('[data-course="seoul-food-day"] .stop-list'):
            fail("course route did not expand")

        page.goto(f"http://127.0.0.1:{PORT}/en/feedback/", wait_until="networkidle")
        page.fill("#fb-message", "Please add a course for a rainy day in Busan.")
        page.fill("#fb-email", "traveler@example.com")
        page.click("#fb-submit")
        page.wait_for_timeout(900)
        fb = page.inner_text("#fb-status")
        if "email" not in fb.lower() and "mail" not in fb.lower():
            fail(f"feedback fallback not shown: {fb!r}")
        href = page.get_attribute("#fb-status a", "href") if page.query_selector("#fb-status a") else ""
        if "mailto:hsangwoo84@gmail.com" not in (href or ""):
            fail(f"feedback mailto missing: {href!r}")
        page.fill("#fb-message", "short")
        page.click("#fb-submit")
        page.wait_for_timeout(200)
        if page.is_visible("#fb-status a"):
            fail("feedback validation did not block short message")

        # PWA pieces
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        manifest = page.get_attribute("link[rel=manifest]", "href")
        if manifest != "/en/manifest.webmanifest":
            fail(f"manifest link {manifest!r}")
        page.wait_for_timeout(800)
        reg = page.evaluate("navigator.serviceWorker.getRegistration().then(r => !!r)")
        if not reg:
            fail("service worker not registered")
        ctx.close()
        browser.close()

    httpd.shutdown()
    print("failures:", len(failures))
    for f in failures:
        print(" -", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
