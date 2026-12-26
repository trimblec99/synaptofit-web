"""App screenshots for the website: python _tools/make_screenshots.py

Originals stay private in ../synaptofit-docs/marketing/website-screenshots/.
Crops off the phone's notification bar and navigation bar (S928B, 1440 x 3120),
shrinks, drops the photo details (EXIF) and writes shots/*.webp.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / 'synaptofit-docs' / 'marketing' / 'website-screenshots'
TOP, BOTTOM = 142, 2934
SHOTS = {
    'dashboard': 'dashboard',
    'workout-superset': 'workout',
    'food': 'food',
    'workout-graph': 'graph',
    'weekly-report-14dec': 'report',
}

for src, out in SHOTS.items():
    im = Image.open(SRC / f'{src}.jpg').convert('RGB')
    if im.size != (1440, 3120):
        raise SystemExit(f'{src}: expected 1440 x 3120, got {im.size}')
    im = im.crop((0, TOP, 1440, BOTTOM)).resize((640, 1241), Image.LANCZOS)
    dest = ROOT / 'shots' / f'{out}.webp'
    im.save(dest, 'WEBP', quality=84, method=6)
    print(dest.name, im.size, dest.stat().st_size // 1024, 'KB')
