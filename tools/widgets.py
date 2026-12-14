# -*- coding: utf-8 -*-
"""HTML fragments for the five tools."""
from __future__ import annotations

import json
from html import escape

import data


def _j(obj) -> str:
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def _won(n: int) -> str:
    return "₩" + f"{n:,}"


def ticketing(C: dict) -> str:
    ui = C["tools"]["ticketing-clock"]["ui"]
    return f"""
<div class="widget" data-widget="ticketing" id="tool-ticketing">
  <div class="wform">
    <label class="field">
      <span class="flabel">{escape(ui['event'])}</span>
      <input id="tc-event" type="text" maxlength="80" autocomplete="off" placeholder="{escape(ui['event_ph'])}">
    </label>
    <div class="frow">
      <label class="field">
        <span class="flabel">{escape(ui['date'])}</span>
        <input id="tc-date" type="date" inputmode="numeric">
      </label>
      <label class="field">
        <span class="flabel">{escape(ui['time'])}</span>
        <input id="tc-time" type="time" step="60">
      </label>
    </div>
    <label class="field">
      <span class="flabel">{escape(ui['tz'])}</span>
      <select id="tc-tz"></select>
    </label>
    <div class="btnrow btnrow-wrap">
      <button class="btn btn-ghost btn-sm" type="button" id="tc-detect">{escape(ui['detect'])}</button>
      <button class="btn btn-ghost btn-sm" type="button" id="tc-sample">{escape(ui['sample'])}</button>
    </div>
  </div>

  <div class="ticket-result" id="tc-result" aria-live="polite">
    <p class="cd-label" id="tc-label">{escape(ui['countdown'])}</p>
    <div class="cd" id="tc-cd">
      <div class="cd-unit"><span class="cd-num" id="cd-d">--</span><span class="cd-suf">{escape(ui['days'])}</span></div>
      <div class="cd-unit"><span class="cd-num" id="cd-h">--</span><span class="cd-suf">{escape(ui['hours'])}</span></div>
      <div class="cd-unit"><span class="cd-num" id="cd-m">--</span><span class="cd-suf">{escape(ui['minutes'])}</span></div>
      <div class="cd-unit"><span class="cd-num" id="cd-s">--</span><span class="cd-suf">{escape(ui['seconds'])}</span></div>
    </div>
    <p class="cd-status muted" id="tc-status">{escape(ui['not_set'])}</p>
    <dl class="kv" id="tc-times"></dl>
    <div class="btnrow btnrow-wrap">
      <button class="btn btn-ghost btn-sm" type="button" id="tc-share">{escape(ui['share'])}</button>
      <button class="btn btn-ghost btn-sm" type="button" id="tc-ics">{escape(ui['add_cal'])}</button>
    </div>
    <p class="tiny muted">{escape(ui['note'])}</p>
  </div>

  <div class="checklist">
    <p class="checklist-h">{escape(ui['checklist'])}</p>
    <ul class="check-list" id="tc-list">
      {''.join(f'<li><label class="check"><input type="checkbox" data-check="{i}"><span>{escape(t)}</span></label></li>' for i, t in enumerate(ui['items']))}
    </ul>
  </div>
</div>
"""


def concert_venues(C: dict, lang: str) -> str:
    ui = C["tools"]["concert-venues"]["ui"]
    items = []
    for v in data.VENUES:
        loc = C["venues"].get(v["id"], {})
        items.append({
            "id": v["id"],
            "name": loc.get("name") or v["name_en"],
            "ko": v["name_ko"],
            "station": loc.get("station") or v["station"],
            "area": loc.get("area") or v["area"],
            "capacity": v["capacity"],
            "walk": v["walk"],
            "closed": v.get("closed", ""),
            "routes": {k: {"m": t[0], "n": t[1]} for k, t in v["routes"].items()},
            "last_wd": v["last_wd"],
            "last_we": v["last_we"],
            "note": loc.get("note") or v["last_note"],
            "tip": loc.get("tip") or v["locker"],
            "taxi": loc.get("taxi") or v["taxi"],
        })
    bases = [{"id": k, "label": C["from_labels"][k]} for k in ("myeongdong", "hongdae", "gangnam")]
    return f"""
<div class="widget" data-widget="venues" id="tool-venues">
  <p class="flabel">{escape(ui['venue'])}</p>
  <div class="seg" id="venue-tabs" role="tablist">
    {''.join(f'<button class="seg-btn" type="button" role="tab" data-venue="{v["id"]}">{escape(v["name"])}</button>' for v in items)}
  </div>
  <p class="flabel">{escape(ui['from'])}</p>
  <div class="seg seg-sm" id="base-tabs">
    {''.join(f'<button class="seg-btn" type="button" data-base="{b["id"]}">{escape(b["label"])}</button>' for b in bases)}
  </div>
  <div class="venue-panel" id="venue-panel" aria-live="polite"></div>
</div>
<script type="application/json" id="venue-data">{_j({"venues": items, "bases": bases})}</script>
"""


