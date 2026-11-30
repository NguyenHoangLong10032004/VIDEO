"""Chụp các file SVG/HTML thành PNG bằng Chromium. python3 chup.py <file> <png> <w> <h> [...]"""
import sys, pathlib
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
jobs = [args[i:i + 4] for i in range(0, len(args), 4)]
with sync_playwright() as p:
    b = p.chromium.launch()
    for src, dst, w, h in jobs:
        pg = b.new_page(viewport={'width': int(w), 'height': int(h)})
        pg.goto(pathlib.Path(src).resolve().as_uri())
        pg.wait_for_timeout(300)
        pg.screenshot(path=dst, omit_background=False)
        pg.close()
    b.close()
print('chup', len(jobs))
