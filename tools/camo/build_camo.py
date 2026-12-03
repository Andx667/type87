"""Build the Type 87's paint schemes from the Sketchfab base colour textures.

Usage: python -I build_camo.py <repo_dir> <output_dir>

Reads the download's glTF base colour maps (source/textures, 4096 px) and the baked pattern noise
(source/camo, from bake_noise.py) and writes <set>_<scheme>_co.png per SCHEMES at the size of the
other _co maps (2048 px), to be converted to PAA with ImageToPAA. The JGSDF scheme with markings is
the download's texture itself (convert_textures.py), and so is the plain scheme's wheel set, which
has no markings.

Markings: the flags and the Japanese lettering on the turret sides, the "脅威" lettering on the hull
and two small inscriptions are painted into the texture. MARKINGS lists a box around each (pixels of
the 4096 px source, found by hand); inside the box, the letters (lighter and greyer than the paint)
and the flag (white field, red disc) are masked and filled from the surrounding paint, with the
paint's grain copied from a clean spot nearby so the patch doesn't look smooth.

Repainting: the download's paint is a two-tone camouflage (green and tan) with dirt, wear and mud
painted over it. Each pixel is placed on the line between the two paint colours (in Lab): its
distance from the line says how much of it is paint, its position along the line which paint it
was (pixels on the old camouflage's edges are in between). The new colour keeps the pixel's
difference to its old paint colour (lightness fully, colour at COLOUR_DETAIL), so dirt, scratches
and shading stay; mud, rust, bare metal and the dark undersides aren't paint and stay as they are.
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image

SETS = {
    "Material_Main": "t87_hull1",
    "Material.004": "t87_hull2",
    "Material.005": "t87_wheels",
}

MARKINGS = {  # source set: boxes (x0, y0, x1, y1)
    "Material_Main": [
        (136, 1797, 171, 1846),  # 脅威
        (2233, 3086, 2275, 3143),
        (3099, 3425, 3141, 3481),
        (2255, 3845, 2297, 3901),
        (2910, 3969, 2952, 4024),
    ],
    "Material.004": [
        (222, 1444, 304, 1650),  # turret: flag, 健闘 and the line beside it
        (64, 1818, 152, 2048),  # turret, other side
        (22, 1640, 64, 1687),  # 脅 (split over two UV islands)
        (645, 1920, 685, 1962),
        (1790, 2371, 1872, 2432),  # handwritten て and a stroke below it
        (2046, 2947, 2088, 3016),  # vertical inscription
    ],
}

OUT_SIZE = 2048
NOISE_SETS = ["t87_hull1", "t87_hull2"]  # sets with baked pattern noise; the others take the first colour

# colours are sRGB; a pattern is a list of (colour, noise channel, share of the area); later
# entries are painted over earlier ones, the first one covers everything
SCHEMES = {
    "plain": None,  # the JGSDF scheme without the markings
    "woodland": [  # after the US MERDC "summer verdant" scheme: green, field drab, sand, black
        ((78, 90, 58), None, 1.0),
        ((108, 92, 66), 0, 0.45),
        ((160, 140, 104), 1, 0.12),
        ((42, 42, 38), 2, 0.09),
    ],
    "green": [((84, 94, 64), None, 1.0)],
    "desert": [((176, 150, 112), None, 1.0)],
}

PAINT_SPREAD = 8.0  # Lab a/b distance from the paint line at which a pixel is mostly not paint
COLOUR_DETAIL = 0.5
RING = 12  # px around a box sampled for the paint colour
GRAIN_OFFSETS = [(dx, dy) for d in (90, 140, 200) for dx, dy in ((0, -d), (0, d), (-d, 0), (d, 0))]


def marking_mask(img, box):
    x0, y0, x1, y1 = box
    region = img[y0:y1, x0:x1].astype(np.float32)
    ring = img[y0 - RING:y1 + RING, x0 - RING:x1 + RING].astype(np.float32).copy()
    ring[RING:-RING, RING:-RING] = np.nan
    paint = np.nanmedian(ring.reshape(-1, 3), axis=0)
    lum = region.mean(-1)
    mx, mn = region.max(-1), region.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1)
    paint_sat = (paint.max() - paint.min()) / max(paint.max(), 1)
    # letters and the flag's field: much greyer than the paint and not darker (on the tan paint
    # they are barely lighter)
    letters = (sat < paint_sat * 0.55) & (lum > paint.mean() + 5)
    red = (region[..., 0] - region[..., 1] > 25) & (region[..., 0] - region[..., 2] > 25) & (region[..., 0] > 80)
    mask = (letters | red).astype(np.uint8)
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=3)
    full = np.zeros(img.shape[:2], np.uint8)
    full[y0:y1, x0:x1] = mask
    return full


def fill(img, mask, box):
    """Inpaint the mask, then add the grain of the clean spot whose colour fits best."""
    smooth = cv2.inpaint(img, mask, 4, cv2.INPAINT_TELEA).astype(np.float32)
    blurred = cv2.GaussianBlur(img, (0, 0), 3).astype(np.float32)
    grain = img.astype(np.float32) - blurred
    x0, y0, x1, y1 = box
    m = mask[y0:y1, x0:x1] > 0
    best = None
    for dx, dy in GRAIN_OFFSETS:
        sx0, sy0, sx1, sy1 = x0 + dx, y0 + dy, x1 + dx, y1 + dy
        if sx0 < 0 or sy0 < 0 or sx1 > img.shape[1] or sy1 > img.shape[0]:
            continue
        if mask[sy0:sy1, sx0:sx1].any():
            continue
        diff = np.abs(blurred[sy0:sy1, sx0:sx1][m] - smooth[y0:y1, x0:x1][m]).mean()
        if best is None or diff < best[0]:
            best = (diff, dx, dy)
    out = smooth
    if best is not None:
        _, dx, dy = best
        out[y0:y1, x0:x1] += grain[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
    result = img.copy()
    result[mask > 0] = np.clip(out[mask > 0], 0, 255).astype(np.uint8)
    return result


def remove_markings(img, boxes):
    for box in boxes:
        img = fill(img, marking_mask(img, box), box)
    return img


def to_lab(rgb):
    return cv2.cvtColor(rgb.astype(np.float32) / 255.0, cv2.COLOR_RGB2LAB)


def from_lab(lab):
    return np.clip(cv2.cvtColor(lab.astype(np.float32), cv2.COLOR_LAB2RGB) * 255.0 + 0.5, 0, 255).astype(np.uint8)


def paint_colours(img):
    """Median Lab colour of the green and the tan paint."""
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    h, sat, val = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    lab = to_lab(img)
    green = (h >= 55) & (h <= 85) & (sat >= 40) & (sat <= 110) & (val >= 80) & (val <= 150)
    tan = (h >= 4) & (h <= 18) & (sat >= 55) & (sat <= 105) & (val >= 120) & (val <= 190)
    return np.median(lab[green], axis=0), np.median(lab[tan], axis=0)


def pattern(colours, noise, size):
    """Per pixel target colour (Lab) from the scheme's pattern and the baked noise."""
    target = np.empty((size, size, 3), np.float32)
    target[:] = to_lab(np.array([[colours[0][0]]], np.uint8))[0, 0]
    if noise is None:
        return target
    valid = noise.max(-1) > 0  # outside the UV islands and their bleed the bake is black
    for colour, channel, share in colours[1:]:
        threshold = np.quantile(noise[..., channel][valid], 1.0 - share)
        target[noise[..., channel] > threshold] = to_lab(np.array([[colour]], np.uint8))[0, 0]
    return target


