#!/bin/bash
# Installs the kit where its scripts expect it. Expects the repo at /home/claude/college-plan-media
set -e
mkdir -p /home/claude/fm; cp -r /home/claude/college-plan-media/freshly-made/kit/. /home/claude/fm/
cd /home/claude/fm; mkdir -p reel out send ph vid
python3 -c "import playwright,PIL,scipy,numpy,fontTools,brotli" 2>/dev/null || pip install -q --break-system-packages playwright pillow scipy numpy fonttools brotli
python3 -c "from playwright.sync_api import sync_playwright as s
with s() as p: p.chromium.launch().close()" 2>/dev/null || python3 -m playwright install chromium
which ffmpeg montage >/dev/null; python3 gen2.py; echo kit ready
