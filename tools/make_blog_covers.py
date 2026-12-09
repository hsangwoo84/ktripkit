#!/usr/bin/env python3
"""Blog featured covers — 16:9 WebP (under 80 KB) plus a 1200×630 OG JPEG.

Originals are text-free editorial illustrations generated with the `images`
command and kept in `design/blog-covers/<slug>.png` (not deployed).

    python3 tools/make_blog_covers.py            # every original
    python3 tools/make_blog_covers.py <slug>     # one post

Output (committed, copied to public/ by build.py):
    src/assets/blog/<slug>-cover.webp      1600×900, quality tuned to <80 KB
    public/assets/blog/<slug>-cover-og.jpg    1200×630, og:image / Twitter card
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "design" / "blog-covers"
OUT = ROOT / "src" / "assets" / "blog"
MAX_BYTES = 79_000
SIZES = {"webp": (1600, 900), "og": (1200, 630)}


def cover(slug: str) -> None:
    src = SRC / f"{slug}.png"
    if not src.exists():
        raise SystemExit(f"missing original: {src}")
    base = Image.open(src).convert("RGB")

    # Detail-heavy art can miss the byte budget at 1600 px; step the width down
    # rather than pushing quality below ~46, which shows banding on gradients.
    best = None
    for width, height in (SIZES["webp"], (1440, 810), (1280, 720), (1180, 664),
                          (1024, 576), (960, 540)):
        im = ImageOps.fit(base, (width, height), method=Image.LANCZOS, centering=(0.5, 0.5))
        for q in (82, 78, 74, 70, 66, 62, 58, 52, 48, 44):
            buf = io.BytesIO()
            im.save(buf, format="WEBP", quality=q, method=6)
            best = (q, buf.getvalue(), width, height)
            if len(best[1]) <= MAX_BYTES:
                break
        if len(best[1]) <= MAX_BYTES:
            break
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{slug}-cover.webp").write_bytes(best[1])

    og = ImageOps.fit(Image.open(src).convert("RGB"), SIZES["og"], method=Image.LANCZOS)
    og.save(OUT / f"{slug}-cover-og.jpg", format="JPEG", quality=82, optimize=True, progressive=True)
    print(f"  {slug:<52} webp {best[2]}×{best[3]} q{best[0]:>2} {len(best[1]) / 1024:6.1f} KB"
          f"  + og.jpg {SIZES['og'][0]}×{SIZES['og'][1]}")


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    slugs = args or [p.stem for p in sorted(SRC.glob("*.png"))]
    for slug in slugs:
        cover(slug)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
