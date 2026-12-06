"""SWK "film" grade for exterior photos.

Matches the look of Keith's Fujifilm (DSCF) shots from Versailles:
darker midtones, rolled-off highlights, deep but not crushed shadows,
muted saturation, a warm cast in the highlights, cool shadows and a
fine grain.

Usage:
  python3 tools/film_grade.py IN.jpg [IN2.jpg ...] --out DIR   # write graded copies to DIR
  python3 tools/film_grade.py IN.jpg --inplace                  # overwrite (originals kept in images/_originals/)
  python3 tools/film_grade.py IN.jpg --compare DIR              # write side-by-side before/after
  --strength 0.0-1.0 blends the grade with the original (default 1.0)
"""
import argparse
import os
import shutil
import sys

import numpy as np
from PIL import Image

ORIGINALS = "images/_originals"


def grade(img, strength=1.0, seed=7):
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0

    # 1. Exposure: pull midtones down (gamma) without touching black/white points.
    x = a ** 1.7

    # 2. Tone curve: gentle S for depth, highlights rolled off to ~0.92, blacks lifted a hair.
    s = x * x * (3 - 2 * x)            # smoothstep S-curve
    x = 0.45 * x + 0.55 * s
    x = 0.025 + x * (0.93 - 0.025)

    # 3. Muted colour: pull saturation toward luminance, more for greens/blues.
    lum = (0.299 * x[..., 0] + 0.587 * x[..., 1] + 0.114 * x[..., 2])[..., None]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    cool = np.clip((np.maximum(g, b) - r) * 3, 0, 1)[..., None]   # greens/blues
    desat = 0.66 - 0.10 * cool
    x = lum + (x - lum) * desat

    # 4. Split tone: warm highlights, slightly cool/teal shadows.
    hi = np.clip((lum - 0.45) / 0.55, 0, 1)
    lo = np.clip((0.45 - lum) / 0.45, 0, 1)
    x = x + hi * np.array([0.030, 0.012, -0.025]) + lo * np.array([-0.012, 0.004, 0.010])

    # 5. Fine luminance grain, strongest in midtones.
    rng = np.random.default_rng(seed)
    grain = rng.normal(0, 0.018, x.shape[:2])[..., None]
    x = x + grain * (1 - np.abs(lum - 0.5) * 1.6).clip(0.2, 1)

    x = np.clip(x, 0, 1)
    if strength < 1:
        x = a + (x - a) * strength
    return Image.fromarray((x * 255 + 0.5).astype(np.uint8))


def save_like(src_path, im, dst_path):
    ext = os.path.splitext(dst_path)[1].lower()
    if ext == ".webp":
        im.save(dst_path, quality=82, method=6)
    elif ext == ".png":
        im.save(dst_path, optimize=True)
    else:
        im.save(dst_path, quality=84, optimize=True, progressive=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("files", nargs="+")
    p.add_argument("--out")
    p.add_argument("--inplace", action="store_true")
    p.add_argument("--compare")
    p.add_argument("--strength", type=float, default=1.0)
    args = p.parse_args()

    for f in args.files:
        src = Image.open(f)
        icc = src.info.get("icc_profile")
        g = grade(src, args.strength)
        if args.compare:
            os.makedirs(args.compare, exist_ok=True)
            before = src.convert("RGB")
            w, h = before.size
            sbs = Image.new("RGB", (w * 2 + 20, h), (240, 236, 228))
            sbs.paste(before, (0, 0))
            sbs.paste(g, (w + 20, 0))
            sbs.save(os.path.join(args.compare, os.path.basename(f).rsplit(".", 1)[0] + "-compare.jpg"), quality=88)
        if args.out:
            os.makedirs(args.out, exist_ok=True)
            save_like(f, g, os.path.join(args.out, os.path.basename(f)))
        if args.inplace:
            backup = os.path.join(ORIGINALS, os.path.relpath(f, "images"))
            if not os.path.exists(backup):
                os.makedirs(os.path.dirname(backup), exist_ok=True)
                shutil.copy2(f, backup)
                base = Image.open(f)
            else:
                base = Image.open(backup)   # always grade from the original, never re-grade
            save_like(f, grade(base, args.strength), f)
        print("graded", f, file=sys.stderr)


if __name__ == "__main__":
    main()
