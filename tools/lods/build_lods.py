"""Rebuild LOD 4 and LOD 8 from the LOD above them (in Blender, on type87_work.blend).

Usage: in Blender with the work file open, run this script (Text editor, or
`blender -b type87_work.blend --python tools/lods/build_lods.py`, then save).

The old LODs 4 and 8 came from a polygon reduction, which squashed the small parts (smoke
dischargers, handles, fittings) into slivers with holes; reducing the remaining parts again does
the same (tried for LOD 8), so each LOD only drops whole parts:

  1. The LOD gets a copy of its source LOD's mesh (same vertex groups in the same order; the
     object, its A3OB properties and its proxies stay).
  2. Separate parts smaller than its MIN_PART (bounding box diagonal) are deleted. Parts are
     counted with touching pieces joined, so a surface split along its edges is not taken for
     small parts.
  3. The tyres are rebuilt by tools/tyres/build_tyres.py with the LOD's segment counts.

LOD 8 is built from LOD 4, so they run in this order. Vertex groups that end up empty are
printed; check that none of them is needed.
"""
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(bpy.data.filepath), "tools", "tyres"))
import build_tyres  # noqa: E402

# target: (source, MIN_PART in m, (tyre segments, stations along each bar, bars per side))
LODS = {
    "4.000 Resolution": ("2.000 Resolution", 0.1, (24, 2, build_tyres.BARS)),
    "8.000 Resolution": ("4.000 Resolution", 0.3, (16, 2, 0)),
}


def parts(bm):
    """Faces grouped into parts: joined by edges and by vertices at the same position."""
    parent = list(range(len(bm.verts)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for e in bm.edges:
        parent[find(e.verts[0].index)] = find(e.verts[1].index)
    seen = {}
    for v in bm.verts:
        key = tuple(round(c, 4) for c in v.co)
        if key in seen:
            parent[find(v.index)] = find(seen[key])
        else:
            seen[key] = v.index
    groups = {}
    for f in bm.faces:
        groups.setdefault(find(f.verts[0].index), []).append(f)
    return list(groups.values())


def size(faces):
    vs = {v for f in faces for v in f.verts}
    lo = Vector([min(v.co[i] for v in vs) for i in range(3)])
    hi = Vector([max(v.co[i] for v in vs) for i in range(3)])
    return (hi - lo).length


def build(target, source, min_part, tyres):
    obj = bpy.data.objects[target]
    old = obj.data
    obj.data = bpy.data.objects[source].data.copy()
    obj.data.name = target
    if old.users == 0:
        bpy.data.meshes.remove(old)

    seg, stations, bars = tyres
    tyre_index = obj.data.materials.find(build_tyres.TYRE_MAT)

    bm = bmesh.new()
    bm.from_mesh(obj.data)
    dl = bm.verts.layers.deform.active
    uvl = bm.loops.layers.uv.active

    # tyres: remember each wheel's centre, middle and weights, then delete them
    wheels = []
    for name in build_tyres.WHEELS:
        gi = obj.vertex_groups[name].index
        tyre = [f for f in bm.faces if f.material_index == tyre_index and all(gi in v[dl] for v in f.verts)]
        tv = {v for f in tyre for v in f.verts}
        cy = (min(v.co.y for v in tv) + max(v.co.y for v in tv)) / 2
        cz = (min(v.co.z for v in tv) + max(v.co.z for v in tv)) / 2
        mid = (min(v.co.x for v in tv) + max(v.co.x for v in tv)) / 2
        groups = dict(max(tv, key=lambda v: len(v[dl]))[dl])
        wheels.append((name, (cy, cz), mid, groups))
        bmesh.ops.delete(bm, geom=tyre, context="FACES")
    bm.verts.index_update()
    bm.verts.ensure_lookup_table()

    small = [f for p in parts(bm) if size(p) < min_part for f in p]
    print(target, "deleting", len(small), "faces of parts under", min_part, "m")
    bmesh.ops.delete(bm, geom=small, context="FACES")

    for name, centre, mid, groups in wheels:
        added = build_tyres.build_wheel(bm, dl, uvl, groups, centre, mid, seg, stations, tyre_index, bars)
        print(name, "tyre faces", added)

    used = {g for v in bm.verts for g in v[dl].keys()}
    bm.to_mesh(obj.data)
    obj.data.update()
    bm.free()
    empty = [g.name for g in obj.vertex_groups if g.index not in used]
    print(target, "faces", len(obj.data.polygons), "empty groups", empty)


def main():
    for target, (source, min_part, tyres) in LODS.items():
        build(target, source, min_part, tyres)


if __name__ == "__main__":
    main()