def diet_card(C: dict) -> str:
    ui = C["tools"]["diet-card"]["ui"]
    labels = C["diet_labels"]
    allergy = [i for i in data.DIET_ITEMS if i["key"] in ("shellfish", "peanut", "dairy", "egg", "gluten")]
    diet = [i for i in data.DIET_ITEMS if i["key"] in ("pork", "beef", "vegan", "halal", "nofish", "spicy")]
    severe = next(i for i in data.DIET_ITEMS if i["key"] == "severe")

    def box(i):
        return (f'<label class="chk"><input type="checkbox" data-diet="{i["key"]}">'
                f'<span class="chk-box" aria-hidden="true"></span>'
                f'<span class="chk-text"><b>{escape(labels[i["key"]])}</b><span class="chk-ko">{escape(i["ko_short"])}</span></span></label>')

    payload = [{"key": i["key"], "label": labels[i["key"]], "ko": i["ko"],
                "short": i["ko_short"], "mod": bool(i.get("modifier"))} for i in data.DIET_ITEMS]
    return f"""
<div class="widget" data-widget="diet" id="tool-diet">
  <p class="flabel">{escape(ui['pick'])}</p>
  <p class="tiny muted">{escape(ui['pick_hint'])}</p>
  <p class="chk-head">{escape(ui['allergy'])}</p>
  <div class="chk-grid">{''.join(box(i) for i in allergy)}</div>
  <p class="chk-head">{escape(ui['diet'])}</p>
  <div class="chk-grid">{''.join(box(i) for i in diet)}</div>
  <label class="check check-severe"><input type="checkbox" id="dc-severe"><span>{escape(ui['severity'])}</span></label>
  <p class="muted tiny" id="dc-count">{ui['count'].replace('{n}','0')}</p>
  <div class="btnrow btnrow-wrap">
    <button class="btn btn-primary" type="button" id="dc-show">{escape(ui['show'])}</button>
    <button class="btn btn-ghost" type="button" id="dc-copy">{escape(ui['copy'])}</button>
    <button class="btn btn-ghost" type="button" id="dc-share">{escape(ui['share'])}</button>
  </div>
  <p class="tiny muted">{escape(ui['note'])}</p>
</div>
<div class="card-overlay" id="dc-overlay" hidden>
  <div class="card-screen" role="dialog" aria-modal="true" aria-label="{escape(ui['card_title'])}">
    <p class="card-kicker">{escape(ui['card_title'])}</p>
    <p class="card-sub">{escape(ui['card_sub'])}</p>
    <ul class="card-list" id="dc-card-list"></ul>
    <p class="card-foot">감사합니다 · {escape(ui['card_footer'])}</p>
    <div class="card-actions">
      <button class="btn btn-light" type="button" id="dc-close">{escape(ui['hide'])}</button>
      <button class="btn btn-light" type="button" id="dc-card-speak">{escape(ui['speak'])}</button>
      <button class="btn btn-light" type="button" id="dc-card-copy">{escape(ui['copy'])}</button>
      <button class="btn btn-light" type="button" id="dc-card-share">{escape(ui['share'])}</button>
    </div>
  </div>
</div>
<script type="application/json" id="diet-data">{_j({"items": payload, "severe": severe["ko"], "head": "안녕하세요. 아래 음식은 먹을 수 없습니다. 확인 부탁드립니다."})}</script>
"""


