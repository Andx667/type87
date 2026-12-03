"""Draw a periscope view mask (clear windows in a black surround) or a gunner reticle.

Usage: python -I mask_texture.py <driver|observer|gunner_w|gunner_n|commander_w|commander_n> <output.png>

  driver    three equal periscope slits side by side (driver's hatch); the centre one is fully
            on screen, the outer ones run off the screen edges
  observer  one large periscope slit (front and rear observers)
  gunner_w  real gunner sight, low power (3x): round eyepiece, aim chevron, lead ticks
  gunner_n  the same at high power (8x)
  commander_w, commander_n  the same reticle for the real commander's 5x and 12x

The reticle's mil marks are only right at the zoom they are drawn for (RETICLES, `fov` must
match the sight's `initFov`). They assume the game's fov is the tangent of half the vertical
view angle (profile `fovTop`); check in game against an object of known size.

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
# Gunner reticles: the zoom they are drawn for, and the lead tick spacing in mils.
RETICLES = {
    "gunner_w": {"fov": 0.25 / 3, "tick": 10},
    "gunner_n": {"fov": 0.25 / 8, "tick": 5},
    "commander_w": {"fov": 0.25 / 5, "tick": 5},
    "commander_n": {"fov": 0.25 / 12, "tick": 2},
}
EYEPIECE = 0.46  # eyepiece radius, fraction of the screen height
LINE = 0.0022    # reticle line half-width, fraction of the screen height
MIL = 2 * np.pi / 6400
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


def segment_sdf(x, y, ax, ay, bx, by):
    """Distance to the line segment a-b."""
    px, py, dx, dy = x - ax, y - ay, bx - ax, by - ay
    t = np.clip((px * dx + py * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(px - t * dx, py - t * dy)


def reticle(fov, tick):
    """Alpha of a round eyepiece with an aim chevron and lead ticks, in screen-height units."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    x, y = xs / H - W / H / 2, ys / H - 0.5  # centre 0, y down
    m = MIL / (2 * np.arctan(fov))  # one mil in screen heights
    reach = EYEPIECE / m           # eyepiece radius in mils
    # Segments in screen heights (x right, y down), so both zooms look alike; only the tick
    # spacing is in mils. Chevron apex on the aim point, the horizontal line at the apex's
    # height with a gap round the chevron, a tick above it every `tick` mils.
    segs = [(0, 0, -0.02, 0.02), (0, 0, 0.02, 0.02)]
    for side in (-1, 1):
        segs.append((side * 0.045, 0, side * EYEPIECE, 0))
        for i, t in enumerate(np.arange(tick, reach, tick)):
            if t * m > 0.05 and t * m < EYEPIECE - 0.03:
                segs.append((side * t * m, 0, side * t * m, -(0.022 if i % 2 else 0.012)))
    segs.append((0, 0.045, 0, EYEPIECE))  # vertical line below, for holding over and under
    d = np.full((H, W), np.inf, np.float32)
    for ax, ay, bx, by in segs:
        d = np.minimum(d, segment_sdf(x, y, ax, ay, bx, by))
    lines = 1 - smoothstep(LINE * 0.5, LINE * 1.5, d)
    r = np.hypot(x, y)
    surround = smoothstep(EYEPIECE - 0.012, EYEPIECE, r)
    shade = SHADE_ALPHA * smoothstep(EYEPIECE * SHADE_FROM, EYEPIECE, r)
    return np.maximum(np.maximum(lines, surround), shade)


def main(layout, out):
    if layout in RETICLES:
        alpha = reticle(**RETICLES[layout])
        rgba = np.zeros((H, W, 4), np.uint8)
        rgba[..., 3] = (alpha * 255 + 0.5).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").resize((SIZE, SIZE), Image.LANCZOS).save(out)
        return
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