def repaint(img, colours, noise):
    lab = to_lab(img)
    green, tan = paint_colours(img)
    axis = tan[1:] - green[1:]
    t = ((lab[..., 1:] - green[1:]) @ axis) / (axis @ axis)
    t = np.clip(t, 0.0, 1.0)[..., None]
    old = green + t * (tan - green)
    dist = np.linalg.norm(lab[..., 1:] - old[..., 1:], axis=-1)
    # dark pixels (undersides, interior, deep shadow) aren't paint even if their hue fits
    dark = np.clip((lab[..., 0] - (old[..., 0] - 35.0)) / 15.0, 0.0, 1.0)
    # nor are grey ones (bare metal on worn edges), although grey lies close to the paint line
    chroma = np.clip((np.linalg.norm(lab[..., 1:], axis=-1) - 4.0) / 6.0, 0.0, 1.0)
    weight = (np.exp(-0.5 * (dist / PAINT_SPREAD) ** 2) * dark * chroma)[..., None]
    target = pattern(colours, noise, img.shape[0])
    new = np.empty_like(lab)
    new[..., 0] = target[..., 0] + (lab[..., 0] - old[..., 0])
    new[..., 1:] = target[..., 1:] + COLOUR_DETAIL * (lab[..., 1:] - old[..., 1:])
    return from_lab(lab + weight * (new - lab))


def load_noise(repo, arma_name, size):
    path = os.path.join(repo, "source", "camo", arma_name + "_noise.png")
    if arma_name not in NOISE_SETS:
        return None
    noise = cv2.imread(path, cv2.IMREAD_UNCHANGED)[..., ::-1].astype(np.float32) / 65535.0
    return cv2.resize(noise, (size, size), interpolation=cv2.INTER_LINEAR)


def main():
    repo, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for gltf_name, arma_name in SETS.items():
        path = os.path.join(repo, "source", "textures", gltf_name + "_baseColor.png")
        img = np.asarray(Image.open(path).convert("RGB")).copy()
        img = remove_markings(img, MARKINGS.get(gltf_name, []))
        noise = load_noise(repo, arma_name, img.shape[0])
        for scheme, colours in SCHEMES.items():
            if colours is None and gltf_name not in MARKINGS:
                continue  # no markings on this set: the plain scheme uses the download's texture
            out = img if colours is None else repaint(img, colours, noise)
            out = Image.fromarray(out).resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)
            out.save(os.path.join(dst, "%s_%s_co.png" % (arma_name, scheme)))
            print(arma_name, scheme)


if __name__ == "__main__":
    main()
