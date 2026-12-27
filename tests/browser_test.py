#!/usr/bin/env python3
"""Browser verification with Playwright: layout, console, tools, CLS, screenshots."""
from __future__ import annotations

import functools
import http.server
import json
import os
import socketserver
import sys
import threading
import time
import urllib.request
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
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(PUBLIC), **k)

        def do_GET(self):
            if self.path.split("?")[0] == "/api/live-korea":
                try:
                    body = json.dumps(live_payload()).encode("utf-8")
                except Exception as ex:  # noqa: BLE001
                    self.send_error(503, str(ex))
                    return
                self.send_response(200)
                self.send_header("content-type", "application/json; charset=utf-8")
                self.send_header("content-length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            return super().do_GET()

        def log_message(self, *a):
            pass

    socketserver.ThreadingTCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


# The real Pages Function cannot run under a plain static server, so the test
# server answers /api/live-korea the same way it does: three public upstreams,
# the same JSON shape, and the live values of the moment (never fixtures).
_LIVE = {"at": 0.0, "body": None}
LIVE_CITIES = [("seoul", 37.5665, 126.9780), ("busan", 35.1796, 129.0756),
               ("jeju", 33.4996, 126.5312), ("incheon", 37.4563, 126.7052)]


def _get_json(url: str) -> dict | list:
    req = urllib.request.Request(url, headers={"User-Agent": "K-TripKit-test/1.0", "accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def live_payload() -> dict:
    if _LIVE["body"] and time.time() - _LIVE["at"] < 900:
        return _LIVE["body"]
    lat = ",".join(str(c[1]) for c in LIVE_CITIES)
    lon = ",".join(str(c[2]) for c in LIVE_CITIES)
    fx = _get_json("https://open.er-api.com/v6/latest/KRW")
    wx = _get_json("https://api.open-meteo.com/v1/forecast?latitude=" + lat + "&longitude=" + lon +
                   "&current=temperature_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m"
                   "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max"
                   "&timezone=Asia%2FSeoul&forecast_days=1")
    air = _get_json("https://air-quality-api.open-meteo.com/v1/air-quality?latitude=" + lat +
                    "&longitude=" + lon + "&current=pm2_5,pm10&timezone=Asia%2FSeoul")
    cities = []
    for i, (cid, _, _) in enumerate(LIVE_CITIES):
        w = (wx[i] if isinstance(wx, list) else wx) or {}
        a = (air[i] if isinstance(air, list) else air) or {}
        cur, day, aq = w.get("current", {}), w.get("daily", {}), a.get("current", {})
        cities.append({
            "id": cid, "temp": cur.get("temperature_2m"), "feels": cur.get("apparent_temperature"),
            "precip": cur.get("precipitation"), "code": cur.get("weather_code"), "wind": cur.get("wind_speed_10m"),
            "tmax": (day.get("temperature_2m_max") or [None])[0],
            "tmin": (day.get("temperature_2m_min") or [None])[0],
            "pop": (day.get("precipitation_probability_max") or [None])[0],
            "pm25": aq.get("pm2_5"), "pm10": aq.get("pm10"),
            "obs": cur.get("time"), "airObs": aq.get("time"),
        })
    body = {
        "ok": True, "generated": "test",
        "fx": {"base": "KRW", "rates": fx["rates"], "updated": fx.get("time_last_update_utc"),
               "source": "https://open.er-api.com/v6/latest/KRW"},
        "cities": cities,
    }
    _LIVE["body"] = body
    _LIVE["at"] = time.time()
    return body


CLS_INIT = """
window.__cls = 0;
new PerformanceObserver((list) => {
  for (const e of list.getEntries()) { if (!e.hadRecentInput) window.__cls += e.value; }
}).observe({type: 'layout-shift', buffered: true});
"""

# The page's own beforeinstallprompt never fires in a test browser (no real
# install flow), so hand it the same event shape Chrome sends: prompt() and a
# resolving userChoice. Each dispatch records whether prompt() was called.
FAKE_PROMPT = """(outcome) => {
  window.__prompts = window.__prompts || [];
  const rec = {outcome: outcome, called: 0};
  const ev = new Event('beforeinstallprompt');
  ev.prompt = () => { rec.called++; };
  ev.userChoice = Promise.resolve({outcome: outcome});
  window.__prompts.push(rec);
  window.dispatchEvent(ev);
  return window.__prompts.length;
}"""

GA_EVENTS = """() => (window.dataLayer || [])
  .filter(a => a[0] === 'event')
  .map(a => ({name: a[1], params: a[2] || {}}))"""

SHORTCUT_EVENTS = ("() => window.__sc || []")

TRACK_CTX = """window.__sc = [];
document.addEventListener('ktk:shortcut', e => window.__sc.push(e.detail));"""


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


def published_posts() -> list[dict]:
    """Posts the hub renders: same publish-date and sort rule as tools/blog.py."""
    day = os.environ.get("KTRIPKIT_BUILD_DATE") or time.strftime("%Y-%m-%d")
    posts = []
    for path in sorted((ROOT / "src" / "data" / "blog").glob("*.json")):
        post = json.loads(path.read_text(encoding="utf-8"))
        if post["publish"] <= day:
            posts.append(post)
    posts.sort(key=lambda p: (p["publish"], p.get("order", 0)), reverse=True)
    return posts


def main() -> int:
    httpd = serve()
    DOWN.mkdir(parents=True, exist_ok=True)
    posts = published_posts()
    featured = next((p for p in posts if p.get("featured")), posts[0])
    grid = len(posts) - 1
    money_grid = len([p for p in posts if p["slug"] != featured["slug"] and p["category"] == "money"])
    kpop_grid = len([p for p in posts if p["slug"] != featured["slug"] and p["category"] == "kpop"])
    pages = ["/", "/en/", "/ja/", "/zh-tw/", "/zh-cn/", "/ko/",
             "/en/tools/", "/en/tools/ticketing-clock/", "/ja/tools/concert-venues/",
             "/zh-tw/tools/diet-card/", "/zh-cn/tools/tax-refund/", "/en/tools/transit-card/",
             "/en/tools/airport-transfer/", "/ja/tools/airport-transfer/", "/en/tools/taxi-card/",
             "/ko/tools/taxi-card/", "/en/tools/live-korea/", "/zh-tw/tools/live-korea/", "/en/courses/",
             "/en/tools/emergency/", "/ko/tools/emergency/",
             "/en/tools/korean-numbers/", "/ko/tools/korean-numbers/",
             "/ja/tools/korean-numbers/", "/zh-tw/tools/korean-numbers/",
             "/zh-cn/tools/korean-numbers/",
             "/zh-tw/courses/", "/en/guides/", "/en/guides/seoul-kpop-concert-survival/",
             "/en/kpop/", "/ja/kpop/", "/zh-tw/kpop/", "/zh-cn/kpop/", "/ko/kpop/",
             "/ja/guides/climate-card-vs-tmoney/", "/zh-cn/guides/google-maps-korea/",
             "/zh-tw/guides/olive-young-tax-refund/", "/en/guides/money-payments-korea/",
             "/ja/guides/korea-essentials-1330/", "/ko/tools/tax-refund/", "/ko/courses/",
             "/ko/guides/korea-essentials-1330/", "/en/feedback/", "/ja/feedback/",
             "/zh-tw/feedback/", "/zh-cn/feedback/", "/ko/feedback/", "/en/about/", "/en/privacy/",
             "/en/blog/", "/ko/blog/", "/ja/blog/", "/zh-tw/blog/", "/zh-cn/blog/",
             "/en/blog/incheon-airport-to-seoul-late-night-2026/",
             "/ko/blog/incheon-airport-to-seoul-late-night-2026/",
             "/ja/blog/olive-young-tax-refund-instant-vs-airport-2026/",
             "/zh-tw/blog/kspo-dome-gocheok-last-train-after-concert-2026/",
             "/zh-cn/blog/korea-daily-budget-cafe-convenience-taxi-2026/",
             "/en/blog/gimpo-airport-to-seoul-arrival-guide-2026/",
             "/ko/blog/gimpo-airport-to-seoul-arrival-guide-2026/",
             "/ja/blog/climate-card-1-3-7-day-breakeven-2026/",
             "/zh-tw/blog/myeongdong-vs-hongdae-where-to-stay-2026/",
             "/zh-cn/blog/jamsil-indoor-stadium-concert-guide-2026/",
             "/ko/blog/jamsil-indoor-stadium-concert-guide-2026/",
             "/en/blog/korea-t-money-card-where-to-buy-2026/",
             "/ko/blog/korea-t-money-card-where-to-buy-2026/",
             "/en/blog/korea-tax-refund-gimpo-vs-incheon-2026/",
             "/ja/blog/korea-tax-refund-gimpo-vs-incheon-2026/",
             "/en/blog/inspire-arena-incheon-concert-transfer-2026/",
             "/zh-tw/blog/inspire-arena-incheon-concert-transfer-2026/",
             "/en/blog/seoul-cafe-study-spots-seongsu-2026/",
             "/zh-cn/blog/seoul-cafe-study-spots-seongsu-2026/",
             "/en/blog/seoul-palace-village-walking-route-2026/",
             "/ko/blog/seoul-palace-village-walking-route-2026/",
             "/ja/blog/seoul-world-cup-stadium-concert-2026/",
             "/zh-tw/blog/seoul-world-cup-stadium-concert-2026/",
             "/en/blog/seoul-taxi-app-foreign-card-2026/",
             "/ko/blog/seoul-taxi-app-foreign-card-2026/",
             "/zh-cn/blog/korea-allergy-card-restaurant-2026/",
             "/en/blog/korea-allergy-card-restaurant-2026/",
             "/en/blog/seoul-airport-bus-6015-vs-arex-2026/",
             "/ko/blog/seoul-airport-bus-6015-vs-arex-2026/",
             "/ja/blog/korea-kpop-ticket-drop-kst-2026/",
             "/zh-tw/blog/korea-kpop-ticket-drop-kst-2026/",
             "/en/blog/korea-cash-vs-card-2026/",
             "/zh-cn/blog/korea-cash-vs-card-2026/",
             "/en/blog/seoul-rainy-day-indoor-route-2026/",
             "/ko/blog/seoul-rainy-day-indoor-route-2026/",
             "/en/blog/korea-pharmacy-open-late-night-2026/",
             "/ko/blog/korea-pharmacy-open-late-night-2026/",
             "/ja/blog/busan-jeju-incheon-taxi-fare-2026/",
             "/zh-tw/blog/busan-jeju-incheon-taxi-fare-2026/",
             "/en/blog/korea-tax-refund-brackets-thresholds-2026/",
             "/zh-cn/blog/korea-tax-refund-brackets-thresholds-2026/",
             "/en/blog/seoul-evening-route-hongdae-mangwon-hangang-2026/",
             "/ko/blog/seoul-evening-route-hongdae-mangwon-hangang-2026/",
             "/en/blog/incheon-airport-to-seoul-station-2026/",
             "/ko/blog/incheon-airport-to-seoul-station-2026/",
             "/ja/blog/gocheok-dome-baseball-concert-day-2026/",
             "/zh-tw/blog/gocheok-dome-baseball-concert-day-2026/",
             "/en/blog/korea-vegan-restaurant-card-phrases-2026/",
             "/zh-cn/blog/korea-vegan-restaurant-card-phrases-2026/",
             "/en/blog/seoul-4-day-first-itinerary-2026/",
             "/ko/blog/seoul-4-day-first-itinerary-2026/",
             "/en/blog/seoul-airport-arrival-first-hour-2026/",
             "/ko/blog/seoul-airport-arrival-first-hour-2026/",
             "/ja/blog/korea-tax-refund-deadline-airport-order-2026/",
             "/zh-tw/blog/korea-tax-refund-deadline-airport-order-2026/",
             "/en/blog/seoul-concert-night-to-airport-2026/",
             "/ko/blog/seoul-concert-night-to-airport-2026/",
             "/en/blog/seoul-subway-transfer-rules-2026/",
             "/ja/blog/seoul-subway-transfer-rules-2026/",
             "/en/blog/korea-instant-refund-store-list-2026/",
             "/zh-tw/blog/korea-instant-refund-store-list-2026/",
             "/en/blog/seoul-shopping-day-myeongdong-dongdaemun-2026/",
             "/ko/blog/seoul-shopping-day-myeongdong-dongdaemun-2026/",
             "/es/blog/climate-card-1-3-7-day-breakeven-2026/",
             "/id/blog/climate-card-1-3-7-day-breakeven-2026/",
             "/es/blog/korea-tax-refund-gimpo-vs-incheon-2026/",
             "/id/blog/korea-tax-refund-gimpo-vs-incheon-2026/",
             "/es/blog/jamsil-indoor-stadium-concert-guide-2026/",
             "/id/blog/jamsil-indoor-stadium-concert-guide-2026/",
             "/en/blog/korea-tipping-service-charge-vat-2026/",
             "/ko/blog/korea-tipping-service-charge-vat-2026/",
             "/ja/blog/korea-tipping-service-charge-vat-2026/",
             "/zh-tw/blog/korea-tipping-service-charge-vat-2026/",
             "/zh-cn/blog/korea-tipping-service-charge-vat-2026/",
             "/es/blog/korea-tipping-service-charge-vat-2026/",
             "/id/blog/korea-tipping-service-charge-vat-2026/",
             "/en/blog/seoul-concert-locker-bag-guide-2026/",
             "/ko/blog/seoul-concert-locker-bag-guide-2026/",
             "/ja/blog/seoul-concert-locker-bag-guide-2026/",
             "/zh-tw/blog/seoul-concert-locker-bag-guide-2026/",
             "/zh-cn/blog/seoul-concert-locker-bag-guide-2026/",
             "/es/blog/seoul-concert-locker-bag-guide-2026/",
             "/id/blog/seoul-concert-locker-bag-guide-2026/",
             "/en/blog/incheon-airport-t1-vs-t2-2026/",
             "/ko/blog/incheon-airport-t1-vs-t2-2026/",
             "/ja/blog/incheon-airport-t1-vs-t2-2026/",
             "/zh-tw/blog/incheon-airport-t1-vs-t2-2026/",
             "/zh-cn/blog/incheon-airport-t1-vs-t2-2026/",
             "/es/blog/incheon-airport-t1-vs-t2-2026/",
             "/id/blog/incheon-airport-t1-vs-t2-2026/",
             "/es/blog/incheon-airport-to-seoul-late-night-2026/",
             "/id/blog/incheon-airport-to-seoul-late-night-2026/",
             "/en/blog/korea-transit-card-for-kids-2026/",
             "/ko/blog/korea-transit-card-for-kids-2026/",
             "/ja/blog/korea-transit-card-for-kids-2026/",
             "/zh-tw/blog/korea-transit-card-for-kids-2026/",
             "/zh-cn/blog/korea-transit-card-for-kids-2026/",
             "/es/blog/korea-transit-card-for-kids-2026/",
             "/id/blog/korea-transit-card-for-kids-2026/",
             "/en/blog/korea-tax-refund-excluded-items-2026/",
             "/ko/blog/korea-tax-refund-excluded-items-2026/",
             "/ja/blog/korea-tax-refund-excluded-items-2026/",
             "/zh-tw/blog/korea-tax-refund-excluded-items-2026/",
             "/zh-cn/blog/korea-tax-refund-excluded-items-2026/",
             "/es/blog/korea-tax-refund-excluded-items-2026/",
             "/id/blog/korea-tax-refund-excluded-items-2026/",
             "/en/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/ko/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/ja/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/zh-tw/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/zh-cn/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/es/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/id/blog/seoul-food-day-gwangjang-noryangjin-2026/",
             "/en/blog/seoul-kpop-day-route-2026/",
             "/ko/blog/seoul-kpop-day-route-2026/",
             "/ja/blog/seoul-kpop-day-route-2026/",
             "/zh-tw/blog/seoul-kpop-day-route-2026/",
             "/zh-cn/blog/seoul-kpop-day-route-2026/",
             "/es/blog/seoul-kpop-day-route-2026/",
             "/id/blog/seoul-kpop-day-route-2026/",
             "/en/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/ko/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/ja/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/zh-tw/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/zh-cn/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/es/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/id/blog/busan-two-day-itinerary-gamcheon-haeundae-2026/",
             "/en/blog/korean-won-numbers-pronunciation-2026/",
             "/ko/blog/korean-won-numbers-pronunciation-2026/",
             "/ja/blog/korean-won-numbers-pronunciation-2026/",
             "/zh-tw/blog/korean-won-numbers-pronunciation-2026/",
             "/zh-cn/blog/korean-won-numbers-pronunciation-2026/",
             "/es/blog/korean-won-numbers-pronunciation-2026/",
             "/id/blog/korean-won-numbers-pronunciation-2026/",
             "/es/blog/gimpo-airport-to-seoul-arrival-guide-2026/",
             "/id/blog/gimpo-airport-to-seoul-arrival-guide-2026/",
             "/en/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/ko/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/ja/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/zh-tw/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/zh-cn/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/es/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/id/blog/jeju-three-day-itinerary-hamdeok-seongsan-2026/",
             "/en/blog/seoul-to-incheon-airport-departure-2026/",
             "/ko/blog/seoul-to-incheon-airport-departure-2026/",
             "/ja/blog/seoul-to-incheon-airport-departure-2026/",
             "/zh-tw/blog/seoul-to-incheon-airport-departure-2026/",
             "/zh-cn/blog/seoul-to-incheon-airport-departure-2026/",
             "/es/blog/seoul-to-incheon-airport-departure-2026/",
             "/id/blog/seoul-to-incheon-airport-departure-2026/",
             "/en/blog/korea-trip-savings-price-rules-2026/",
             "/ko/blog/korea-trip-savings-price-rules-2026/",
             "/ja/blog/korea-trip-savings-price-rules-2026/",
             "/zh-tw/blog/korea-trip-savings-price-rules-2026/",
             "/zh-cn/blog/korea-trip-savings-price-rules-2026/",
             "/es/blog/korea-trip-savings-price-rules-2026/",
             "/id/blog/korea-trip-savings-price-rules-2026/",
             "/es/blog/korea-tax-refund-brackets-thresholds-2026/",
             "/id/blog/korea-tax-refund-brackets-thresholds-2026/",
             "/es/blog/seoul-4-day-first-itinerary-2026/",
             "/id/blog/seoul-4-day-first-itinerary-2026/",
             "/en/blog/seoul-station-city-airport-terminal-2026/",
             "/ko/blog/seoul-station-city-airport-terminal-2026/",
             "/ja/blog/seoul-station-city-airport-terminal-2026/",
             "/zh-tw/blog/seoul-station-city-airport-terminal-2026/",
             "/zh-cn/blog/seoul-station-city-airport-terminal-2026/",
             "/es/blog/seoul-station-city-airport-terminal-2026/",
             "/id/blog/seoul-station-city-airport-terminal-2026/",
             "/en/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/ko/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/ja/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/zh-tw/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/zh-cn/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/es/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/id/blog/gyeongju-day-trip-seoul-ktx-2026/",
             "/en/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/ko/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/ja/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/zh-tw/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/zh-cn/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/es/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/id/blog/seoul-kpop-year-end-calendar-2026-2027/",
             "/en/blog/korea-duty-free-customs-allowance-2026/",
             "/ko/blog/korea-duty-free-customs-allowance-2026/",
             "/ja/blog/korea-duty-free-customs-allowance-2026/",
             "/zh-tw/blog/korea-duty-free-customs-allowance-2026/",
             "/zh-cn/blog/korea-duty-free-customs-allowance-2026/",
             "/es/blog/korea-duty-free-customs-allowance-2026/",
             "/id/blog/korea-duty-free-customs-allowance-2026/",
             "/en/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/ko/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/ja/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/zh-tw/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/zh-cn/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/es/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/id/blog/korea-kpop-ticket-booking-nol-world-2026/",
             "/en/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/ko/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/ja/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/zh-tw/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/zh-cn/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/es/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/id/blog/incheon-airport-taxi-to-seoul-by-area-2026/",
             "/en/blog/seoul-palaces-winter-hours-fees-2026/",
             "/ko/blog/seoul-palaces-winter-hours-fees-2026/",
             "/ja/blog/seoul-palaces-winter-hours-fees-2026/",
             "/zh-tw/blog/seoul-palaces-winter-hours-fees-2026/",
             "/zh-cn/blog/seoul-palaces-winter-hours-fees-2026/",
             "/es/blog/seoul-palaces-winter-hours-fees-2026/",
             "/id/blog/seoul-palaces-winter-hours-fees-2026/",
             "/en/blog/seoul-concert-venues-capacity-station-2026/",
             "/ko/blog/seoul-concert-venues-capacity-station-2026/",
             "/ja/blog/seoul-concert-venues-capacity-station-2026/",
             "/zh-tw/blog/seoul-concert-venues-capacity-station-2026/",
             "/zh-cn/blog/seoul-concert-venues-capacity-station-2026/",
             "/es/blog/seoul-concert-venues-capacity-station-2026/",
             "/id/blog/seoul-concert-venues-capacity-station-2026/",
             "/en/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/ko/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/ja/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/zh-tw/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/zh-cn/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/es/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/id/blog/seoul-to-incheon-airport-night-bus-2026/",
             "/en/blog/seoul-meal-prices-8-dishes-2026/",
             "/ko/blog/seoul-meal-prices-8-dishes-2026/",
             "/ja/blog/seoul-meal-prices-8-dishes-2026/",
             "/zh-tw/blog/seoul-meal-prices-8-dishes-2026/",
             "/zh-cn/blog/seoul-meal-prices-8-dishes-2026/",
             "/es/blog/seoul-meal-prices-8-dishes-2026/",
             "/id/blog/seoul-meal-prices-8-dishes-2026/",
             "/es/blog/korea-t-money-card-where-to-buy-2026/",
             "/id/blog/korea-t-money-card-where-to-buy-2026/",
             "/es/blog/olive-young-tax-refund-instant-vs-airport-2026/",
             "/id/blog/olive-young-tax-refund-instant-vs-airport-2026/",
             "/es/blog/seoul-airport-bus-6015-vs-arex-2026/",
             "/id/blog/seoul-airport-bus-6015-vs-arex-2026/",
             "/es/blog/korea-allergy-card-restaurant-2026/",
             "/id/blog/korea-allergy-card-restaurant-2026/",
             "/es/blog/kspo-dome-gocheok-last-train-after-concert-2026/",
             "/id/blog/kspo-dome-gocheok-last-train-after-concert-2026/",
             "/es/blog/inspire-arena-incheon-concert-transfer-2026/",
             "/id/blog/inspire-arena-incheon-concert-transfer-2026/",
             "/es/blog/myeongdong-vs-hongdae-where-to-stay-2026/",
             "/id/blog/myeongdong-vs-hongdae-where-to-stay-2026/",
             "/es/blog/korea-daily-budget-cafe-convenience-taxi-2026/",
             "/id/blog/korea-daily-budget-cafe-convenience-taxi-2026/",
             "/es/blog/seoul-evening-route-hongdae-mangwon-hangang-2026/",
             "/id/blog/seoul-evening-route-hongdae-mangwon-hangang-2026/",
             "/es/blog/seoul-taxi-app-foreign-card-2026/",
             "/id/blog/seoul-taxi-app-foreign-card-2026/",
             "/es/blog/korea-cash-vs-card-2026/",
             "/id/blog/korea-cash-vs-card-2026/",
             "/es/blog/gocheok-dome-baseball-concert-day-2026/",
             "/id/blog/gocheok-dome-baseball-concert-day-2026/",
             "/es/blog/busan-jeju-incheon-taxi-fare-2026/",
             "/id/blog/busan-jeju-incheon-taxi-fare-2026/",
             "/es/blog/incheon-airport-to-seoul-station-2026/",
             "/id/blog/incheon-airport-to-seoul-station-2026/",
             "/es/blog/seoul-cafe-study-spots-seongsu-2026/",
             "/id/blog/seoul-cafe-study-spots-seongsu-2026/",
             "/es/blog/seoul-palace-village-walking-route-2026/",
             "/id/blog/seoul-palace-village-walking-route-2026/",
             "/es/blog/seoul-rainy-day-indoor-route-2026/",
             "/id/blog/seoul-rainy-day-indoor-route-2026/",
             "/es/blog/seoul-world-cup-stadium-concert-2026/",
             "/id/blog/seoul-world-cup-stadium-concert-2026/",
             "/en/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/ko/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/ja/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/zh-tw/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/zh-cn/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/es/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/id/blog/ktx-suseo-korail-pass-after-srt-merger-2026/",
             "/en/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/ko/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/ja/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/zh-tw/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/zh-cn/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/es/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/id/blog/korea-k-eta-exemption-2027-e-arrival-card/",
             "/en/search/", "/es/search/", "/id/search/", "/ja/search/",
             "/zh-tw/search/", "/zh-cn/search/", "/ko/search/",
             "/en/blog/korea-medical-cosmetic-vat-refund-ended-2026/",
             "/es/blog/korea-medical-cosmetic-vat-refund-ended-2026/",
             "/id/blog/korea-medical-cosmetic-vat-refund-ended-2026/",
             "/ja/blog/korea-medical-cosmetic-vat-refund-ended-2026/",
             "/zh-tw/blog/korea-medical-cosmetic-vat-refund-ended-2026/",
             "/zh-cn/blog/korea-medical-cosmetic-vat-refund-ended-2026/",
             "/ko/blog/korea-medical-cosmetic-vat-refund-ended-2026/"]
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        # A full 217-page pass twice over (1280 and 390) outlives one shell call,
        # so KTK_TEST_SLICE=1/2 or 2/2 walks one half of the page list per run.
        # The functional section below runs either way.
        slice_env = os.environ.get("KTK_TEST_SLICE", "")
        if "/" in slice_env:
            idx, total = (int(x) for x in slice_env.split("/", 1))
            size = -(-len(pages) // total)
            pages = pages[(idx - 1) * size: idx * size]
            print(f"page slice {idx}/{total}: {len(pages)} pages")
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

        # ---------- home-screen shortcut, fallback half: a browser with no
        # install prompt (Samsung Internet here, iOS Safari, in-app browsers)
        # keeps the 5-device 2-step guide sheet (reported bug).
        SAM_UA = ("Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) "
                  "SamsungBrowser/23.0 Chrome/116.0.0.0 Mobile Safari/537.36")
        sam = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, user_agent=SAM_UA, locale="ko-KR")
        page = sam.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.wait_for_timeout(5200)
        if not page.is_visible("#pwa-banner"):
            fail("shortcut banner did not appear on Samsung Internet")
        else:
            label = page.inner_text("#pwa-banner-install")
            if label.strip() != "방법 보기":
                fail(f"banner action label {label!r} (want 방법 보기 without a prompt)")
            if "버튼을 누르면" in page.inner_text("#pwa-banner-body"):
                fail("one-tap body copy shown although no install prompt exists")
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
            page.wait_for_timeout(1200)
            page.screenshot(path=str(DOWN / "ktripkit-shortcut-banner-mobile.png"))

            # the fallback tap is reported to GA4 with its placement
            sc = page.evaluate(SHORTCUT_EVENTS)
            if [(d.get("placement"), d.get("mode")) for d in sc] != [("banner", "sheet")]:
                fail(f"fallback banner tap {sc}")
            ga = [e for e in page.evaluate(GA_EVENTS) if e["name"] == "shortcut_save_click"]
            if [(e["params"].get("placement"), e["params"].get("method")) for e in ga] != [("banner", "sheet")]:
                fail(f"GA shortcut_save_click events {ga}")

        # ---------- tablet: the header hamburger stays for the 769-900 px band
        tab = browser.new_context(viewport={"width": 820, "height": 1180}, locale="ko-KR")
        page = tab.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        if page.is_visible(".tabbar"):
            fail("tab bar shown on a tablet, where the header menu takes over")
        page.click("#nav-toggle")
        page.wait_for_timeout(250)
        if not page.is_visible("#mnav"):
            fail("mobile menu did not open")
        links = page.eval_on_selector_all("#mnav a", "e => e.filter(a => a.getBoundingClientRect().height > 0).length")
        if links != 7:
            fail(f"mobile menu links {links}")
        if page.eval_on_selector_all("#mnav a[href='/ko/kpop/']", "e => e.length") != 1:
            fail("mobile menu is missing the K-POP hub link")
        page.click("#mnav a[href='/ko/guides/']")
        page.wait_for_load_state("networkidle")
        if "/ko/guides/" not in page.url:
            fail(f"mobile menu navigation -> {page.url}")

        # the menu's add button is the third way into the same fallback guide
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.wait_for_timeout(300)
        page.click("#nav-toggle")
        page.wait_for_timeout(200)
        page.click("#mnav-add")
        page.wait_for_timeout(350)
        if not page.is_visible("#add-sheet"):
            fail("menu shortcut button did not open the guide without a prompt")
        if page.is_visible("#mnav"):
            fail("mobile menu stayed open behind the guide")
        page.click("#add-close")
        sc = page.evaluate(SHORTCUT_EVENTS)
        if [(d.get("placement"), d.get("mode")) for d in sc] != [("menu", "sheet")]:
            fail(f"fallback menu tap {sc}")
        ga = [e for e in page.evaluate(GA_EVENTS) if e["name"] == "shortcut_save_click"]
        if [(e["params"].get("placement"), e["params"].get("method")) for e in ga] != [("menu", "sheet")]:
            fail(f"GA fallback menu shortcut_save_click {ga}")
        tab.close()

        # ---------- phone: bottom tab bar, active tab, more sheet
        ph = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                 is_mobile=True, has_touch=True, locale="ko-KR")
        page = ph.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.wait_for_timeout(400)
        if not page.is_visible(".tabbar"):
            fail("bottom tab bar not visible on a phone")
        labels = page.eval_on_selector_all(".tabbar .tab-label", "e => e.map(x => x.textContent.trim())")
        if labels != ["홈", "도구", "코스", "가이드", "더보기"]:
            fail(f"tab labels {labels}")
        if page.get_attribute(".tabbar a[aria-current=page]", "href") != "/ko/":
            fail("home tab is not the current tab on the home page")
        if page.is_visible("#nav-toggle"):
            fail("header hamburger still shown on a phone with the tab bar")
        overlap = page.evaluate("""() => {
          window.scrollTo(0, document.documentElement.scrollHeight);
          const bar = document.querySelector('.tabbar').getBoundingClientRect();
          const foot = document.querySelector('.foot-base').getBoundingClientRect();
          return {gap: bar.top - foot.bottom, pad: parseFloat(getComputedStyle(document.body).paddingBottom), bar: bar.height};
        }""")
        if overlap["gap"] < 0:
            fail(f"footer runs under the tab bar: {overlap}")
        if overlap["pad"] < overlap["bar"] - 1:
            fail(f"body padding {overlap['pad']} < tab bar height {overlap['bar']:.1f}")

        page.click(".tabbar a[href='/ko/tools/']")
        page.wait_for_load_state("networkidle")
        if "/ko/tools/" not in page.url:
            fail(f"tools tab navigation -> {page.url}")
        if page.get_attribute(".tabbar a[aria-current=page]", "href") != "/ko/tools/":
            fail("tools tab is not current on /ko/tools/")
        page.goto(f"http://127.0.0.1:{PORT}/ko/guides/korea-essentials-1330/", wait_until="networkidle")
        if page.get_attribute(".tabbar a[aria-current=page]", "href") != "/ko/guides/":
            fail("guides tab is not current inside a guide")
        page.goto(f"http://127.0.0.1:{PORT}/ko/about/", wait_until="networkidle")
        if not page.eval_on_selector("#more-tab", "e => e.classList.contains('is-cur')"):
            fail("more tab is not marked current on /ko/about/")

        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.click("#more-tab")
        page.wait_for_timeout(300)
        if not page.is_visible("#more-sheet"):
            fail("more sheet did not open")
        if page.get_attribute("#more-tab", "aria-expanded") != "true":
            fail("more tab aria-expanded not true while the sheet is open")
        rows = page.eval_on_selector_all("#more-sheet .more-row", "e => e.length")
        if rows != 6:
            fail(f"more sheet rows {rows} (want emergency, blog, shortcut, feedback, about, privacy)")
        # emergency sits first in the sheet, the blog row is the highlighted one
        first_row = page.eval_on_selector_all("#more-sheet .more-row", "e => e[0].getAttribute('href')")
        if not str(first_row).endswith("/tools/emergency/"):
            fail(f"more sheet first row {first_row} (want the emergency tool)")
        blog_row = page.eval_on_selector_all("#more-sheet .more-row", "e => e[1].getAttribute('href')")
        if not str(blog_row).endswith("/blog/"):
            fail(f"more sheet second row {blog_row} (want the blog)")
        if page.eval_on_selector_all("#more-sheet .more-langs a", "e => e.length") != 7:
            fail("more sheet language links missing")
        page.keyboard.press("Escape")
        page.wait_for_timeout(250)
        if page.is_visible("#more-sheet"):
            fail("Escape did not close the more sheet")
        page.click("#more-tab")
        page.wait_for_timeout(250)
        page.click("#more-sheet .more-langs a[href='/ja/']")
        page.wait_for_load_state("networkidle")
        if "/ja/" not in page.url:
            fail(f"language switch from the more sheet -> {page.url}")

        # the sheet's shortcut row is the same hybrid path as the other two
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.click("#more-tab")
        page.wait_for_timeout(250)
        page.click("#more-install")
        page.wait_for_timeout(350)
        if not page.is_visible("#add-sheet"):
            fail("more sheet install row did not open the device guide without a prompt")
        if page.is_visible("#more-sheet"):
            fail("more sheet stayed open behind the device guide")
        page.click("#add-close")
        sc = page.evaluate(SHORTCUT_EVENTS)
        if [(d.get("placement"), d.get("mode")) for d in sc] != [("more", "sheet")]:
            fail(f"more sheet shortcut tap {sc}")
        ph.close()

        # a desktop browser without a prompt: the header button is the entry and
        # it opens the same guide
        dk = browser.new_context(viewport={"width": 1280, "height": 900}, locale="en-US")
        page = dk.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.wait_for_timeout(5200)
        if not page.is_visible("#pwa-install-btn"):
            fail("header shortcut button did not appear on desktop")
        if page.inner_text("#pwa-banner-install").strip() != "Show me how":
            fail(f"desktop banner label {page.inner_text('#pwa-banner-install')!r}")
        page.click("#pwa-install-btn")
        page.wait_for_timeout(350)
        if not page.is_visible("#add-sheet"):
            fail("header shortcut button did not open the guide without a prompt")
        if page.get_attribute("#add-tabs [data-device=desktop]", "aria-selected") != "true":
            fail("computer tab not preselected on a desktop UA")
        page.click("#add-close")
        page.wait_for_timeout(200)
        sc = page.evaluate(SHORTCUT_EVENTS)
        if [(d.get("placement"), d.get("mode")) for d in sc] != [("head", "sheet")]:
            fail(f"desktop fallback tap {sc}")
        dk.close()

        # ---------- home-screen shortcut, one-tap half, phone: when the browser
        # offers beforeinstallprompt, a shortcut tap opens that prompt at once
        CHROME_UA = ("Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) "
                     "Chrome/126.0.0.0 Mobile Safari/537.36")
        one = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, user_agent=CHROME_UA, locale="ko-KR")
        page = one.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.evaluate(FAKE_PROMPT, "dismissed")
        page.wait_for_timeout(5200)
        if not page.is_visible("#pwa-banner"):
            fail("banner did not appear although the browser offers a prompt")
        if page.inner_text("#pwa-banner-install").strip() != "홈 화면에 추가":
            fail(f"one-tap banner label {page.inner_text('#pwa-banner-install')!r}")
        if "버튼을 누르면" not in page.inner_text("#pwa-banner-body"):
            fail(f"one-tap banner copy {page.inner_text('#pwa-banner-body')!r}")
        page.click("#pwa-banner-install")
        page.wait_for_timeout(500)
        if page.evaluate("window.__prompts.map(p => p.called)") != [1]:
            fail(f"banner tap did not call prompt(): {page.evaluate('window.__prompts.map(p => p.called)')}")
        if page.is_visible("#add-sheet"):
            fail("banner tap opened the guide although a prompt existed")
        if page.is_visible("#pwa-banner"):
            fail("banner stayed after its prompt was shown")
        page.screenshot(path=str(DOWN / "ktripkit-shortcut-prompt-banner.png"))

        # menu button on a tablet: same one tap, and the prompt is used only once
        one_tab = browser.new_context(viewport={"width": 820, "height": 1180}, user_agent=CHROME_UA,
                                      locale="ko-KR")
        page = one_tab.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/ko/", wait_until="networkidle")
        page.evaluate(FAKE_PROMPT, "accepted")
        page.click("#nav-toggle")
        page.wait_for_timeout(200)
        page.click("#mnav-add")
        page.wait_for_timeout(500)
        if page.evaluate("window.__prompts.map(p => p.called)") != [1]:
            fail(f"menu tap did not call prompt(): {page.evaluate('window.__prompts.map(p => p.called)')}")
        if page.is_visible("#add-sheet"):
            fail("menu tap opened the guide although a prompt existed")
        if page.is_visible("#mnav"):
            fail("mobile menu stayed open after tapping its add button")
        sc = page.evaluate(SHORTCUT_EVENTS)
        if [(d.get("placement"), d.get("mode")) for d in sc] != [("menu", "prompt")]:
            fail(f"one-tap menu tap {sc}")
        ga = [e for e in page.evaluate(GA_EVENTS) if e["name"] == "shortcut_save_click"]
        if [(e["params"].get("placement"), e["params"].get("method")) for e in ga] != [("menu", "prompt")]:
            fail(f"GA one-tap shortcut_save_click events {ga}")
        one_tab.close()
        one.close()

        # ---------- one-tap half, desktop: the header button goes straight to the
        # prompt and retires once the install is accepted
        one_dk = browser.new_context(viewport={"width": 1280, "height": 900}, user_agent=CHROME_UA,
                                     locale="en-US")
        page = one_dk.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.evaluate(FAKE_PROMPT, "accepted")
        page.wait_for_timeout(5200)
        if not page.is_visible("#pwa-install-btn"):
            fail("header shortcut button did not appear although a prompt exists")
        if page.inner_text("#pwa-banner-install").strip() != "Add to home screen":
            fail(f"desktop one-tap banner label {page.inner_text('#pwa-banner-install')!r}")
        page.click("#pwa-install-btn")
        page.wait_for_timeout(500)
        if page.evaluate("window.__prompts.map(p => p.called)") != [1]:
            fail(f"desktop header tap did not call prompt(): {page.evaluate('window.__prompts.map(p => p.called)')}")
        if page.is_visible("#add-sheet"):
            fail("desktop header tap opened the guide although a prompt existed")
        if page.is_visible("#pwa-install-btn") or page.is_visible("#pwa-banner"):
            fail("shortcut buttons stayed after the install was accepted")
        one_dk.close()

        # ---------- iOS Safari never gets the prompt: a stray event is not
        # trusted and the guide opens instead
        IOS_UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 "
                  "(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1")
        ios = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, user_agent=IOS_UA, locale="en-US")
        page = ios.new_page()
        page.add_init_script(TRACK_CTX)
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.evaluate(FAKE_PROMPT, "accepted")
        page.wait_for_timeout(5200)
        if page.inner_text("#pwa-banner-install").strip() != "Show me how":
            fail(f"iOS banner label {page.inner_text('#pwa-banner-install')!r} (want Show me how)")
        page.click("#pwa-banner-install")
        page.wait_for_timeout(400)
        if not page.is_visible("#add-sheet"):
            fail("iOS tap did not open the guide")
        if page.evaluate("window.__prompts.map(p => p.called)") != [0]:
            fail("iOS tap used a prompt event it cannot have")
        if page.get_attribute("#add-tabs [data-device=ios]", "aria-selected") != "true":
            fail("iPhone tab not preselected on an iPhone UA")
        page.screenshot(path=str(DOWN / "ktripkit-shortcut-ios-sheet.png"))
        page.click("#add-close")
        ios.close()

        # ---------- blog: hub filter, ?cat= deep link, article CTA measurement
        bl = browser.new_context(viewport={"width": 1280, "height": 950}, locale="en-US")
        page = bl.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/en/blog/", wait_until="networkidle")
        cards = page.eval_on_selector_all("#blogList [data-cat]", "e => e.filter(a => !a.hidden).length")
        if cards != grid:
            fail(f"blog hub shows {cards} grid cards (want {grid} beside the featured one)")
        if not page.is_visible(".blog-featured"):
            fail("blog hub featured card missing")
        page.click('[data-blog-filter="money"]')
        page.wait_for_timeout(250)
        shown = page.eval_on_selector_all("#blogList [data-cat]", "e => e.filter(a => !a.hidden).length")
        if shown != money_grid:
            fail(f"money filter shows {shown} cards (want {money_grid})")
        if page.is_visible(".blog-featured"):
            fail("featured card stayed while a filter was active")
        if "cat=money" not in page.url:
            fail(f"filter did not write ?cat= into the URL: {page.url}")
        ga = [e for e in page.evaluate(GA_EVENTS) if e["name"] == "blog_filter"]
        if not ga or ga[-1]["params"].get("filter_value") != "money":
            fail(f"blog_filter GA event {ga}")
        page.goto(f"http://127.0.0.1:{PORT}/en/blog/?cat=kpop", wait_until="networkidle")
        page.wait_for_timeout(200)
        deep = page.eval_on_selector_all("#blogList [data-cat]", "e => e.filter(a => !a.hidden).map(a => a.getAttribute('data-cat'))")
        if deep != ["kpop"] * kpop_grid:
            fail(f"?cat=kpop deep link shows {deep}")

        page.goto(f"http://127.0.0.1:{PORT}/en/blog/incheon-airport-to-seoul-late-night-2026/",
                  wait_until="networkidle")
        meta = page.evaluate("() => [document.body.getAttribute('data-article-title'),"
                             " document.body.getAttribute('data-article-category')]")
        if not meta[0] or meta[1] != "Airport & transit":
            fail(f"article body attributes {meta}")
        gotos = page.eval_on_selector_all(".article-toc a", "e => e.map(a => a.getAttribute('href'))")
        if not gotos:
            fail("desktop table of contents missing")
        for href in gotos:
            if page.query_selector(href) is None:
                fail(f"table of contents points at a missing heading {href}")
        href = page.get_attribute(".blog-landing .bl-btn", "href") or ""
        if "/en/tools/airport-transfer/" not in href:
            fail(f"landing CTA href {href!r}")
        # keep the page in place so the GA push can be read back from dataLayer
        page.evaluate("() => document.addEventListener('click', e => {"
                      " if (e.target.closest('[data-blog-cta]')) e.preventDefault(); }, true)")
        page.click(".blog-landing .bl-btn")
        page.wait_for_timeout(250)
        ga = [e for e in page.evaluate(GA_EVENTS) if e["name"] == "blog_cta_click"]
        if not ga or ga[-1]["params"].get("cta_position") != "landing":
            fail(f"blog_cta_click on the landing button {ga}")
        elif ga[-1]["params"].get("from_post") != "incheon-airport-to-seoul-late-night-2026":
            fail(f"blog_cta_click from_post {ga[-1]['params'].get('from_post')!r}")
        elif ga[-1]["params"].get("article_title") is None:
            fail("blog_cta_click did not carry article_title")
        bl.close()

        # ---------- screenshots
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="en-US")
        page = ctx.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.wait_for_timeout(600)
        page.screenshot(path=str(DOWN / "ktripkit-home-desktop.png"), full_page=True)
        page.screenshot(path=str(DOWN / "ktripkit-slim-home-desktop.png"), full_page=True)
        # ---------- K-POP hub: the D-day card really converts, draws and exports
        page.goto(f"http://127.0.0.1:{PORT}/en/kpop/", wait_until="networkidle")
        page.select_option("#kd-tz", "America/New_York")
        page.fill("#kd-group", "IVE")
        page.fill("#kd-show-date", "2027-01-30")
        page.fill("#kd-show-time", "18:00")
        page.fill("#kd-ticket-date", "2026-12-20")
        page.fill("#kd-ticket-time", "20:00")
        page.wait_for_timeout(900)
        dd = page.inner_text("#kd-dday")
        if not (dd.startswith("D-") or dd == "D-DAY"):
            fail(f"kpop dday text {dd!r}")
        times = page.inner_text("#kd-times")
        if "KST" not in times or "New York" not in times:
            fail(f"kpop times not converted: {times!r}")
        if "6:00" not in times and "18:00" not in times:
            fail(f"kpop local time wrong (want 04:00 EST of 18:00 KST): {times!r}")
        cap = page.input_value("#kd-caption")
        if "IVE" not in cap or "ktripkit.com/en/kpop" not in cap:
            fail(f"kpop caption {cap!r}")
        if "g=IVE" not in page.url or "s=2027-01-30" not in page.url:
            fail(f"kpop share url not written: {page.url}")
        sec = page.inner_text("#kd-cd-s")
        if not sec.isdigit():
            fail(f"kpop countdown did not run: {sec!r}")
        px = page.evaluate("""() => { const c = document.getElementById('kd-canvas');
          const d = c.getContext('2d').getImageData(1050, 700, 1, 1).data; return [d[0], d[1], d[2]]; }""")
        if px != [15, 23, 42]:
            fail(f"kpop card canvas background missing (pixel {px})")
        ink = page.evaluate("""() => { const c = document.getElementById('kd-canvas');
          const d = c.getContext('2d').getImageData(0, 220, 1080, 1).data; let n = 0;
          for (let i = 0; i < d.length; i += 4) { if (d[i] > 200 && d[i + 1] > 200 && d[i + 2] > 200) n++; }
          return n; }""")
        if ink < 20:
            fail(f"kpop card has no title text drawn ({ink} light pixels)")
        try:
            with page.expect_download(timeout=15000) as dl:
                page.click("#kd-download")
            path = dl.value.path()
            if not path or os.path.getsize(path) < 20000:
                fail(f"kpop PNG too small: {path}")
        except Exception as ex:  # noqa: BLE001
            fail(f"kpop PNG download failed: {ex}")

        # a shared link reopens the same card
        page.goto(f"http://127.0.0.1:{PORT}/en/kpop/?g=DAY6&s=2027-02-06T18:00&t=2027-01-05T20:00&tz=Asia/Tokyo",
                  wait_until="networkidle")
        page.wait_for_timeout(600)
        if page.input_value("#kd-group") != "DAY6":
            fail("kpop shared link did not prefill the group")
        if "D-" not in page.inner_text("#kd-dday"):
            fail("kpop shared link did not render the D-day")
        kp_html = page.content()
        if "Jamsil Indoor Gymnasium" not in kp_html or "21 Sep 2026" not in kp_html:
            fail("kpop page does not say the Jamsil gym is closed")
        if kp_html.count('class="kp-date"') < 10:
            fail("kpop stage table lost rows")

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

        # ---------- taxi card: fare, night surcharge, driver card
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/taxi-card/", wait_until="networkidle")
        page.select_option("#tx-from", "seoul_station")
        page.select_option("#tx-to", "myeongdong")
        page.fill("#tx-time", "14:00")
        page.wait_for_timeout(300)
        calc = page.evaluate("""() => {
          const a = {lat: 37.55389, lon: 126.96988}, b = {lat: 37.56131, lon: 126.98509};
          const km = window.KTK.taxi.kmBetween(a, b) * 1.3;
          return window.KTK.taxi.fare('seoul', km, '14:00');
        }""")
        rng = page.inner_text("#tx-range")
        if f"{calc['low']:,}" not in rng or f"{calc['high']:,}" not in rng:
            fail(f"taxi fare range {rng!r} != {calc['low']}-{calc['high']} ({calc['km']} km)")
        if "Day" not in page.inner_text("#tx-detail"):
            fail("taxi day rate not labelled")
        page.fill("#tx-time", "23:30")
        page.wait_for_timeout(200)
        if "40%" not in page.inner_text("#tx-detail"):
            fail(f"taxi late-night surcharge not applied: {page.inner_text('#tx-detail')!r}")
        night = page.evaluate("window.KTK.taxi.fare('seoul', 4.2, '23:30')")
        if night["rate"] != 0.4 or night["low"] != 9500:
            fail(f"taxi night vector {night}")
        # Seoul night meter: 5 km 23:30 = 6,700 + 26 x 140 = 10,340 (not 7,400 x 1.4)
        n5 = page.evaluate("window.KTK.taxi.fare('seoul', 5, '23:30')")
        n5e = page.evaluate("window.KTK.taxi.fare('seoul', 5, '22:30')")
        if n5["low"] != 10340 or n5["rate"] != 0.4 or n5e["low"] != 8920 or n5e["rate"] != 0.2:
            fail(f"taxi 5 km night vector {n5} / {n5e}")
        page.click("#tx-show-take")
        page.wait_for_timeout(250)
        if not page.is_visible("#tx-overlay"):
            fail("taxi driver card did not open")
        if page.inner_text("#tx-ko").strip() != "명동":
            fail(f"taxi card Korean name {page.inner_text('#tx-ko')!r}")
        if "기사님" not in page.inner_text("#tx-phrase"):
            fail("taxi card phrase missing")
        href = page.get_attribute("#tx-naver", "href") or ""
        if "map.naver.com/p/search/" not in href:
            fail(f"taxi Naver link {href!r}")
        page.screenshot(path=str(DOWN / "ktripkit-taxi-card-overlay.png"))
        page.keyboard.press("Escape")
        page.wait_for_timeout(200)
        if page.is_visible("#tx-overlay"):
            fail("taxi card did not close on Escape")
        page.click("#tx-show-stop")
        page.wait_for_timeout(200)
        if "세워" not in page.inner_text("#tx-phrase"):
            fail(f"taxi stop phrase {page.inner_text('#tx-phrase')!r}")
        page.click("#tx-close")
        page.fill("#tx-custom", "서울 중구 세종대로 110")
        page.wait_for_timeout(250)
        if page.inner_text("#tx-range").strip() != "–":
            fail(f"custom address should not compute a fare: {page.inner_text('#tx-range')!r}")
        page.click("#tx-show-take")
        page.wait_for_timeout(200)
        if "세종대로" not in page.inner_text("#tx-ko"):
            fail(f"typed address not on card: {page.inner_text('#tx-ko')!r}")
        page.keyboard.press("Escape")

        # ---------- live rates + weather
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/live-korea/", wait_until="networkidle")
        try:
            page.wait_for_function("() => { const o = document.getElementById('lk-out'); return o && o.textContent.trim() !== '–'; }", timeout=15000)
        except Exception:  # noqa: BLE001
            fail("live rates never rendered")
        rate_line = page.inner_text("#lk-rate")
        if "1 USD = " not in rate_line:
            fail(f"live rate line {rate_line!r}")
        page.fill("#lk-amount", "50000")
        page.wait_for_timeout(250)
        shown = page.inner_text("#lk-out")
        want = page.evaluate("() => window.KTK.live.format(window.KTK.live.convert(50000, 'KRW', 'USD'), 2)")
        if shown.strip() != want:
            fail(f"live conversion {shown!r} != {want!r}")
        page.click("#lk-swap")
        page.wait_for_timeout(200)
        if page.eval_on_selector("#lk-from", "e => e.value") != "USD":
            fail("live swap did not swap currencies")
        page.click("#lk-swap")
        page.click(".chip-lite[data-won='100000']")
        page.wait_for_timeout(200)
        if page.eval_on_selector("#lk-amount", "e => e.value") != "100000":
            fail("live quick chip did not set the amount")
        cards = page.query_selector_all(".lk-city")
        if len(cards) != 4:
            fail(f"live weather cards {len(cards)}")
        if "Seoul" not in page.inner_text("#lk-cities"):
            fail("live weather city names missing")
        if "PM2.5" not in page.inner_text("#lk-cities"):
            fail("live PM2.5 missing")
        if page.inner_text("#lk-shop").count("₩") < 4:
            fail("live shop prices missing")
        page.screenshot(path=str(DOWN / "ktripkit-live-rates-weather.png"), full_page=True)

        # no upstream and no function: the page must say so, not invent numbers
        err_ctx = browser.new_context(viewport={"width": 390, "height": 844}, locale="en-US")
        err_page = err_ctx.new_page()
        err_page.route("**/api/live-korea", lambda route: route.fulfill(status=503, body="{}"))
        err_page.route("**open-meteo.com/**", lambda route: route.abort())
        err_page.route("**open.er-api.com/**", lambda route: route.abort())
        err_page.goto(f"http://127.0.0.1:{PORT}/en/tools/live-korea/", wait_until="domcontentloaded")
        err_page.wait_for_timeout(2500)
        if not err_page.is_visible("#lk-error"):
            fail("live error state not shown when every source fails")
        if err_page.inner_text("#lk-out").strip() != "–":
            fail(f"live error state shows a value: {err_page.inner_text('#lk-out')!r}")
        err_page.screenshot(path=str(DOWN / "ktripkit-live-error.png"))
        err_ctx.close()
        ctx.close()

        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, locale="en-US")
        page = ctx.new_page()
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.wait_for_timeout(600)
        page.screenshot(path=str(DOWN / "ktripkit-home-mobile-visual.png"), full_page=True)

        # the slim home: under half the previous scroll length on a phone
        for lang in ("en", "es", "id", "ja", "zh-tw", "zh-cn", "ko"):
            page.goto(f"http://127.0.0.1:{PORT}/{lang}/", wait_until="networkidle")
            page.wait_for_timeout(350)
            height = page.evaluate("document.documentElement.scrollHeight")
            if height > 3800:
                fail(f"{lang}: mobile home still {height}px tall (want < 3800 = half of 7.9k)")
        page.goto(f"http://127.0.0.1:{PORT}/en/", wait_until="networkidle")
        page.wait_for_timeout(400)
        page.screenshot(path=str(DOWN / "ktripkit-slim-home-mobile.png"), full_page=True)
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
        page.goto(f"http://127.0.0.1:{PORT}/ko/tools/taxi-card/", wait_until="networkidle")
        page.select_option("#tx-to", "kspo")
        page.fill("#tx-time", "19:30")
        page.wait_for_timeout(300)
        page.screenshot(path=str(DOWN / "ktripkit-taxi-live.png"), full_page=True)
        page.click("#tx-show-take")
        page.wait_for_timeout(300)
        page.screenshot(path=str(DOWN / "ktripkit-taxi-card-mobile.png"))
        page.keyboard.press("Escape")
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/live-korea/", wait_until="networkidle")
        try:
            page.wait_for_function("() => { const o = document.getElementById('lk-out'); return o && o.textContent.trim() !== '–'; }", timeout=15000)
        except Exception:  # noqa: BLE001
            fail("live rates never rendered on mobile")
        page.wait_for_timeout(400)
        page.screenshot(path=str(DOWN / "ktripkit-live-rates-weather-mobile.png"), full_page=True)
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

        # ---------- korean numbers: Sino-Korean reading, pieces, card, deep link
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/korean-numbers/", wait_until="networkidle")
        for n, want in ((1550, "천오백오십 원"), (4800, "사천팔백 원"), (15000, "만 오천 원"),
                        (21000, "이만 천 원"), (100000, "십만 원"), (1000000, "백만 원")):
            page.fill("#num-amount", str(n))
            page.wait_for_timeout(60)
            got = page.inner_text("#num-ko").strip()
            if got != want:
                fail(f"numbers {n}: {got!r} (want {want!r})")
        page.fill("#num-amount", "25000")
        page.wait_for_timeout(80)
        if "20,000" not in page.inner_text("#num-parts") or "5,000" not in page.inner_text("#num-parts"):
            fail(f"numbers pieces {page.inner_text('#num-parts')!r}")
        page.click("#num-show")
        page.wait_for_timeout(200)
        if page.is_hidden("#num-overlay"):
            fail("numbers card did not open")
        if page.inner_text("#num-card-ko").strip() != "이만 오천 원":
            fail(f"numbers card Korean {page.inner_text('#num-card-ko')!r}")
        if "25,000" not in page.inner_text("#num-card-num"):
            fail(f"numbers card amount {page.inner_text('#num-card-num')!r}")
        page.keyboard.press("Escape")
        page.wait_for_timeout(150)
        if page.is_visible("#num-overlay"):
            fail("numbers card did not close on Escape")
        page.goto(f"http://127.0.0.1:{PORT}/en/tools/korean-numbers/?n=4800", wait_until="networkidle")
        page.wait_for_timeout(150)
        if page.input_value("#num-amount") != "4,800" or page.inner_text("#num-ko").strip() != "사천팔백 원":
            fail(f"numbers deep link {page.input_value('#num-amount')!r} / {page.inner_text('#num-ko')!r}")
        page.screenshot(path=str(DOWN / "ktripkit-korean-numbers-2026-12-14.png"))

        # ---------- emergency: tel links, Korean card, hotel line
        page.goto(f"http://127.0.0.1:{PORT}/ja/tools/emergency/", wait_until="networkidle")
        calls = page.eval_on_selector_all(".emg-call", "els => els.map(e => e.getAttribute('href'))")
        if calls != ["tel:119", "tel:112", "tel:1330", "tel:1345"]:
            fail(f"emergency call links {calls}")
        if page.eval_on_selector_all(".emg-chip", "els => els.length") != 12:
            fail("emergency: not twelve symptom chips")
        page.click("[data-line=fever]")
        page.wait_for_timeout(200)
        if page.is_hidden("#emg-overlay"):
            fail("emergency card did not open")
        if "열이" not in page.inner_text("#emg-ko"):
            fail(f"emergency Korean sentence missing: {page.inner_text('#emg-ko')[:40]!r}")
        page.fill("#emg-hotel", "롯데호텔")
        page.dispatch_event("#emg-hotel", "change")
        page.click("#emg-close")
        page.click("[data-line=ambulance]")
        page.wait_for_timeout(150)
        if "롯데호텔" not in page.inner_text("#emg-hotel-line"):
            fail("emergency: hotel line not added to the card")
        page.keyboard.press("Escape")
        page.wait_for_timeout(150)
        if page.is_visible("#emg-overlay"):
            fail("emergency card did not close on Escape")
        page.screenshot(path=str(DOWN / "ktripkit-emergency-card-2026-12-12.png"))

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
