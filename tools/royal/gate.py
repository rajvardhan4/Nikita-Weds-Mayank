"""Cuts the two doors out of the closed gate picture: art/door-l.webp and art/door-r.webp. Run from the repository root."""
from PIL import Image
import numpy as np
from scipy import ndimage as nd
c = np.asarray(Image.open('media/36d40897/gate-1080.webp').convert('RGB')).astype(float)
H, W, _ = c.shape
y, x = np.mgrid[:H, :W]
x0, x1, mid, top = 168, 916, 542, 226
r = (x1 - x0) / 2
inside = (x >= x0) & (x <= x1) & ((y > top + r) | (np.hypot(x - mid, y - top - r) <= r + 1))
light = c.mean(2)
warm = c[..., 0] - c[..., 2]
hat = nd.grey_closing(light, 13) - light                      # thin dark things: the olive bars
warm_hat = warm - nd.grey_opening(warm, 13)
bars = np.clip((hat - 8) / 20, 0, 1)
leafy = (y > 1230) & (y < 1425)                               # leaves behind the glass are thin and dark too
line = np.where(leafy, bars * np.clip((warm_hat - 22) / 14, 0, 1), bars)
white = nd.binary_opening((c.min(2) > 239) & (c.max(2) - c.min(2) < 10), iterations=3) & ((y < 1420) | (c[..., 0] > 246))
white = nd.gaussian_filter(nd.binary_dilation(white, iterations=2).astype(float), .7)
crest = np.zeros((H, W)); crest[590:992, 360:726] = 1
k = np.maximum(line, white)
frost = np.array([252, 247, 240.])
a = np.maximum(k, .42)
hexagon = (crest > 0) & (np.abs(x - 542) <= 183) & (np.abs(y - 788) <= 200 - np.abs(x - 542) * .56)
a = np.where(hexagon, 1, a)
rgb = np.where(hexagon[..., None], c, frost * (1 - k[..., None]) + c * k[..., None])
a = a * nd.gaussian_filter(inside.astype(float), .7)
out = Image.fromarray(np.dstack([rgb, a * 255]).clip(0, 255).astype('uint8'), 'RGBA')
for name, box in (('l', (x0 - 2, top - 4, mid, H)), ('r', (mid, top - 4, x1 + 3, H))):
    out.crop(box).save(f'art/door-{name}.webp', quality=86, method=6)
    print(name, box)
