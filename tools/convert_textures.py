"""Convert the Sketchfab glTF PBR textures of the Type 87 into Arma 3 texture maps.

Usage: python -I convert_textures.py <source_dir> <output_dir>

Input per set (glTF metal/rough): <set>_baseColor.png, <set>_normal.png,
<set>_metallicRoughness.png (R = ambient occlusion, G = roughness, B = metallic).

Output per set (PNG, converted to PAA by ImageToPAA afterwards):
  _co    base colour, opaque
  _nohq  normal map; Arma uses DirectX (Y-) normals, glTF uses OpenGL (Y+), so green is inverted
  _smdi  R white, G specular, B glossiness (= 1 - roughness)
  _as    ambient occlusion in all channels

The Sketchfab maps are 4096 px. Written at SIZES instead (vanilla vehicles use about the same):
at 4096 the vehicle's textures were about 108 MB, loaded the first time it is placed.
"""
import os
import sys

import numpy as np
from PIL import Image

SIZES = {"co": 2048, "nohq": 2048, "smdi": 2048, "as": 1024}
SETS = {
    "Material_Main": "t87_hull1",
    "Material.004": "t87_hull2",
    "Material.005": "t87_wheels",
}


def load(path):
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float32) / 255.0


def save(arr, path):
    im = Image.fromarray((np.clip(arr, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8), "RGB")
    kind = path.rsplit("_", 1)[1].split(".")[0]
    im = im.resize((SIZES[kind], SIZES[kind]), Image.LANCZOS)
    im.save(path)


def convert(src, dst, gltf_name, arma_name):
    base = os.path.join(src, gltf_name)
    out = os.path.join(dst, arma_name)

    save(load(base + "_baseColor.png"), out + "_co.png")

    nrm = load(base + "_normal.png")
    nrm[..., 1] = 1.0 - nrm[..., 1]
    save(nrm, out + "_nohq.png")

    orm = load(base + "_metallicRoughness.png")
    ao, rough, metal = orm[..., 0], orm[..., 1], orm[..., 2]
    gloss = 1.0 - rough
    # Dielectrics keep a weak specular that fades with roughness; metals get a strong one.
    spec = (0.15 + 0.85 * metal) * (0.35 + 0.65 * gloss)
    save(np.stack([np.ones_like(spec), spec, gloss], axis=-1), out + "_smdi.png")
    save(np.stack([ao, ao, ao], axis=-1), out + "_as.png")


def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for gltf_name, arma_name in SETS.items():
        convert(src, dst, gltf_name, arma_name)
        print("converted", gltf_name, "->", arma_name)


if __name__ == "__main__":
    main()
