#!/usr/bin/env python3
"""Drop a clearly labelled placeholder at every Paris photo slot that has no photo yet.

Each placeholder says PHOTO TO COME and names the shot, so it can't be mistaken for a
real image. Replace with Keith's photos (same filenames) before the branch is merged.
    python3 tools/paris_placeholders.py          # create missing placeholders
    python3 tools/paris_placeholders.py --list   # print the shot list
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from paris_data import PHOTOS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MARK = ROOT / "images/hotels/.paris-placeholders"  # list of files that are still placeholders


def font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def make(path, label):
    im = Image.new("RGB", (1400, 934), (233, 227, 214))
    d = ImageDraw.Draw(im)
    d.rectangle([30, 30, 1369, 903], outline=(131, 98, 41), width=4)
    d.text((700, 400), "PHOTO TO COME", fill=(131, 98, 41), font=font(72), anchor="mm")
    d.text((700, 500), label, fill=(101, 102, 92), font=font(38), anchor="mm")
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, quality=70)


def main():
    made = []
    for d, names in PHOTOS.items():
        for n in names:
            p = ROOT / "images/hotels" / d / f"{n}.jpg"
            rel = str(p.relative_to(ROOT))
            if "--list" in sys.argv:
                print(rel)
                continue
            if not p.exists():
                make(p, f"{d} / {n}")
                made.append(rel)
    if made:
        old = MARK.read_text().split() if MARK.exists() else []
        MARK.write_text("\n".join(sorted(set(old + made))) + "\n")
        print(f"{len(made)} placeholders created")


if __name__ == "__main__":
    main()
