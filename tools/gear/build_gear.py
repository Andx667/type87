"""Make the external gear hideable (in Blender, on type87_work.blend): selections and memory points.

Usage: in Blender with the work file open, run this script, then tools/lods/build_lods.py (LODs 4
and 8 are copies of LOD 2 and get the selections from it), then save and export.

Per item (GEAR), the parts of LODs 1 and 2 that match its test go into the selection `gear_<item>`
(a bone in model.cfg, hidden by the animation source `t87_hide_<item>`). Items with an ACE action
get a memory point `gear_<item>_pos` where the action appears (memory points don't move with
Arma's model recentring, unlike positions written in config).

  jerrycan_1, jerrycan_2  the upper and lower can on the rear plate, each with its strap; their
             cradles and rails stay
  shovel     blade and handle on the left side above the rear wheels; its clamp stays
  axe        handle and head below the shovel; the clamp and the head's cradle stay
  pick       the pick head standing at the left rear corner; its cradle and clamp stay
  bars       the two long bars on the left side in front of the door; their clamps stay
  antennas   the two whips behind the turret; their mounts stay
  mirrors    both mirrors with their arms; the brackets on the hull and the lamp on the left stay
  guards     the wire guards in front of the headlights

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


def is_axe(lo, hi):
    c = (lo + hi) / 2
    d = hi - lo
    if not (lo.x > 1.02 and hi.x < 1.11 and 1.3 < c.y < 2.4):
        return False
    handle = d.y > 0.8 and 1.5 < c.z < 1.65
    head = lo.y > 2.17 and hi.y < 2.32 and d.z > 0.15
    return handle or head


def is_pick(lo, hi):
    c = (lo + hi) / 2
    return lo.x > 0.9 and hi.x < 1.2 and 2.3 < c.y < 2.55 and (hi - lo).z > 0.4


def is_bars(lo, hi):
    c = (lo + hi) / 2
    return lo.x > 0.95 and lo.y > -1.0 and hi.y < 0.2 and (hi - lo).y > 0.8 and 1.55 < c.z < 1.8


def is_antennas(lo, hi):
    d = hi - lo
    return d.x < 0.03 and d.y > 1.0 and d.z > 0.8


MIDDLE = -0.025  # x of the hull's mirror plane


def is_mirrors(lo, hi):
    c = (lo + hi) / 2
    d = hi - lo
    if not (abs(c.x - MIDDLE) > 0.85 and -2.1 < c.y < -1.45 and 1.4 < c.z < 1.95):
        return False
    bracket = lo.y < -2.0 and d.y < 0.09
    lamp = lo.x > 1.15 and hi.x > 1.2  # the lamp on its post behind the left mirror
    return not bracket and not lamp


def is_guards(lo, hi):
    c = (lo + hi) / 2
    d = hi - lo
    if not (abs(c.x - MIDDLE) > 0.55 and lo.y > -2.53 and hi.y < -2.3 and 1.1 < c.z < 1.6 and d.x < 0.3):
        return False
    thin = sorted(d)
    return thin[1] < 0.025  # wires: thin in two directions; d.x < 0.3 leaves the light housings' bars


GEAR = {  # item: (part test, memory point in Blender coordinates for the ACE action, or None)
    "jerrycan_1": (is_jerrycan_1, (0.02, 2.85, 1.72)),
    "jerrycan_2": (is_jerrycan_2, (0.02, 2.76, 1.17)),
    "shovel": (is_shovel, (1.12, 1.80, 1.82)),
    "axe": (is_axe, None),
    "pick": (is_pick, None),
    "bars": (is_bars, None),
    "antennas": (is_antennas, None),
    "mirrors": (is_mirrors, None),
    "guards": (is_guards, None),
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
        if co is None:
            continue
        point = "gear_%s_pos" % item
        group = memory.vertex_groups.get(point) or memory.vertex_groups.new(name=point)
        if not any(group.index in v[dl] for v in bm.verts):
            bm.verts.new(co)[dl][group.index] = 1.0
    bm.to_mesh(memory.data)
    memory.data.update()
    bm.free()


if __name__ == "__main__":
    main()