def tax_refund(C: dict) -> str:
    ui = C["tools"]["tax-refund"]["ui"]
    picks = [15_000, 30_000, 50_000, 75_000, 100_000, 200_000, 500_000, 1_000_000]
    rows = []
    for lo in picks:
        band = next(b for b in data.REFUND_TABLE if b[0] == lo)
        up = band[1]
        rate_hi = band[2] / lo * 100
        rate_lo = band[2] / (up - 1) * 100
        rows.append(f'<tr><td>₩{lo:,}–{up-1:,}</td><td class="num">₩{band[2]:,}</td><td class="num">{rate_lo:.1f}–{rate_hi:.1f}%</td></tr>')
    rows.append(f'<tr><td>₩6,000,000+</td><td colspan="2">{escape(ui["big"])}</td></tr>')
    table = ("<table class=\"tbl\"><thead><tr>" +
             "".join(f"<th>{escape(h)}</th>" for h in ui["table_head"]) +
             "</tr></thead><tbody>" + "".join(rows) + "</tbody></table>")
    return f"""
<div class="widget" data-widget="tax" id="tool-tax">
  <div class="frow">
    <label class="field">
      <span class="flabel">{escape(ui['amount'])}</span>
      <span class="input-won"><span aria-hidden="true">₩</span><input id="tr-amount" type="number" inputmode="numeric" min="0" step="100" placeholder="{escape(ui['amount_ph'])}"></span>
    </label>
    <label class="field">
      <span class="flabel">{escape(ui['trip'])}</span>
      <span class="input-won"><span aria-hidden="true">₩</span><input id="tr-trip" type="number" inputmode="numeric" min="0" step="1000" placeholder="{escape(ui['trip_ph'])}"></span>
    </label>
  </div>
  <div class="tax-out" id="tr-out" aria-live="polite">
    <div class="big-stat">
      <span class="big-label">{escape(ui['refund'])}</span>
      <b class="big-num" id="tr-refund">₩0</b>
      <span class="big-sub" id="tr-rate">–</span>
    </div>
    <dl class="kv" id="tr-detail"></dl>
  </div>
  <p class="tip-line" id="tr-next"></p>
  <div class="btnrow">
    <button class="btn btn-ghost btn-sm" type="button" id="tr-share">{escape(ui['share'])}</button>
  </div>
  <p class="tiny muted">{escape(ui['disclaimer'])}</p>
  <h3 class="sub-h">{escape(ui['table_title'])}</h3>
  {table}
</div>
<script type="application/json" id="tax-data">{_j({"bands": [list(b) for b in data.REFUND_TABLE], "min": data.REFUND_MIN, "big": data.REFUND_BIG, "instantMax": data.INSTANT_MAX_RECEIPT, "tripMax": data.INSTANT_MAX_TRIP})}</script>
"""


def transit_card(C: dict) -> str:
    ui = C["tools"]["transit-card"]["ui"]
    opts = "".join(f'<option value="{d}"{" selected" if d == 4 else ""}>{d} {escape(ui["days_unit"])}</option>' for d in range(1, 8))
    return f"""
<div class="widget" data-widget="transit" id="tool-transit">
  <div class="frow">
    <label class="field">
      <span class="flabel">{escape(ui['days'])}</span>
      <select id="ts-days">{opts}</select>
    </label>
    <label class="field">
      <span class="flabel">{escape(ui['rides'])}</span>
      <input id="ts-rides" type="number" inputmode="numeric" min="1" max="12" step="1" value="4">
    </label>
  </div>
  <p class="tiny muted">{escape(ui['rides_hint'])}</p>
  <div class="frow frow-checks">
    <label class="check"><input type="checkbox" id="ts-airport"><span>{escape(ui['airport'])}</span></label>
    <label class="check"><input type="checkbox" id="ts-have"><span>{escape(ui['have_card'])}</span></label>
  </div>
  <div class="compare" id="ts-out" aria-live="polite">
    <div class="cmp-card" id="cmp-climate">
      <p class="cmp-name">{escape(ui['climate'])}</p>
      <p class="cmp-pass" id="cmp-climate-pass">–</p>
      <p class="cmp-total"><b id="cmp-climate-total">₩0</b></p>
      <dl class="kv" id="cmp-climate-detail"></dl>
    </div>
    <div class="cmp-card" id="cmp-tmoney">
      <p class="cmp-name">{escape(ui['tmoney'])}</p>
      <p class="cmp-pass">{escape(ui['rides_included'])}</p>
      <p class="cmp-total"><b id="cmp-tmoney-total">₩0</b></p>
      <dl class="kv" id="cmp-tmoney-detail"></dl>
    </div>
  </div>
  <p class="verdict" id="ts-verdict"></p>
  <p class="muted" id="ts-breakeven"></p>
  <div class="btnrow">
    <button class="btn btn-ghost btn-sm" type="button" id="ts-share">{escape(ui['share'])}</button>
  </div>
  <p class="note">{escape(ui['note'])}</p>
  <p class="tiny muted">{escape(ui['card_note'])}<br>{escape(ui['tmoney_note'])}<br>{escape(ui['airport_note'])}</p>
</div>
"""


def build_widget(slug: str, C: dict, lang: str) -> str:
    if slug == "airport-transfer":
        return airport_transfer(C)
    if slug == "ticketing-clock":
        return ticketing(C)
    if slug == "concert-venues":
        return concert_venues(C, lang)
    if slug == "diet-card":
        return diet_card(C)
    if slug == "emergency":
        return emergency(C)
    if slug == "tax-refund":
        return tax_refund(C)
    if slug == "transit-card":
        return transit_card(C)
    if slug == "taxi-card":
        return taxi_card(C)
    if slug == "live-korea":
        return live_korea(C)
    if slug == "korean-numbers":
        return korean_numbers(C)
    raise KeyError(slug)


