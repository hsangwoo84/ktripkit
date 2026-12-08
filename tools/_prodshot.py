import os
os.environ.setdefault('LD_LIBRARY_PATH', '/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/lib/x86_64-linux-gnu')
from playwright.sync_api import sync_playwright

BASE = 'https://ktripkit.com'
OUT = '/workspace/downloads'
shots = []

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    for w, h, tag, mobile in ((390, 844, 'mobile', True), (1280, 900, 'desktop', False)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if mobile else 1,
                            is_mobile=mobile, has_touch=mobile, locale='en-US')
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.goto(BASE + '/en/', wait_until='networkidle')
        pg.wait_for_timeout(800)
        if mobile:
            pg.screenshot(path=f'{OUT}/ktripkit-home-mobile-visual.png', full_page=True)
        else:
            pg.screenshot(path=f'{OUT}/ktripkit-home-desktop-visual.png', full_page=True)
        shots.append((f'home-{tag}', len(errs)))
        errs.clear()

        pg.goto(BASE + '/ko/tools/taxi-card/', wait_until='networkidle')
        pg.select_option('#tx-from', 'seoul_station')
        pg.select_option('#tx-to', 'kspo')
        pg.fill('#tx-time', '19:30')
        pg.wait_for_timeout(500)
        price = pg.inner_text('#tx-range')
        if mobile:
            pg.screenshot(path=f'{OUT}/ktripkit-taxi-live.png', full_page=True)
        else:
            pg.screenshot(path=f'{OUT}/ktripkit-taxi-desktop.png', full_page=True)
        pg.click('#tx-show-take')
        pg.wait_for_timeout(400)
        if mobile:
            pg.screenshot(path=f'{OUT}/ktripkit-taxi-card-mobile.png')
        shots.append((f'taxi-{tag}: {price}', len(errs)))
        errs.clear()

        pg.goto(BASE + '/en/tools/live-korea/', wait_until='networkidle')
        pg.wait_for_function("() => { const o = document.getElementById('lk-out'); return o && o.textContent.trim() !== '–'; }", timeout=20000)
        pg.wait_for_timeout(500)
        rate = pg.inner_text('#lk-rate')
        if mobile:
            pg.screenshot(path=f'{OUT}/ktripkit-live-rates-weather-mobile.png', full_page=True)
        else:
            pg.screenshot(path=f'{OUT}/ktripkit-live-rates-weather.png', full_page=True)
        shots.append((f'live-{tag}: {rate}', len(errs)))
        ctx.close()
    b.close()

for s in shots:
    print(s)
