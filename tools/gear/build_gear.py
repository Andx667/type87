"""Make the external gear hideable (in Blender, on type87_work.blend): selections and memory points.

Usage: in Blender with the work file open, run this script, then tools/lods/build_lods.py (LODs 4
and 8 are copies of LOD 2 and get the selections from it), then save and export.

Per item (GEAR), the parts of LODs 1 and 2 that match its test go into the selection `gear_<item>`
(a bone in model.cfg, hidden by the animation source `t87_hide_<item>`), and a memory point
`gear_<item>_pos` is added where the ACE action appears (memory points don't move with Arma's
model recentring, unlike positions written in config).

  jerrycan_1, jerrycan_2  the upper and lower can on the rear plate, each with its strap; their
             cradles and rails stay
  shovel     blade and handle on the left side above the rear wheels; its clamp stays

Parts are counted with touching pieces joined (tools/lods/build_lods.py, parts()). The vertex
groups are added to LODs 1, 2, 4 and 8 in the same order, because build_lods copies LOD 2's mesh
into LODs 4 and 8 and the weights refer to the groups by index.
"""
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(bpy.data.filepath), "tools", "lods"))
import build_lods  # noqa: E402

LODS = ["1.000 Resolution", "2.000 Resolution", "4.000 Resolution", "8.000 Resolution"]
SOURCE_LODS = LODS[:2]


def is_jerrycan(lo, hi):
    d = hi - lo
    # d.x < 0.34: the cans are 0.33 m wide, their cradles 0.36 m and the rails 0.45 m
    return lo.x > -0.18 and hi.x < 0.21 and lo.y > 2.42 and hi.y < 2.82 and d.x < 0.34


def is_jerrycan_1(lo, hi):
    return is_jerrycan(lo, hi) and lo.z > 1.47 and hi.z < 1.97


def is_jerrycan_2(lo, hi):
    return is_jerrycan(lo, hi) and lo.z > 0.92 and hi.z < 1.42


def is_shovel(lo, hi):
    c = (lo + hi) / 2
    d = hi - lo
    # c.y < 2.2 leaves the clamp at the grip, z the grab handle below and the box above
    return c.x > 0.9 and 1.3 < c.y < 2.2 and 1.74 < c.z < 1.9 and max(d) >= 0.09


GEAR = {  # item: (part test, memory point in Blender coordinates)
    "jerrycan_1": (is_jerrycan_1, (0.02, 2.85, 1.72)),
    "jerrycan_2": (is_jerrycan_2, (0.02, 2.76, 1.17)),
    "shovel": (is_shovel, (1.12, 1.80, 1.82)),
}


def box(faces):
    vs = {v for f in faces for v in f.verts}
    lo = Vector([min(v.co[i] for v in vs) for i in range(3)])
    hi = Vector([max(v.co[i] for v in vs) for i in range(3)])
    return lo, hi


def main():
    for name in LODS:
        obj = bpy.data.objects[name]
        for item in GEAR:
            group = "gear_" + item
            if group not in obj.vertex_groups:
                obj.vertex_groups.new(name=group)

    for name in SOURCE_LODS:
        obj = bpy.data.objects[name]
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        bm.verts.ensure_lookup_table()
        dl = bm.verts.layers.deform.verify()
        parts = build_lods.parts(bm)
        for item, (test, _) in GEAR.items():
            gi = obj.vertex_groups["gear_" + item].index
            faces = [f for p in parts if test(*box(p)) for f in p]
            for v in {v for f in faces for v in f.verts}:
                v[dl][gi] = 1.0
            print(name, "gear_" + item, len(faces), "faces")
        bm.to_mesh(obj.data)
        obj.data.update()
        bm.free()

    memory = bpy.data.objects["Memory"]
    bm = bmesh.new()
    bm.from_mesh(memory.data)
    dl = bm.verts.layers.deform.verify()
    for item, (_, co) in GEAR.items():
        point = "gear_%s_pos" % item
        group = memory.vertex_groups.get(point) or memory.vertex_groups.new(name=point)
        if not any(group.index in v[dl] for v in bm.verts):
            bm.verts.new(co)[dl][group.index] = 1.0
    bm.to_mesh(memory.data)
    memory.data.update()
    bm.free()


if __name__ == "__main__":
    main()
