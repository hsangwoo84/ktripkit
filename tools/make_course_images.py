#!/usr/bin/env python3
"""Build the nine course thumbnails (480x270 WebP) from the CC0 source photos.

Sources, licences and authors are recorded in src/data/course-images.json.
Run: python3 tools/make_course_images.py   (reads design/course-src/<id>.jpg)
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "design" / "course-src"
OUT = ROOT / "src" / "assets" / "img"
SPEC = json.loads((ROOT / "src" / "data" / "course-images.json").read_text())
W, H = 480, 270
UA = {"User-Agent": "K-TripKit-asset-fetch/1.0 (hsangwoo84@gmail.com)"}


def fetch_source(item: dict) -> Path:
    """Local 960px JPEG of the Commons photo; re-downloaded from the recorded
    source when design/course-src is empty (it is gitignored)."""
    dest = SRC / f"{item['id']}.jpg"
    if dest.exists():
        return dest
    SRC.mkdir(parents=True, exist_ok=True)
    name = item["commons_title"].removeprefix("File:").replace(" ", "_")
    url = ("https://commons.wikimedia.org/wiki/Special:FilePath/"
           + urllib.parse.quote(name) + "?width=960")
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        dest.write_bytes(r.read())
    return dest


def crop_16_9(im: Image.Image, focus: float = 0.5) -> Image.Image:
    """Crop to 16:9, taking the band at `focus` (0 = top, 1 = bottom)."""
    w, h = im.size
    target = W / H
    if w / h > target:
        new_w = int(h * target)
        left = int((w - new_w) * 0.5)
        box = (left, 0, left + new_w, h)
    else:
        new_h = int(w / target)
        top = int((h - new_h) * focus)
        box = (0, top, w, top + new_h)
    return im.crop(box)


def main() -> None:
    for item in SPEC["images"]:
        src = fetch_source(item)
        im = Image.open(src).convert("RGB")
        im = crop_16_9(im, item.get("focus", 0.5))
        im = im.resize((W, H), Image.LANCZOS)
        im = ImageEnhance.Color(im).enhance(1.04)
        im = ImageEnhance.Contrast(im).enhance(1.02)
        dest = OUT / f"{item['file']}.webp"
        im.save(dest, "WEBP", quality=84, method=6)
        # square centre crop used by the 48px home cards, for eyeballing
        side = min(im.size)
        sq = im.crop(((W - side) // 2, (H - side) // 2, (W + side) // 2, (H + side) // 2))
        sq.resize((96, 96), Image.LANCZOS).save(ROOT / "design" / "_sq" / f"{item['id']}.png")
        print(f"{item['id']:<22} {dest.name:<26} {dest.stat().st_size // 1024} KB")


if __name__ == "__main__":
    (ROOT / "design" / "_sq").mkdir(parents=True, exist_ok=True)
    main()
