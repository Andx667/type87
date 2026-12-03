"""Render the promo images (Workshop preview and gallery, README banner) into img/.

Run from the repository root:

    python tools/promo/build_promo.py [--percent N] [--samples N] [shot ...]

Opens type87_work.blend in Blender and renders the full-detail parts on open ground (scene.py),
so the images follow model changes. Shots are in shots.json; shots with a "title" get the mod
name drawn on, shots with a "paa" are written as that PAA for mod.cpp (logo and picture; the
transparent logo also as docs/icon.png for the docs site), shots with a "jpg" are written to
that path instead of img/ (the editor preview). --percent and --samples make quick test renders.
Needs Blender, Arma 3 Tools (ImageToPAA) and Pillow; the title font is Windows' Bahnschrift.
"""

import argparse
import json
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IMG = os.path.join(ROOT, "img")
BLEND = os.path.join(ROOT, "type87_work.blend")
BLENDER = os.environ.get("BLENDER", r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe")
A3_TOOLS = os.environ.get("A3_TOOLS", r"E:\SteamLibrary\steamapps\common\Arma 3 Tools")
IMAGE_TO_PAA = os.path.join(A3_TOOLS, "ImageToPAA", "ImageToPAA.exe")
FONT = r"C:\Windows\Fonts\bahnschrift.ttf"
TITLE, SUBTITLE = "TYPE 87 RCV", "JGSDF reconnaissance and patrol vehicle"


def render(name, scene, shot, tmp, overrides):
    job = dict(scene, **shot, **overrides, out=os.path.join(tmp, f"{name}.png"))
    path = os.path.join(tmp, f"{name}.json")
    with open(path, "w") as f:
        json.dump(job, f)
    result = subprocess.run(
        [BLENDER, "--background", BLEND, "--python-exit-code", "1", "--python", os.path.join(HERE, "scene.py"), "--", path],
        capture_output=True, text=True, timeout=3000,
    )
    if result.returncode != 0 or not os.path.isfile(job["out"]):
        print(result.stdout[-4000:], result.stderr[-4000:])
        raise RuntimeError(f"Blender render failed: {name}")
    return Image.open(job["out"]).convert("RGBA")


def to_paa(src, dst):
    subprocess.run([IMAGE_TO_PAA, src, dst], check=True, capture_output=True, timeout=300)
    if not os.path.isfile(dst) or os.path.getsize(dst) < 100:
        raise RuntimeError(f"PAA conversion failed: {src}")
    print(os.path.relpath(dst, ROOT), round(os.path.getsize(dst) / 1e6, 2), "MB")


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def fade(image, side, length, strength):
    # Darken towards one edge so the title stays readable
    width, height = image.size
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)
    steps = int((height if side == "bottom" else width) * length)
    for i in range(steps):
        alpha = int(255 * strength * (1 - i / steps) ** 1.6)
        line = [(0, height - 1 - i), (width, height - 1 - i)] if side == "bottom" else [(i, 0), (i, height)]
        draw.line(line, fill=alpha)
    black = Image.new("RGBA", image.size, (0, 0, 0, 255))
    black.putalpha(mask)
    image.alpha_composite(black)


def title(image, spec):
    fade(image, spec["fade"], spec["fade_length"], spec["fade_strength"])
    x, y, size, anchor = spec["x"], spec["y"], spec["size"], spec["anchor"]
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.text((x, y), TITLE, font=font(size, "Bold"), fill=(236, 230, 212, 255), anchor=anchor)
    draw.text((x, y + int(size * 1.05)), SUBTITLE, font=font(int(size * 0.36), "SemiLight"),
              fill=(196, 170, 128, 255), anchor=anchor)
    shadow = Image.new("RGBA", image.size, (0, 0, 0, 0))
    shadow.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(size / 10)))
    image.alpha_composite(shadow)
    image.alpha_composite(layer)


def main(names, overrides):
    with open(os.path.join(HERE, "shots.json")) as f:
        spec = json.load(f)
    os.makedirs(IMG, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for name in names or spec["shots"]:
            shot = dict(spec["shots"][name])
            title_spec = shot.pop("title", None)
            paa = shot.pop("paa", None)
            jpg = shot.pop("jpg", None)
            image = render(name, spec["scene"], shot, tmp, overrides)
            if title_spec and not overrides.get("percent"):
                title(image, title_spec)
            if paa:
                # For the game (mod.cpp): PAA, cropped to the vehicle and padded square if transparent
                if shot.get("transparent"):
                    image = image.crop(image.getchannel("A").getbbox())
                    side = max(image.size)
                    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
                    square.paste(image, ((side - image.width) // 2, (side - image.height) // 2))
                    image = square.resize((512, 512), Image.LANCZOS)
                    image.save(os.path.join(ROOT, "docs", "icon.png"))
                png = os.path.join(tmp, f"{name}_paa.png")
                image.save(png)
                to_paa(png, os.path.join(IMG, paa))
                continue
            path = os.path.join(ROOT, jpg) if jpg else os.path.join(IMG, f"{name}.jpg")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            # The Workshop takes preview images up to 1 MB
            image.convert("RGB").save(path, quality=90)
            print(os.path.relpath(path, ROOT), round(os.path.getsize(path) / 1e6, 2), "MB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render the promo images into img/.")
    parser.add_argument("shots", nargs="*", help="shots to render (default: all, see shots.json)")
    parser.add_argument("--percent", type=int, help="render size in percent, for test renders (no title)")
    parser.add_argument("--samples", type=int, help="Cycles samples, for test renders")
    args = parser.parse_args()
    main(args.shots, {k: v for k, v in (("percent", args.percent), ("samples", args.samples)) if v})