def emergency(C: dict) -> str:
    """Four numbers to call, three map searches, and twelve Korean cards.

    Nothing here needs a network call: the numbers are tel: links, the maps open
    Naver Map (and the government E-gen page), and the Korean sentences ship
    inside the page, so the whole tool works offline once it has been opened.
    """
    ui = C["tools"]["emergency"]["ui"]
    # 119 / 112 / 1330 / 1345 in call order, each a real dialler link
    calls = []
    for n in data.EMERGENCY_NUMBERS:
        info = ui["numbers"][n["id"]]
        calls.append(
            f'<a class="emg-call" href="tel:{escape(n["tel"])}">'
            f'<span class="emg-call-num">{escape(n["id"])}</span>'
            f'<span class="emg-call-lbl">{escape(info["label"])}</span>'
            f'<span class="emg-call-note">{escape(info["note"])}</span></a>')

    def maps(href: str, label: str, icon: str, extra: str = "") -> str:
        return (f'<a class="emg-map{extra}" href="{escape(href)}" target="_blank" rel="noopener">'
                f'<span class="emg-map-ico" aria-hidden="true">{icon}</span>'
                f'<span class="emg-map-lbl">{escape(label)}</span></a>')

    naver = '<svg viewBox="0 0 24 24"><path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>'
    cross = '<svg viewBox="0 0 24 24"><path d="M12 5v14"/><path d="M5 12h14"/></svg>'
    map_row = (
        maps("https://map.naver.com/p/search/%EC%95%BD%EA%B5%AD", ui["map_pharmacy"], naver)
        + maps("https://map.naver.com/p/search/%EC%8B%AC%EC%95%BC%EC%95%BD%EA%B5%AD", ui["map_night"], naver)
        + maps("https://map.naver.com/p/search/%EC%9D%91%EA%B8%89%EC%8B%A4", ui["map_er"], cross)
        + maps("https://www.e-gen.or.kr/egen/search_emergency_room.do", ui["map_egen"], cross, " emg-map-alt"))

    payload = [{"key": ln["key"], "group": ln["group"], "ko": ln["ko"],
                "label": ui["lines"][ln["key"]]} for ln in data.EMERGENCY_LINES]

    def chips(group: str) -> str:
        return "".join(
            f'<button class="emg-chip" type="button" data-line="{p["key"]}">'
            f'<span class="emg-chip-lbl">{escape(p["label"])}</span></button>'
            for p in payload if p["group"] == group)

    return f"""
<div class="widget emg" data-widget="emergency" id="tool-emg">
  <section class="emg-sec" aria-label="{escape(ui['call_head'])}">
    <p class="emg-h">{escape(ui['call_head'])}</p>
    <div class="emg-calls">{''.join(calls)}</div>
    <p class="tiny muted emg-note">{escape(ui['call_note'])}</p>
    <p class="emg-sms"><b>{escape(ui['sms_head'])}</b> {escape(ui['sms_body'])}
      <a href="https://www.119.go.kr/Center119/" target="_blank" rel="noopener">{escape(ui['sms_link'])} ↗</a></p>
  </section>

  <section class="emg-sec" aria-label="{escape(ui['map_head'])}">
    <p class="emg-h">{escape(ui['map_head'])}</p>
    <div class="emg-maps">{map_row}</div>
    <p class="tiny muted emg-note">{escape(ui['map_note'])}</p>
  </section>

  <section class="emg-sec emg-show" aria-label="{escape(ui['show_head'])}">
    <p class="emg-h">{escape(ui['show_head'])}</p>
    <p class="emg-sub">{escape(ui['show_sub'])}</p>
    <p class="chk-head">{escape(ui['group_pharmacy'])}</p>
    <div class="emg-chips">{chips('pharmacy')}</div>
    <p class="chk-head">{escape(ui['group_help'])}</p>
    <div class="emg-chips">{chips('help')}</div>
    <label class="field emg-hotel">
      <span class="flabel">{escape(ui['hotel_label'])}</span>
      <input id="emg-hotel" type="text" maxlength="60" autocomplete="off" placeholder="{escape(ui['hotel_ph'])}">
      <span class="tiny muted">{escape(ui['hotel_note'])}</span>
    </label>
    <p class="tiny muted emg-note">{escape(ui['pharm_note'])}<br>{escape(ui['conv_note'])}</p>
  </section>
</div>
<div class="card-overlay emg-overlay" id="emg-overlay" hidden>
  <div class="card-screen emg-screen" role="dialog" aria-modal="true" aria-labelledby="emg-card-title">
    <p class="card-kicker" id="emg-card-title">{escape(ui['card_title'])}</p>
    <p class="card-sub">{escape(ui['card_sub'])}</p>
    <p class="emg-card-label" id="emg-label"></p>
    <p class="emg-card-ko" id="emg-ko" lang="ko"></p>
    <p class="emg-card-hotel" id="emg-hotel-line" lang="ko" hidden></p>
    <p class="card-foot" id="emg-foot" lang="ko">{escape(data.EMERGENCY_FOOTER_KO)}</p>
    <div class="card-actions">
      <button class="btn btn-light" type="button" id="emg-close">{escape(ui['close'])}</button>
      <button class="btn btn-light" type="button" id="emg-speak">{escape(ui['speak'])}</button>
      <button class="btn btn-light" type="button" id="emg-card-copy">{escape(ui['copy'])}</button>
      <button class="btn btn-light" type="button" id="emg-share">{escape(ui['share'])}</button>
    </div>
  </div>
</div>
<script type="application/json" id="emg-data">{_j({"lines": payload, "hotel": data.EMERGENCY_HOTEL_KO, "foot": data.EMERGENCY_FOOTER_KO})}</script>
"""


