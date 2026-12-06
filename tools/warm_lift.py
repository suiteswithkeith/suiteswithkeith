"""Warm-and-lift fix for grey, overcast daylight photos (e.g. people in shade).
Usage: python3 tools/warm_lift.py IN.jpg OUT.jpg
Used on images/hotels/cambridge-house/hard-hat-facade.jpg (Dec 2026)."""
import sys, numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255
# 1. White balance: remove the blue-grey cast, lean slightly warm.
l0 = (a @ np.array([0.299, 0.587, 0.114]))[..., None]
w = 1 - np.clip((l0 - 0.7) / 0.25, 0, 1) * 0.8        # keep the sky near neutral
a = a * (1 + w * np.array([0.06, 0.01, -0.07]))
# 2. Lift shadows and midtones (Keith and the hoarding sit in shade).
lum = a @ np.array([0.299, 0.587, 0.114])
lift = 0.22 * (1 - lum) ** 2 * lum * 4          # strongest in the shadows, nothing at white
a = a + lift[..., None]
a = a ** 0.92
# 3. A little contrast back in the mids so it doesn't go flat.
s = a * a * (3 - 2 * a)
a = 0.8 * a + 0.2 * s
# 4. Vibrance: lift muted colours (stone, green hedge) more than strong ones (hi-vis).
lum = (a @ np.array([0.299, 0.587, 0.114]))[..., None]
sat = np.abs(a - lum).max(-1, keepdims=True)
a = lum + (a - lum) * (1 + 0.35 * (1 - np.clip(sat * 3, 0, 1)))
# 5. Warm the grey sky a touch so it reads as soft light, not gloom.
hi = np.clip((lum - 0.75) / 0.25, 0, 1)
a = a + hi * np.array([0.006, 0.003, -0.006])
a = np.clip(a, 0, 1)
Image.fromarray((a * 255 + .5).astype(np.uint8)).save(dst, quality=86, optimize=True, progressive=True)
