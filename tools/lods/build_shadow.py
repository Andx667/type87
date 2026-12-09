"""Rebuild the Shadow Volume LOD from LOD 1 (in Blender, on type87_work.blend).

Usage: in Blender with the work file open, run this script, then save and export.

The engine draws every visible face that lies inside the shadow volume as shadowed, whatever the
sun does. The old shadow volume was the Geometry LOD's convex blocks, which wrap around the hull's
slopes and bevels, so 87% of the visible surface sat inside it and stayed dark.

Each piece is built in three steps:

  1. The convex hull of a large part of LOD 1, every face pushed inwards by the inset (3 cm), so
     it lies just under the visible surface.
  2. Cut by planes (not pushed in, so neighbouring pieces meet without gaps that would let light
     through). The hull tub has the wheel arches cut into it, so it is a wide upper part above the
     arches (in cells of 1 m along the length and two heights), a narrow keel between the wheels and
     full-width nose and tail parts. The turret is split into six cells.
  3. Trimmed: while the piece still covers a face of LOD 1 that the sun can reach (Sunlit), it is
     cut by that face's plane, pushed in by the inset. Cells keep a cut local. A cut that would take
     more than MAX_LOSS of the piece is skipped (a small face deep in a recess).

Front deck, stowage boxes, mantlet and barrel are one piece each. Each wheel is a prism inside the
tyre that stops short of the recessed outer rim.

Each piece is one closed convex component with the selections that animate it (otocvez,
otochlaven, recoil, wheel_*). All faces are flat shaded (sharp), as a shadow volume needs.
"""
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.join(os.path.dirname(bpy.data.filepath), "tools", "lods"))
import build_lods  # noqa: E402

SOURCE = "1.000 Resolution"
TARGET = "Shadow Volume"
INSET = 0.03  # m, faces of a piece below the visible surface
MERGE = 0.01  # m, see piece()
COVER = 0.01  # m, a face this far inside a piece counts as covered (trim())
MIN_AREA = 0.0005  # m2, smaller faces don't cut pieces
MAX_LOSS = 0.25  # share of a piece one trim cut may take
SKY_RAYS = 48  # Sunlit: directions above the horizon
SUNLIT = 0.15  # Sunlit: share of them that must get out
EPS = 1e-5

# Blender axes of the P3D collection: front is -Y, left is +X, up is +Z.
# Sources pick parts of LOD 1 by their bounds (lo, hi) and vertex groups.


def tub(lo, hi, groups):
    return hi.y - lo.y > 5.0  # the hull tub, 5.1 m long


def front_deck(lo, hi, groups):
    return hi.y - lo.y > 2.0 and hi.y < 0 and lo.z > 1.3 and not groups


def stowage_left(lo, hi, groups):
    return hi.y - lo.y > 1.9 and hi.x < -0.9 and not groups


def turret(lo, hi, groups):
    return "otocvez" in groups and hi.x - lo.x > 1.5 and hi.z - lo.z > 0.5


def mantlet(lo, hi, groups):
    return "otochlaven" in groups and "recoil" not in groups and hi.x - lo.x > 0.5


def barrel(lo, hi, groups):
    return "recoil" in groups and hi.y - lo.y > 0.9


# Cuts: (normal, d) keeps the side where normal . p <= d. A cut that lies on a visible surface
# (the keel's sides) is placed INSET inside it by hand.
UP, DOWN = Vector((0, 0, 1)), Vector((0, 0, -1))
LEFT, RIGHT = Vector((1, 0, 0)), Vector((-1, 0, 0))
FRONT, REAR = Vector((0, -1, 0)), Vector((0, 1, 0))


def cells(cut_sets, axis, splits):
    """Each set of cuts split into cells along axis (0 x, 1 y, 2 z) at the given positions: each
    cell is trimmed on its own, so a face only cuts back the cell it is in, not the whole piece."""
    n = Vector([1 if i == axis else 0 for i in range(3)])
    bounds = [None] + sorted(splits) + [None]
    return [cuts + ([(-n, -lo)] if lo is not None else []) + ([(n, hi)] if hi is not None else [])
            for cuts in cut_sets for lo, hi in zip(bounds, bounds[1:])]