def airport_transfer(C: dict) -> str:
    ui = C["tools"]["airport-transfer"]["ui"]
    area_opts = "".join(f'<option value="{a["id"]}">{escape(C["courses"]["region"].get(a["id"], a["id"]))}</option>'
                        for a in data.AIRPORT_AREAS)
    area_opts = "".join(
        f'<option value="{a["id"]}">{escape(C["airport_areas"][a["id"]])}</option>' for a in data.AIRPORT_AREAS)
    party_opts = "".join(f'<option value="{n}"{" selected" if n == 2 else ""}>{n}</option>' for n in range(1, 9))
    payload = {
        "areas": [{"id": a["id"], "arex_min": a["arex_min"], "bus": a["bus"], "bus_min": a["bus_min"],
                   "taxi": list(a["taxi"]), "taxi_min": a["taxi_min"]} for a in data.AIRPORT_AREAS],
        "arex": {"t1": data.AREX_T1_SEOUL, "t2": data.AREX_T2_SEOUL, "express": data.AREX_EXPRESS},
        "subway": data.SUBWAY_FARE, "busFare": data.AIRPORT_BUS_FARE,
        "last": data.AREX_LAST,
    }
    return f"""
<div class="widget" data-widget="airport" id="tool-airport">
  <div class="frow">
    <label class="field">
      <span class="flabel">{escape(ui['airport'])}</span>
      <select id="at-airport">
        <option value="T1">{escape(C["airport_names"]["T1"])}</option>
        <option value="T2">{escape(C["airport_names"]["T2"])}</option>
        <option value="GMP">{escape(C["airport_names"]["GMP"])}</option>
      </select>
    </label>
    <label class="field">
      <span class="flabel">{escape(ui['area'])}</span>
      <select id="at-area">{area_opts}</select>
    </label>
  </div>
  <div class="frow">
    <label class="field">
      <span class="flabel">{escape(ui['party'])}</span>
      <select id="at-party">{party_opts}</select>
    </label>
    <label class="field">
      <span class="flabel">{escape(ui['arrival'])}</span>
      <input id="at-time" type="time" value="15:00">
    </label>
  </div>
  <div class="airport-out" id="at-out" aria-live="polite"></div>
  <div class="btnrow">
    <button class="btn btn-ghost btn-sm" type="button" id="at-share">{escape(ui['share'])}</button>
  </div>
</div>
<script type="application/json" id="airport-data">{_j(payload)}</script>
"""


