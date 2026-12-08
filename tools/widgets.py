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
    if slug == "tax-refund":
        return tax_refund(C)
    if slug == "transit-card":
        return transit_card(C)
    raise KeyError(slug)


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