ARCH_TOP = 1.27  # the wheel arches reach up to about 1.25 m
BELOW_ARCH = [(UP, ARCH_TOP + 0.03)]  # overlaps the upper hull a little
HULL_CELLS = cells(cells([[(DOWN, -ARCH_TOP)]], 1, [-1.5, -0.5, 0.5, 1.5]), 2, [1.6])
PIECES = [  # (name, source, list of cuts (one piece each), inset, selections)
    ("hull", tub, HULL_CELLS, INSET, []),
    ("keel", tub, [BELOW_ARCH + [(LEFT, 0.26 - INSET), (RIGHT, 0.31 - INSET)]], INSET, []),
    ("nose", tub, [BELOW_ARCH + [(REAR, -1.85)]], INSET, []),
    ("tail", tub, [BELOW_ARCH + [(FRONT, -2.22)]], INSET, []),
    ("front deck", front_deck, [[]], INSET, []),
    ("stowage", stowage_left, [[]], INSET, []),
    ("turret", turret, cells(cells([[]], 0, [-0.3, 0.3]), 1, [-0.5]), INSET, ["otocvez"]),
    ("mantlet", mantlet, [[]], INSET, ["otocvez", "otochlaven"]),
    ("barrel", barrel, [[]], 0.01, ["otocvez", "otochlaven", "recoil"]),
]
# The turret's underside sits on the hull, out of sight: instead of being pushed in, it goes this
# far down into the hull, so no light gets through between turret and hull.
DROP = {"turret": 0.08}
WHEELS = {  # wheel: selections
    "wheel_1_1": ["wheel_1_1", "wheel_1_1_damper", "wheel_1_1_steering"],
    "wheel_1_2": ["wheel_1_2", "wheel_1_2_damper", "wheel_1_2_steering"],
    "wheel_1_3": ["wheel_1_3", "wheel_1_3_damper"],
    "wheel_2_1": ["wheel_2_1", "wheel_2_1_damper", "wheel_2_1_steering"],
    "wheel_2_2": ["wheel_2_2", "wheel_2_2_damper", "wheel_2_2_steering"],
    "wheel_2_3": ["wheel_2_3", "wheel_2_3_damper"],
}
WHEEL_INSET = 0.02
WHEEL_SIDES = 16