def taxi_card(C: dict) -> str:
    ui = C["tools"]["taxi-card"]["ui"]
    cities = ui["cities"]
    places = data.TAXI_PLACES

    def options(selected: str) -> str:
        out = []
        for cid in data.CITY_ORDER:
            out.append(f'<optgroup label="{escape(cities[cid])}">')
            for p in places:
                if p["area"] != cid:
                    continue
                label = f'{p["ko"]} · {p["en"]}' if C["lang"] == "ko" else f'{p["en"]} · {p["ko"]}'
                sel = " selected" if p["id"] == selected else ""
                out.append(f'<option value="{p["id"]}"{sel}>{escape(label)}</option>')
            out.append("</optgroup>")
        return "".join(out)

    payload = {
        "places": [{"id": p["id"], "ko": p["ko"], "en": p["en"], "addr": p["addr"],
                    "area": p["area"], "lat": p["lat"], "lon": p["lon"]} for p in places],
        "cities": data.TAXI_CITIES,
        "order": data.CITY_ORDER,
        "names": cities,
    }
    return f"""
<div class="widget tx" data-widget="taxi" id="tool-taxi">
  <div class="frow">
    <label class="field">
      <span class="flabel">{escape(ui['from'])}</span>
      <select id="tx-from">{options('seoul_station')}</select>
    </label>
    <label class="field">
      <span class="flabel">{escape(ui['to'])}</span>
      <select id="tx-to">{options('myeongdong')}</select>
    </label>
  </div>
  <p class="tiny muted">{escape(ui['hint'])}</p>
  <div class="tx-card-row">
    <button class="btn btn-primary" type="button" id="tx-show-take">{escape(ui['card_take'])}</button>
    <button class="btn btn-ghost" type="button" id="tx-show-stop">{escape(ui['card_stop'])}</button>
  </div>
  <div class="tx-fare">
    <div class="frow">
      <label class="field">
        <span class="flabel">{escape(ui['time'])}</span>
        <input id="tx-time" type="time" step="60">
      </label>
      <div class="field">
        <span class="flabel">{escape(ui['fare_title'])}</span>
        <p class="tx-range" id="tx-range" aria-live="polite">–</p>
      </div>
    </div>
    <p class="tx-meta" id="tx-detail"></p>
  </div>
  <label class="field tx-custom">
    <span class="flabel">{escape(ui['custom_label'])}</span>
    <input id="tx-custom" type="text" maxlength="90" autocomplete="off" placeholder="{escape(ui['custom_ph'])}">
    <span class="tiny muted">{escape(ui['custom_hint'])}</span>
  </label>
  <p class="tiny muted">{escape(ui['night_note'])}<br>{escape(ui['note'])}</p>
</div>
<div class="card-overlay tx-overlay" id="tx-overlay" hidden>
  <div class="card-screen tx-screen" role="dialog" aria-modal="true" aria-label="{escape(ui['card_kicker'])}">
    <p class="card-kicker">{escape(ui['card_kicker'])}</p>
    <p class="tx-phrase" id="tx-phrase"></p>
    <p class="tx-ko" id="tx-ko" lang="ko">경복궁</p>
    <p class="tx-addr" id="tx-addr" lang="ko"></p>
    <div class="card-actions">
      <button class="btn btn-light" type="button" id="tx-close">{escape(ui['card_close'])}</button>
      <button class="btn btn-light" type="button" id="tx-copy">{escape(ui['copy_addr'])}</button>
      <a class="btn btn-light" id="tx-naver" href="https://map.naver.com" target="_blank" rel="noopener">{escape(ui['open_naver'])} ↗</a>
      <a class="btn btn-light" id="tx-kakao" href="https://map.kakao.com" target="_blank" rel="noopener">{escape(ui['open_kakao'])} ↗</a>
    </div>
  </div>
</div>
<script type="application/json" id="taxi-data">{_j(payload)}</script>
"""


def live_korea(C: dict) -> str:
    ui = C["tools"]["live-korea"]["ui"]
    currencies = [{"code": "KRW", "decimals": 0}] + [
        {"code": c["code"], "decimals": c["decimals"]} for c in data.CURRENCIES]
    opts = "".join(f'<option value="{c["code"]}">{c["code"]}</option>' for c in currencies)
    opts_from = "".join(
        f'<option value="{c["code"]}"{" selected" if c["code"] == "KRW" else ""}>{c["code"]}</option>'
        for c in currencies)
    opts_to = "".join(
        f'<option value="{c["code"]}"{" selected" if c["code"] == "USD" else ""}>{c["code"]}</option>'
        for c in currencies)
    chips = "".join(
        f'<button class="chip-lite" type="button" data-won="{w}">₩{w:,}</button>'
        for w in (10_000, 50_000, 100_000))
    payload = {
        "currencies": currencies,
        "cities": [{"id": c["id"], "lat": c["lat"], "lon": c["lon"]} for c in data.LIVE_CITIES],
        "shop": [{"key": s["key"], "won": s["won"]} for s in data.SHOP_PRICES],
        "grades": [[g[0], g[1]] for g in data.PM25_GRADES],
    }
    return f"""
<div class="widget lk" data-widget="live" id="tool-live">
  <p class="lk-status" id="lk-status" role="status">{escape(ui['loading'])}</p>
  <p class="lk-error" id="lk-error" role="alert" hidden></p>
  <div class="lk-grid">
    <section class="lk-panel" aria-labelledby="lk-fx-title">
      <h2 class="lk-h" id="lk-fx-title">{escape(ui.get('convert') or ui['amount'])}</h2>
      <div class="lk-fx-row">
        <label class="field">
          <span class="flabel">{escape(ui['from'])}</span>
          <select id="lk-from">{opts_from}</select>
        </label>
        <button class="btn btn-ghost btn-sm lk-swap" type="button" id="lk-swap" aria-label="{escape(ui['swap'])}">⇄</button>
        <label class="field">
          <span class="flabel">{escape(ui['to'])}</span>
          <select id="lk-to">{opts_to}</select>
        </label>
      </div>
      <label class="field">
        <span class="flabel">{escape(ui['amount'])}</span>
        <input id="lk-amount" type="number" inputmode="decimal" min="0" step="any" value="10000">
      </label>
      <div class="lk-quick">{chips}</div>
      <div class="lk-result" aria-live="polite">
        <b id="lk-out">–</b><span class="lk-out-code" id="lk-out-code"></span>
      </div>
      <p class="lk-rate" id="lk-rate"></p>
      <p class="tiny muted" id="lk-updated"></p>
      <button class="btn btn-ghost btn-sm" type="button" id="lk-retry" hidden>{escape(ui['retry'])}</button>
    </section>
    <section class="lk-panel" aria-labelledby="lk-shop-title">
      <h2 class="lk-h" id="lk-shop-title">{escape(ui['shop_title'])}</h2>
      <ul class="lk-shop" id="lk-shop"></ul>
      <p class="tiny muted">{escape(ui['shop_note'])}</p>
    </section>
  </div>
  <section class="lk-weather" aria-labelledby="lk-wx-title">
    <header class="lk-wx-head">
      <h2 class="lk-h" id="lk-wx-title">{escape(ui['weather_title'])}</h2>
      <p class="tiny muted">{escape(ui['weather_sub'])}</p>
    </header>
    <div class="lk-cities" id="lk-cities"></div>
    <p class="tiny muted">{escape(ui['obs_note'])}</p>
  </section>
</div>
<script type="application/json" id="live-data">{_j(payload)}</script>
"""


