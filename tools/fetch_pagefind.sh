#!/usr/bin/env bash
# Fetch the Pagefind 1.6.0 extended CLI (x86_64 Linux, musl static build) into
# .tmp/pfbin/. tools/build.py calls it automatically to index public/ into
# public/pagefind/. The extended build adds CJK word segmentation for the
# Japanese and Chinese pages.
#
#   bash tools/fetch_pagefind.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIR="$ROOT/.tmp/pfbin"
VER="1.6.0"
ASSET="pagefind_extended-v${VER}-x86_64-unknown-linux-musl.tar.gz"
URL="https://github.com/Pagefind/pagefind/releases/download/v${VER}/${ASSET}"

mkdir -p "$DIR"
cd "$DIR"
if [ -x ./pagefind_extended ] && ./pagefind_extended --version | grep -q " ${VER}$"; then
  echo "pagefind_extended ${VER} already present at $DIR"
  exit 0
fi
curl -fsSLO "$URL"
curl -fsSLO "$URL.sha256"
EXPECTED="$(awk '{print $1}' "$ASSET.sha256")"
echo "${EXPECTED}  ${ASSET}" | sha256sum -c -
tar xzf "$ASSET"
./pagefind_extended --version
