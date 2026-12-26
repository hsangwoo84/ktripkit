#!/usr/bin/env python3
"""Build the Pagefind (MIT) search bundle into public/pagefind/.

    python3 tools/search_index.py          # index public/ (run after tools/build.py)
    python3 tools/search_index.py --stats  # print the current bundle stats

Pagefind runs at build time, so the site stays static with zero server cost.
Indexing rules:

- Only elements inside <main data-pagefind-body> are indexed (Pagefind skips
  every page without the attribute). The search page, 404, root chooser and
  feedback form therefore stay out of the index; the footer/header/nav are
  excluded by the body scope.
- Pagefind keeps one index per <html lang> (en, es, id, ja, zh-hant, zh-hans,
  ko). In the browser pagefind.js reads the same attribute, so /ko/search/
  only ever returns Korean pages.
- x86_64 extended binary (CJK segmentation for Japanese and Chinese) is
  fetched once by tools/fetch_pagefind.sh into .tmp/pfbin/.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
BUNDLE_NAME = "pagefind"
PAGEFIND_VERSION = "1.6.0"

# Page chrome inside <main> that is not article content (Pagefind already
# skips <nav>, <footer>, <form>, <script>). Keeps excerpts on the page's own
# words instead of related-card titles or partner cards.
EXCLUDE = ",".join([
    ".related", ".sources-block", ".disclaimer", ".aff", ".aff-note",
    ".share-row", ".tool-cta", ".blog-landing", ".article-toc", ".toc",
    ".course-finder", ".book", ".home-feedback", ".ameta", ".blog-badge",
])

# Pagefind always emits its ready-made UI bundles; this site draws its own
# search page with the core API and style.css, so the unused ~480 KB of UI
# scripts/styles are dropped from the bundle.
PRUNE = (
    "pagefind-ui.js", "pagefind-ui.css",
    "pagefind-modular-ui.js", "pagefind-modular-ui.css",
    "pagefind-component-ui.js", "pagefind-component-ui.css",
    "pagefind-highlight.js",
)


def find_binary() -> list[str]:
    """Return the command prefix that runs the Pagefind CLI."""
    env = os.environ.get("PAGEFIND_BIN")
    candidates: list[str] = []
    if env:
        candidates.append(env)
    candidates.append(str(ROOT / ".tmp" / "pfbin" / "pagefind_extended"))
    on_path = shutil.which("pagefind")
    if on_path:
        candidates.append(on_path)
    for cand in candidates:
        if cand and Path(cand).is_file():
            return [cand]
    if shutil.which("npx"):
        return ["npx", "--yes", f"pagefind@{PAGEFIND_VERSION}"]
    raise FileNotFoundError(
        "Pagefind CLI not found. Run tools/fetch_pagefind.sh (downloads the "
        "extended binary to .tmp/pfbin/) or set PAGEFIND_BIN.")


def bundle_stats(bundle: Path | None = None) -> dict:
    bundle = bundle or (PUBLIC / BUNDLE_NAME)
    entry = bundle / "pagefind-entry.json"
    if not entry.is_file():
        raise FileNotFoundError(f"no Pagefind bundle at {bundle}")
    data = json.loads(entry.read_text(encoding="utf-8"))
    files = [p for p in bundle.rglob("*") if p.is_file()]
    langs = {k: int(v.get("page_count", 0)) for k, v in data.get("languages", {}).items()}
    return {
        "version": data.get("version", "?"),
        "languages": langs,
        "pages": sum(langs.values()),
        "files": len(files),
        "bytes": sum(p.stat().st_size for p in files),
    }


def build_index(public_dir: Path = PUBLIC, quiet: bool = True) -> dict:
    public_dir = Path(public_dir)
    if not public_dir.is_dir():
        raise FileNotFoundError(f"site not built: {public_dir} missing")
    cmd = find_binary() + [
        "--site", str(public_dir),
        "--output-subdir", BUNDLE_NAME,
        "--max-fragments", "24",
        "--exclude-selectors", EXCLUDE,
    ]
    if quiet:
        cmd.append("--quiet")
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError((res.stderr or res.stdout or "pagefind failed").strip()[:600])
    bundle = public_dir / BUNDLE_NAME
    for name in PRUNE:
        p = bundle / name
        if p.exists():
            p.unlink()
    return bundle_stats(bundle)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stats", action="store_true", help="print bundle stats only")
    args = ap.parse_args()
    try:
        if args.stats:
            st = bundle_stats()
        else:
            st = build_index(PUBLIC, quiet=False)
    except Exception as ex:  # noqa: BLE001
        print(f"error: {ex}", file=sys.stderr)
        return 1
    print(f"pagefind {st['version']} · {st['pages']} pages · {st['files']} files · "
          f"{st['bytes'] / 1048576:.2f} MB")
    for lang, n in st["languages"].items():
        print(f"  {lang:8} {n} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
