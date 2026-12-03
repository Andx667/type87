"""Build a periscope view mask model (a flat textured plane) with Arma 3 Object Builder.

Usage: blender -b --python mask_p3d.py -- <driver|observer|gunner_w|gunner_n|commander_w|commander_n> <output.p3d>

One plane at depth 0 with the whole mask texture (mask_texture.py) mapped onto it, inside a
plain black frame. The game scales an optics model by its extent: measured in game, a 16:9
screen shows about 0.267 x 0.207 of the model's half-size (with the frame at +-60: +-16 x
+-12.4), so the plane is that size and fills the screen; the frame beyond it keeps wider
screens closed. Changing FRAME means changing HALF_W/HALF_H with it.
Faces on both sides so the facing never matters.
No rvmat: the mask is pure black, so lighting cannot change it.
"""
import sys

import bpy

TEXTURE = r"z\t87\addons\type87\data\t87_optics_{}_ca.paa"
FRAME = 60                                 # the black frame reaches this far
HALF_W, HALF_H = 0.267 * FRAME, 0.207 * FRAME  # the mask plane: exactly the 16:9 screen


def main(layout, out):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    # Blender z is up, which A3OB writes as the model's y (screen up).
    w, h, f = HALF_W, HALF_H, FRAME
    xs, zs = (-f, -w, w, f), (-f, -h, h, f)
    verts = [(x, 0, z) for z in zs for x in xs]  # 4 x 4 grid; the middle cell is the mask

    def quad(i, j):
        a, b = j * 4 + i, j * 4 + i + 1
        return (a, b, b + 4, a + 4)

    cells = [(i, j) for j in range(3) for i in range(3)]
    faces, mats = [], []
    for i, j in cells:
        q = quad(i, j)
        for face in (q, q[::-1]):
            faces.append(face)
            mats.append(0 if (i, j) == (1, 1) else 1)
    me = bpy.data.meshes.new("optics_mask")
    me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new(name="UVMap")
    for loop in me.loops:
        x, _, z = verts[loop.vertex_index]
        uv.data[loop.index].uv = (min(max((x + w) / (2 * w), 0), 1), min(max((z + h) / (2 * h), 0), 1))
    for poly, m in zip(me.polygons, mats):
        poly.material_index = m
    for name, path in (("optics_mask", TEXTURE.format(layout)), ("optics_black", None)):
        mat = bpy.data.materials.new(name)
        p = mat.a3ob_properties_material
        if path:
            p.texture_type = "TEX"
            p.texture_path = path
        else:
            p.texture_type = "COLOR"
            p.color_type = "CO"
            p.color_value = (0, 0, 0, 1)
        me.materials.append(mat)
    ob = bpy.data.objects.new("1.000 Resolution", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.a3ob_properties_object.is_a3_lod = True
    ob.a3ob_properties_object.lod = "0"
    ob.a3ob_properties_object.resolution = 1
    print(bpy.ops.a3ob.export_p3d(filepath=out))


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    main(args[0], args[1])