def source_parts(obj):
    """LOD 1 split into parts: (faces as lists of points, lo, hi, vertex group names)."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.verts.ensure_lookup_table()
    bm.verts.index_update()
    dl = bm.verts.layers.deform.verify()
    names = {g.index: g.name for g in obj.vertex_groups}
    out = []
    for p in build_lods.parts(bm):
        vs = {v for f in p for v in f.verts}
        lo = Vector([min(v.co[i] for v in vs) for i in range(3)])
        hi = Vector([max(v.co[i] for v in vs) for i in range(3)])
        groups = {names[k] for v in vs for k, w in v[dl].items() if w > 0}
        groups = {g for g in groups if not g.startswith(("component", "camo", "gear_", "hatch_"))}
        out.append(([[v.co.copy() for v in f.verts] for f in p], lo, hi, groups))
    bm.free()
    return out


def hull(points):
    bm = bmesh.new()
    for p in points:
        bm.verts.new(p)
    bmesh.ops.convex_hull(bm, input=bm.verts[:])
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bm.normal_update()
    return bm


def solid(points):
    """Final mesh of a piece. Clipping leaves points close together or in line with others, which
    make zero-area faces: while a face is thinner than 1 mm, its middle point is dropped (it lies
    within 1 mm of the line through the other two). Flat faces are then joined."""
    pts = list(points)
    while True:
        bm = hull(pts)
        thin = None
        for f in bm.faces:
            longest = max(f.edges, key=lambda e: e.calc_length())
            if 2 * f.calc_area() / max(longest.calc_length(), EPS) < 0.001:
                thin = next(v for v in f.verts if v not in longest.verts).co.copy()
                break
        if thin is None:
            break
        bm.free()
        pts = [p for p in pts if (p - thin).length > EPS]
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(0.5), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.normal_update()
    return bm


def clip(points, n, d):
    """The convex polytope spanned by points, cut to n . p <= d."""
    if all(n.dot(p) <= d + EPS for p in points):
        return points
    bm = hull(points)
    out = [v.co.copy() for v in bm.verts if n.dot(v.co) <= d + EPS]
    for e in bm.edges:
        a, b = e.verts[0].co, e.verts[1].co
        sa, sb = n.dot(a) - d, n.dot(b) - d
        if (sa < 0) != (sb < 0):
            out.append(a.lerp(b, sa / (sa - sb)))
    bm.free()
    return out


class Sunlit:
    """Faces of LOD 1 the sun can reach: from the face's centre or a point near one of its corners,
    a share of at least SUNLIT of SKY_RAYS directions above the horizon (on the face's front side)
    gets out without hitting the model. Interior faces, undersides and recesses under grilles are
    dark anyway, so a piece may cover them. The corners count because large faces reach out from
    under the plates lying on them."""

    def __init__(self, obj):
        me = obj.data
        self.me = me
        self.bvh = BVHTree.FromPolygons([v.co.copy() for v in me.vertices],
                                        [tuple(p.vertices) for p in me.polygons])
        self.C = np.array([p.center[:] for p in me.polygons])
        self.N = np.array([p.normal[:] for p in me.polygons])
        self.A = np.array([p.area for p in me.polygons])
        sky = []
        for i in range(SKY_RAYS):  # Fibonacci points on the upper half of the sphere
            z = (i + 0.5) / SKY_RAYS
            a = math.pi * (1 + 5 ** 0.5) * i
            sky.append(Vector((math.cos(a) * math.sqrt(1 - z * z), math.sin(a) * math.sqrt(1 - z * z), z)))
        self.sky = sky
        self.cache = {}

    def __call__(self, i):
        if i not in self.cache:
            n = Vector(self.N[i])
            c = Vector(self.C[i])
            rays = [d for d in self.sky if d.dot(n) > 0.05]
            need = SUNLIT * len(self.sky)
            corners = [self.me.vertices[k].co for k in self.me.polygons[i].vertices]
            self.cache[i] = len(rays) >= need and any(
                sum(1 for d in rays if self.bvh.ray_cast(o + n * 0.002, d, 20)[0] is None) >= need
                for o in [c] + [c.lerp(v, 0.8) for v in corners])
        return self.cache[i]


def volume(pts):
    bm = hull(pts)
    v = bm.calc_volume()
    bm.free()
    return v


def trim(pts, planes, sunlit, inset):
    """Cut the piece by the plane of each sunlit face it still covers (largest first), pushed in
    by inset; skip a cut that would take more than MAX_LOSS of what is left (a small recessed
    face deep inside, which would halve the piece)."""
    lo = np.array([min(p[i] for p in pts) for i in range(3)]) - 0.01
    hi = np.array([max(p[i] for p in pts) for i in range(3)]) + 0.01
    C, N, A = sunlit.C, sunlit.N, sunlit.A
    near = np.where(np.all((C > lo) & (C < hi), axis=1) & (A > MIN_AREA))[0]
    skipped = set()
    vol = volume(pts)
    while True:
        Pn = np.array([n[:] for n, _ in planes])
        Pd = np.array([d for _, d in planes])
        depth = (Pd[None, :] - C[near] @ Pn.T).min(1)
        covered = sorted((i for i in near[depth > COVER] if i not in skipped), key=lambda i: -A[i])
        for i in covered:
            if sunlit(i):
                break
            skipped.add(i)
        else:
            return pts
        n = Vector(N[i])
        d = n.dot(Vector(C[i])) - inset
        cut = clip(pts, n, d)
        if len(cut) < 4 or volume(cut) < (1 - MAX_LOSS) * vol:
            skipped.add(i)
            continue
        pts, vol = cut, volume(cut)
        planes.append((n, d))


def piece(faces, cuts, inset, sunlit, drop=None):
    """Convex hull of the faces with its faces pushed in by inset, cut by cuts (not pushed in, so
    neighbouring pieces meet), then trimmed off the sunlit faces it still covers. The hull of the
    whole part, not of what is left after the cuts: the tub is a hollow shell, and between its walls
    a cut piece would only reach the nearest inner surface."""
    pts = [p for f in faces for p in f]
    bm = hull(pts)
    planes = []
    for f in sorted(bm.faces, key=lambda f: -f.calc_area()):
        if f.calc_area() < 1e-8:
            continue
        n, d = f.normal.copy(), f.normal.dot(f.verts[0].co)
        # a face that lies within MERGE of a larger face's plane adds no plane of its own (keeps the
        # face count down; the corner it rounds off sticks out by less than the inset)
        if any(n.dot(pn) > 0.5 and all(pd - pn.dot(v.co) < MERGE for v in f.verts) for pn, pd in planes):
            continue
        planes.append((n, d))
    pts = [v.co.copy() for v in bm.verts]
    if drop is not None:
        pts += [p - Vector((0, 0, drop)) for p in pts]
    bm.free()
    planes = [(n, d + drop if drop is not None and n.z < -0.9 else d - inset) for n, d in planes] + list(cuts)
    for n, d in planes:
        pts = clip(pts, n, d)
        if len(pts) < 4:
            return None
    pts = trim(pts, planes, sunlit, inset)
    bm = solid(pts)
    if len(bm.faces) < 4:
        bm.free()
        return None
    return bm


def wheel_pieces(parts):
    """A WHEEL_SIDES-sided prism inside the tyre carcass (the tread bars are separate parts on
    top), from the inner rim disc to the inside of the outer one, so the recessed outer rim stays
    outside; on the inner side (towards the hull, no sun on the hub) it goes on with a smaller
    radius under the tyre's shoulder."""
    for wheel, selections in WHEELS.items():
        mine = [p for p in parts if wheel in p[3]]
        tyre = max(mine, key=lambda p: len(p[0]))
        discs = [p for p in mine if p[2].x - p[1].x < 0.06 and p[2].y - p[1].y > 0.5]
        outer = max(discs, key=lambda p: abs(p[1].x + p[2].x))
        inner = min(discs, key=lambda p: abs(p[1].x + p[2].x))
        cy, cz = (tyre[1].y + tyre[2].y) / 2, (tyre[1].z + tyre[2].z) / 2
        if tyre[1].x + tyre[2].x > 0:  # left side: inner edge at low x
            x_in, x0, x1 = tyre[1].x, inner[1].x + WHEEL_INSET, outer[1].x - WHEEL_INSET
        else:
            x_in, x1, x0 = tyre[2].x, inner[2].x - WHEEL_INSET, outer[2].x + WHEEL_INSET
        # radius of the tyre's inner sidewall edge, from the points within 3 cm of it
        edge = max((v.y - cy) ** 2 + (v.z - cz) ** 2 for f in tyre[0] for v in f if abs(v.x - x_in) < 0.03) ** 0.5
        radius = (tyre[2].z - tyre[1].z) / 2 - WHEEL_INSET
        x_in += WHEEL_INSET if x_in < x0 else -WHEEL_INSET
        rings = [(x_in, edge - 2 * WHEEL_INSET), (x0, radius), (x1, radius)]
        # corners of each polygon around a circle of that radius, so its sides touch the circle
        pts = [Vector((x, cy + r / math.cos(math.pi / WHEEL_SIDES) * math.cos(a),
                       cz + r / math.cos(math.pi / WHEEL_SIDES) * math.sin(a)))
               for x, r in rings for a in (2 * math.pi * (i + 0.5) / WHEEL_SIDES for i in range(WHEEL_SIDES))]
        yield wheel, solid(pts), selections


def write(obj, pieces):
    bm = bmesh.new()
    dl = bm.verts.layers.deform.verify()
    groups = []
    for _, part, selections in pieces:
        idx = []
        for s in selections:
            if s not in groups:
                groups.append(s)
            idx.append(groups.index(s))
        vmap = {}
        for v in part.verts:
            nv = bm.verts.new(v.co)
            for i in idx:
                nv[dl][i] = 1.0
            vmap[v] = nv
        for f in part.faces:
            bm.faces.new([vmap[v] for v in f.verts])
    obj.vertex_groups.clear()
    for name in groups:
        obj.vertex_groups.new(name=name)
    obj.data.materials.clear()
    bm.to_mesh(obj.data)
    bm.free()
    for p in obj.data.polygons:
        p.use_smooth = False
    obj.data.update()


def build(source=SOURCE, target=TARGET):
    parts = source_parts(bpy.data.objects[source])
    sunlit = Sunlit(bpy.data.objects[source])
    pieces = []
    for name, test, cut_sets, inset, selections in PIECES:
        found = [p for p in parts if test(p[1], p[2], p[3])]
        if not found:
            raise RuntimeError("no source part for " + name)
        faces = [f for p in found for f in p[0]]
        made = [bm for bm in (piece(faces, cuts, inset, sunlit, DROP.get(name)) for cuts in cut_sets) if bm]
        print(name, len(made), "pieces", sum(len(bm.faces) for bm in made), "faces")
        pieces.extend((name, bm, selections) for bm in made)
    wheels = list(wheel_pieces(parts))
    print("wheels", len(wheels), "pieces", sum(len(bm.faces) for _, bm, _ in wheels), "faces")
    pieces.extend(wheels)
    write(bpy.data.objects[target], pieces)
    for _, bm, _ in pieces:
        bm.free()
    print(target, len(pieces), "pieces", len(bpy.data.objects[target].data.polygons), "faces")


if __name__ == "__main__":
    build()