def korean_numbers(C: dict) -> str:
    """Amount in, Korean out: the spoken form, its pieces, and a card.

    The conversion lives in assets/js/korean-numbers.js so it runs offline; the widget
    only carries the controls and the starting value. Korean readings follow
    data.py's NUMBER_PRICES, which the table below reuses.
    """
    ui = C["tools"]["korean-numbers"]["ui"]
    chips = "".join(
        f'<button class="chip" type="button" data-amount="{n}">{n:,}</button>'
        for n in (1_000, 4_800, 10_000, 15_000, 25_000, 50_000))
    return f"""
<div class="widget num" data-widget="numbers" id="tool-numbers">
  <div class="wform">
    <label class="field">
      <span class="flabel">{escape(ui['amount'])}</span>
      <input id="num-amount" type="text" inputmode="numeric" autocomplete="off"
        maxlength="13" placeholder="25,000" value="25000" aria-describedby="num-hint">
      <span class="tiny muted" id="num-hint">{escape(ui['amount_hint'])}</span>
    </label>
    <div class="chips num-chips">{chips}</div>
  </div>
  <div class="num-out" aria-live="polite">
    <p class="flabel">{escape(ui['said'])}</p>
    <p class="num-ko" id="num-ko">이만 오천 원</p>
    <p class="num-parts" id="num-parts"></p>
    <div class="btnrow btnrow-wrap">
      <button class="btn btn-primary" type="button" id="num-show">{escape(ui['show'])}</button>
      <button class="btn btn-ghost" type="button" id="num-speak">{escape(ui['speak'])}</button>
      <button class="btn btn-ghost btn-sm" type="button" id="num-copy">{escape(ui['copy'])}</button>
    </div>
  </div>
</div>
<div class="card-overlay" id="num-overlay" hidden>
  <div class="card-screen" role="dialog" aria-modal="true" aria-label="{escape(ui['card_title'])}">
    <p class="card-kicker">{escape(ui['card_title'])}</p>
    <p class="card-sub">이 금액이 맞나요?</p>
    <p class="num-ko-xl" id="num-card-ko">이만 오천 원</p>
    <p class="num-card-num" id="num-card-num">₩25,000</p>
    <p class="card-foot">{escape(ui['card_foot'])}</p>
    <div class="card-actions">
      <button class="btn btn-light" type="button" id="num-close">{escape(ui['close'])}</button>
      <button class="btn btn-light" type="button" id="num-card-speak">{escape(ui['speak'])}</button>
      <button class="btn btn-light" type="button" id="num-card-copy">{escape(ui['copy'])}</button>
    </div>
  </div>
</div>
"""


def numbers_tables(C: dict) -> str:
    """Two reference tables under the widget, built from data.py so the Korean
    can never disagree with the prices the other tools quote."""
    t = C["tools"]["korean-numbers"]["tables"]
    units = "".join(
        f'<tr><td><b lang="ko">{escape(u["ko"])}</b></td><td class="num-cell">{u["won"]:,}</td>'
        f'<td>{escape(u["rom"])}</td></tr>' for u in data.NUMBER_UNITS)
    prices = "".join(
        f'<tr><td>{escape(t["labels"][p["key"]])}</td>'
        f'<td><b lang="ko">{escape(p["ko"])}</b></td><td class="num-cell">₩{p["won"]:,}</td></tr>'
        for p in data.NUMBER_PRICES)
    cols = t["units_cols"]
    pcols = t["prices_cols"]
    return f"""
<section class="prose num-tables">
  <h2>{escape(t['units_head'])}</h2>
  <table class="num-table">
    <caption class="sr-only">{escape(t['units_head'])}</caption>
    <thead><tr><th scope="col">{escape(cols[0])}</th><th scope="col">{escape(cols[1])}</th><th scope="col">{escape(cols[2])}</th></tr></thead>
    <tbody>{units}</tbody>
  </table>
  <h2>{escape(t['prices_head'])}</h2>
  <table class="num-table">
    <caption class="sr-only">{escape(t['prices_head'])}</caption>
    <thead><tr><th scope="col">{escape(pcols[0])}</th><th scope="col">{escape(pcols[1])}</th><th scope="col">{escape(pcols[2])}</th></tr></thead>
    <tbody>{prices}</tbody>
  </table>
  <h2>{escape(t['count_head'])}</h2>
  <p>{escape(t['count_body'])}</p>
</section>
"""


