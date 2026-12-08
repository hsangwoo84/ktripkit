#!/usr/bin/env python3
"""Generate K-TripKit icons and the Open Graph image (Pillow)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "src" / "assets" / "img"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(size: int, bold: bool = True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def icon(size: int, pad_ratio: float = 0.0) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = round(size * pad_ratio)
    box = (pad, pad, size - pad - 1, size - pad - 1)
    radius = round((size - 2 * pad) * 0.24)
    top, bottom = (255, 75, 92), (255, 138, 61)
    grad = Image.new("RGBA", (1, size), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(size):
        gd.point((0, y), lerp(top, bottom, y / max(1, size - 1)) + (255,))
    grad = grad.resize((size, size))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius=radius, fill=255)
    img.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(img)
    inner = round((size - 2 * pad) * 0.30)
    d.ellipse((size - pad - inner - round(size * .10), pad + round(size * .10),
               size - pad - round(size * .10), pad + round(size * .10) + inner),
              fill=(255, 255, 255, 60))
    f = font(round((size - 2 * pad) * 0.62), True)
    txt = "K"
    bb = d.textbbox((0, 0), txt, font=f)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((size - w) / 2 - bb[0], (size - h) / 2 - bb[1] - size * 0.01), txt, font=f, fill=(255, 255, 255, 255))
    return img


def og() -> Image.Image:
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (13, 18, 32))
    d = ImageDraw.Draw(img)
    # soft coral glow
    glow = Image.new("RGB", (W, H), (13, 18, 32))
    gd = ImageDraw.Draw(glow)
    for r in range(520, 0, -12):
        a = int(60 * (1 - r / 520) ** 2)
        gd.ellipse((W - 260 - r, -180 - r, W - 260 + r, -180 + r), fill=(13 + a, 18 + int(a * .3), 32 + int(a * .4)))
    img = Image.blend(img, glow, 0.55)
    d = ImageDraw.Draw(img)
    # grid
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 0), width=1)
    # brand mark
    mark = icon(96, 0.0)
    img.paste(mark, (72, 64), mark)
    d.text((186, 78), "K-TripKit", font=font(42), fill=(255, 255, 255))
    d.text((188, 126), "KOREA TRAVEL TOOLS · 4 LANGUAGES", font=font(19), fill=(255, 160, 168))
    # headline
    d.text((72, 246), "Korea,", font=font(104), fill=(255, 255, 255))
    d.text((72, 356), "Unlocked.", font=font(104), fill=(255, 196, 77))
    d.text((76, 496), "Ticket clock · Venues & last trains · Tax refund · Transit cards",
           font=font(28, False), fill=(206, 210, 220))
    d.text((76, 556), "ktripkit.com", font=font(24), fill=(255, 120, 130))
    # coral underline
    d.rounded_rectangle((72, 216, 232, 224), radius=4, fill=(255, 75, 92))
    return img


def svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="K-TripKit">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#ff4b5c"/><stop offset="1" stop-color="#ff8a3d"/></linearGradient></defs>
<rect x="2" y="2" width="60" height="60" rx="15" fill="url(#g)"/>
<circle cx="46" cy="17" r="7" fill="#ffffff" opacity=".22"/>
<text x="32" y="45" text-anchor="middle" font-family="system-ui,Segoe UI,Arial,sans-serif"
 font-weight="900" font-size="38" fill="#ffffff">K</text></svg>
"""


def main() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    for size in (512, 192, 180):
        icon(size).save(IMG / f"icon-{size}.png")
    icon(512, 0.10).save(IMG / "icon-maskable-512.png")
    (IMG / "icon.svg").write_text(svg())
    og().save(IMG / "og.png", optimize=True)
    print("assets written to", IMG)


if __name__ == "__main__":
    main()
