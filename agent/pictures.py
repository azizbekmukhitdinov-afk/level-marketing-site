#!/usr/bin/env python3
"""Small WebP copies (400 and 800 px) of our own pictures, so that lists of articles stay light.

Run after a new picture appears in static/img/blog or static/img/cases (new.py save does it by itself):
  ~/video-tools/venvpw/bin/python agent/pictures.py
Without the copies the site still works: it shows the full picture. Needs Pillow, so not the system python.
"""
import json
from pathlib import Path

from PIL import Image, ImageOps

STATIC = Path(__file__).resolve().parent.parent / "static"
INDEX = STATIC / "p" / "own.json"       # picture -> [width, height]; build.py reads it


def main():
    own = json.loads(INDEX.read_text())
    done = 0
    for f in [*(STATIC / "img" / "blog").rglob("*.jpg"), *(STATIC / "img" / "cases").rglob("*.jpg")]:
        key, stem = "/" + str(f.relative_to(STATIC)), str(f.with_suffix(""))
        if key in own and Path(stem + "-s.webp").exists() and Path(stem + "-m.webp").exists() and Path(stem + "-m.webp").stat().st_mtime >= f.stat().st_mtime - 1:
            continue
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        w, h = im.size
        for suffix, width, quality in (("-s", 400, 66), ("-m", 800, 68)):
            small = im if w <= width else im.resize((width, round(h * width / w)), Image.LANCZOS)
            small.save(f"{stem}{suffix}.webp", quality=quality, method=5)
        own[key] = [w, h]
        done += 1
    own = {k: v for k, v in sorted(own.items()) if (STATIC / k.lstrip("/")).exists()}
    INDEX.write_text(json.dumps(own, separators=(",", ":")) + "\n")
    print(f"{done} new, {len(own)} pictures in all")


if __name__ == "__main__":
    main()