def kpop_dday(C: dict) -> str:
    """`/{lang}/kpop/` — the D-day & ticketing card generator.

    Nine fields in, one card out. The JavaScript fills every value; this shell
    only carries the labels, so a visitor with JS off still sees what the tool
    would ask for and the two KST times behind the page.
    """
    ui = C["kpop"]["ui"]

    def field(key: str, kind: str, ph: str = "", extra: str = "") -> str:
        p = f' placeholder="{escape(ph)}"' if ph else ""
        return (f'<label class="field"><span class="flabel">{escape(ui[key])}</span>'
                f'<input id="kd-{key.replace("_", "-")}" type="{kind}"{p}{extra}></label>')

    return f"""
<div class="widget kd" data-widget="kd" id="kd">
  <div class="kd-grid">
    <div class="kd-form wform">
      {field('group', 'text', ui['group_ph'], ' maxlength="40" autocomplete="off"')}
      {field('show', 'text', ui['show_ph'], ' maxlength="60" autocomplete="off"')}
      <div class="frow">
        {field('show_date', 'date')}
        {field('show_time', 'time', '', ' step="60"')}
      </div>
      <div class="frow">
        {field('ticket_date', 'date')}
        {field('ticket_time', 'time', '', ' step="60"')}
      </div>
      {field('venue', 'text', ui['venue_ph'], ' maxlength="40" autocomplete="off"')}
      <label class="field"><span class="flabel">{escape(ui['tz'])}</span>
        <select id="kd-tz"></select></label>
      <div class="btnrow btnrow-wrap">
        <button class="btn btn-ghost btn-sm" type="button" id="kd-detect">{escape(ui['detect'])}</button>
        <button class="btn btn-ghost btn-sm" type="button" id="kd-sample">{escape(ui['sample'])}</button>
      </div>
    </div>

    <div class="kd-out" aria-live="polite">
      <p class="cd-label">{escape(ui['dday'])}</p>
      <p class="kd-dday is-empty" id="kd-dday">—</p>
      <p class="cd-status" id="kd-status">{escape(ui['not_set'])}</p>
      <dl class="kv" id="kd-times"></dl>
      <p class="cd-label kd-count-label" id="kd-count-label">{escape(ui['until_ticket'])}</p>
      <div class="cd kd-count" id="kd-count">
        <div class="cd-unit"><span class="cd-num" id="kd-cd-d">--</span><span class="cd-suf">{escape(ui['days'])}</span></div>
        <div class="cd-unit"><span class="cd-num" id="kd-cd-h">--</span><span class="cd-suf">{escape(ui['hours'])}</span></div>
        <div class="cd-unit"><span class="cd-num" id="kd-cd-m">--</span><span class="cd-suf">{escape(ui['minutes'])}</span></div>
        <div class="cd-unit"><span class="cd-num" id="kd-cd-s">--</span><span class="cd-suf">{escape(ui['seconds'])}</span></div>
      </div>
    </div>
  </div>

  <div class="kd-actions btnrow btnrow-wrap">
    <button class="btn btn-primary btn-sm" type="button" id="kd-download">{escape(ui['download'])}</button>
    <button class="btn btn-ghost btn-sm" type="button" id="kd-share">{escape(ui['share'])}</button>
    <button class="btn btn-ghost btn-sm" type="button" id="kd-copy">{escape(ui['copy'])}</button>
    <button class="btn btn-ghost btn-sm" type="button" id="kd-link">{escape(ui['link'])}</button>
    <button class="btn btn-ghost btn-sm" type="button" id="kd-ics">{escape(ui['ics'])}</button>
    <span class="tiny muted" id="kd-note" role="status"></span>
  </div>

  <div class="kd-preview">
    <canvas id="kd-canvas" class="kd-canvas" width="1080" height="1350" role="img"
      aria-label="{escape(ui['dday'])}"></canvas>
  </div>

  <label class="field kd-caption">
    <span class="flabel">{escape(ui['caption'])}</span>
    <textarea id="kd-caption" rows="4" readonly aria-live="polite"></textarea>
  </label>
  <p class="tiny muted">{escape(ui['note'])}</p>
</div>
"""
