"""Draw a periscope view mask: clear windows in a black surround.

Usage: python -I mask_texture.py <driver|observer> <output.png>

  driver    three equal periscope slits side by side (driver's hatch); the centre one is fully
            on screen, the outer ones run off the screen edges
  observer  one large periscope slit (front and rear observers)

The mask is drawn in screen proportions (16:9) and stretched to a square texture; the optics
plane in mask_p3d.py maps it back onto the screen. Convert the PNG with
`hemtt utils paa convert` to addons/type87/data/t87_optics_<layout>_ca.paa.
"""
import sys

import numpy as np
from PIL import Image

W, H = 2048, 1152
SIZE = 2048

# Windows as fractions of the screen: (left, right, top, bottom). Wide slits like real
# periscope glass, about 2.6:1 on a 16:9 screen; windows may reach past the screen edge.
LAYOUTS = {
    "driver": [(-0.19, 0.25, 0.35, 0.65), (0.28, 0.72, 0.35, 0.65), (0.75, 1.19, 0.35, 0.65)],
    "observer": [(0.20, 0.80, 0.295, 0.705)],
}
RADIUS = 0.025
FEATHER = 0.012    # soft outer edge
SHADE_FROM = 0.55  # where the darkening towards the window edge starts (0 centre, 1 edge)
SHADE_ALPHA = 0.45 # how dark the window edge gets


def rounded_rect_sdf(x, y, x0, x1, y0, y1, r):
    """Signed distance to a rounded rectangle (negative inside)."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    hx, hy = (x1 - x0) / 2 - r, (y1 - y0) / 2 - r
    dx, dy = np.abs(x - cx) - hx, np.abs(y - cy) - hy
    outside = np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))
    inside = np.minimum(np.maximum(dx, dy), 0)
    return outside + inside - r


def smoothstep(e0, e1, v):
    t = np.clip((v - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def main(layout, out):
    # Distances in units of screen height so the edges look the same horizontally and vertically.
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    x, y = xs / H, ys / H
    aspect = W / H
    alpha = np.ones((H, W), np.float32)
    for left, right, top, bottom in LAYOUTS[layout]:
        x0, x1 = left * aspect, right * aspect
        sd = rounded_rect_sdf(x, y, x0, x1, top, bottom, RADIUS)
        clear = smoothstep(0, FEATHER, -sd)
        # Superellipse distance: a smooth falloff that follows the rectangle without mitre lines.
        cx, cy, hw, hh = (x0 + x1) / 2, (top + bottom) / 2, (x1 - x0) / 2, (bottom - top) / 2
        r = ((np.abs(x - cx) / hw) ** 4 + (np.abs(y - cy) / hh) ** 4) ** 0.25
        shade = SHADE_ALPHA * smoothstep(SHADE_FROM, 1.0, r)
        alpha = np.minimum(alpha, 1 - clear * (1 - shade))
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[..., 3] = (alpha * 255 + 0.5).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").resize((SIZE, SIZE), Image.LANCZOS).save(out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
