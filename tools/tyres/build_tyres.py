"""Replace the Sketchfab tyres with closed tyres built here (in Blender, on the work file with the original tyres).

Usage: in Blender with the work file open, run this script (Text editor, or
`blender -b type87_work_before_tyrenormals.blend --python tools/tyres/build_tyres.py`, then save).
It needs the original tyres: run it on type87_work_before_tyrenormals.blend (the work file from
before the tyres were replaced), not on type87_work.blend, whose tyres it has already replaced.

The original tyres were made for two-sided rendering: their tread grooves have no floor at the
shoulders, so in Arma (one-sided) you look through them. This removes every tyre face of the six
wheels in LODs 1, 2 and 4 and builds per wheel:

  carcass  a closed revolved profile, bead to bead (the bead closing face is hidden by the rim)
  bars     64 closed bars on the tread, 32 per side, slanted into a chevron, half a pitch apart

Both are in the wheel's selections (wheel_*, _damper, _steering) and use their own material
(t87_tyres.rvmat: the wheel colour texture with a flat normal map; the wheel normal map, stretched
round the whole tyre, shimmered), with the UVs on a plain dark rubber patch of the wheel texture. Measurements are from the original
tyre: crown 0.58 m, carcass 0.556 m at the centre, sidewall out to 0.19 m from the tyre's middle,
bead at r 0.285 m, 0.115 m from the middle.
"""
import math

import bmesh
import bpy
from mathutils import Vector

WHEELS = ["wheel_%d_%d" % (s, i) for s in (1, 2) for i in (1, 2, 3)]
MAT = 2                 # wheel material slot (the original tyres)
TYRE_MAT = "t87_tyres"
TYRE_TEX = r"z\t87\addons\type87\data\t87_wheels_co.paa"
TYRE_RVMAT = r"z\t87\addons\type87\data\t87_tyres.rvmat"
TYRE_MIN_R = 0.295      # original faces further out than this from the axle are tyre, inside is rim
# Carcass profile, outer bead to crown (axial offset from the tyre's middle, radius); mirrored.
HALF = [(0.115, 0.285), (0.15, 0.33), (0.175, 0.37), (0.19, 0.41), (0.192, 0.44), (0.185, 0.475),
        (0.165, 0.51), (0.13, 0.54), (0.08, 0.552), (0.0, 0.556)]
BARS = 32               # per side
BAR_W = 0.05            # bar width (m)
BAR_H = 0.024           # bar height above the carcass
BAR_SINK = 0.004        # bars start below the carcass surface so no gap shows
BAR_FROM = 0.015        # bars start this far from the middle...
BAR_TO = 0.185          # ...and end on the shoulder
SLANT = math.radians(25)
PATCH = (0.35, 0.015, 0.42, 0.085)  # plain dark rubber on the wheel texture (u0, v0, u1, v1)

LODS = {  # LOD: (carcass segments, stations along each bar)
    "1.000 Resolution": (48, 6),
    "2.000 Resolution": (32, 3),
    "4.000 Resolution": (24, 2),
}


def profile():
    pts = HALF + [(-a, r) for a, r in reversed(HALF[:-1])]
    return pts  # outer bead ... crown ... inner bead (the closing face joins the beads)


def carcass_at(a):
    """Carcass radius and outward profile normal (axial, radial) at axial offset a (|a| <= 0.192)."""
    pts = [p for p in HALF if p[1] >= 0.44][::-1]  # the tread part: crown ... shoulder, a rising
    s = abs(a)
    for (a0, r0), (a1, r1) in zip(pts, pts[1:]):
        if a0 <= s <= a1:
            t = (s - a0) / (a1 - a0)
            r = r0 + t * (r1 - r0)
            n = Vector((r1 - r0, -(a1 - a0))).normalized()  # perpendicular, pointing out
            if n.y < 0:
                n = -n
            return r, (math.copysign(n.x, a) if a else 0.0, n.y)
    return pts[-1][1], (math.copysign(1, a), 0.0)


def face_uvs(faces, uvl, centre, mid):
    """Wrap the rubber patch once around the tyre: angle -> u, axial offset -> v. Continuous, so
    no per-face seams. The tyre's width gets the same texels per metre as its circumference
    (0.4 m of 3.6 m), otherwise the patch's normal-map wrinkles stretch into streaks."""
    u0, v0, u1, _ = PATCH
    v1 = v0 + (u1 - u0) * 0.4 / (2 * math.pi * 0.58)
    cy, cz = centre
    for f in faces:
        ths = [math.atan2(l.vert.co.z - cz, l.vert.co.y - cy) for l in f.loops]
        base = ths[0] % (2 * math.pi)
        for l, th in zip(f.loops, ths):
            th = base + (th - ths[0] + math.pi) % (2 * math.pi) - math.pi  # no jump across the seam
            a = l.vert.co.x - mid
            l[uvl].uv = (u0 + (u1 - u0) * th / (2 * math.pi),
                         v0 + (v1 - v0) * min(max((a + 0.2) / 0.4, 0), 1))


def build_wheel(bm, dl, uvl, groups, centre, mid, seg, stations, mat_index, bars=BARS):
    cy, cz = centre
    new_faces = []

    def point(a, r, th):
        return Vector((mid + a, cy + r * math.cos(th), cz + r * math.sin(th)))

    def vert(co):
        v = bm.verts.new(co)
        for g, w in groups.items():
            v[dl][g] = w
        return v

    # carcass
    prof = profile()
    rings = [[vert(point(a, r, 2 * math.pi * k / seg)) for a, r in prof] for k in range(seg)]
    carcass = []
    for k in range(seg):
        r0, r1 = rings[k], rings[(k + 1) % seg]
        for j in range(len(prof) - 1):
            carcass.append(bm.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1])))
        carcass.append(bm.faces.new((r0[-1], r1[-1], r1[0], r0[0])))  # bead to bead, inside the rim
    for f in carcass:
        f.smooth = True
    new_faces += carcass

    # bars (per side; 0 = none, for far LODs)
    pitch = 2 * math.pi / max(bars, 1)
    for side in (1, -1) if bars else ():
        for b in range(bars):
            th0 = b * pitch + (pitch / 2 if side < 0 else 0)
            sects = []
            for i in range(stations):
                a = side * (BAR_FROM + (BAR_TO - BAR_FROM) * i / (stations - 1))
                r, (na, nr) = carcass_at(a)
                th = th0 + side * math.tan(SLANT) * (abs(a) - BAR_FROM) / r
                half = BAR_W / 2 / r
                sect = []
                for h in (-BAR_SINK, BAR_H):
                    aa, rr = a + na * h, r + nr * h
                    sect += [point(aa, rr, th - half), point(aa, rr, th + half)]
                sects.append([vert(co) for co in sect])  # base-, base+, top-, top+
            bar = []
            for s0, s1 in zip(sects, sects[1:]):
                for i0, i1 in ((2, 3), (3, 1), (1, 0), (0, 2)):  # top, +side, base, -side
                    bar.append(bm.faces.new((s0[i0], s0[i1], s1[i1], s1[i0])))
            bar.append(bm.faces.new((sects[0][0], sects[0][1], sects[0][3], sects[0][2])))
            bar.append(bm.faces.new((sects[-1][2], sects[-1][3], sects[-1][1], sects[-1][0])))
            # make the bar face outwards (winding depends on the side and slant)
            top = bar[0]
            top.normal_update()  # new bmesh faces have no normal until updated
            out = top.calc_center_median() - Vector((top.calc_center_median().x, cy, cz))
            if top.normal.dot(out) < 0:
                bmesh.ops.reverse_faces(bm, faces=bar)
            # smooth along the bar, sharp at its corners (A3OB exports the sharp edges)
            for f in bar:
                f.smooth = True
                f.normal_update()
            for e in {e for f in bar for e in f.edges}:
                if len(e.link_faces) == 2 and e.calc_face_angle() > math.radians(40):
                    e.smooth = False
            new_faces += bar

    # carcass winding: crown faces point away from the axle
    crown = carcass[len(HALF) - 1]
    crown.normal_update()
    cc = crown.calc_center_median()
    if crown.normal.dot(Vector((0, cc.y - cy, cc.z - cz))) < 0:
        bmesh.ops.reverse_faces(bm, faces=carcass)
    for f in new_faces:
        f.material_index = mat_index
    face_uvs(new_faces, uvl, centre, mid)
    return len(new_faces)


def tyre_material():
    mat = bpy.data.materials.get(TYRE_MAT)
    if mat is None:
        mat = bpy.data.materials.new(TYRE_MAT)
        p = mat.a3ob_properties_material
        p.texture_type = "TEX"
        p.texture_path = TYRE_TEX
        p.material_path = TYRE_RVMAT
    return mat


def rebuild(obj, seg, stations):
    mat = tyre_material()
    if mat.name not in obj.data.materials:
        obj.data.materials.append(mat)
    mat_index = obj.data.materials.find(mat.name)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    dl = bm.verts.layers.deform.active
    uvl = bm.loops.layers.uv.active
    report = []
    for name in WHEELS:
        gi = obj.vertex_groups[name].index
        wv = [v for v in bm.verts if gi in v[dl]]
        cy = (min(v.co.y for v in wv) + max(v.co.y for v in wv)) / 2
        cz = (min(v.co.z for v in wv) + max(v.co.z for v in wv)) / 2
        R = (max(v.co.z for v in wv) - min(v.co.z for v in wv)) / 2
        tyre = [f for f in bm.faces if f.material_index == MAT and all(gi in v[dl] for v in f.verts)
                and math.hypot(f.calc_center_median().y - cy, f.calc_center_median().z - cz) > TYRE_MIN_R]
        crown = [v for f in tyre for v in f.verts if math.hypot(v.co.y - cy, v.co.z - cz) > R - 0.025]
        mid = (min(v.co.x for v in crown) + max(v.co.x for v in crown)) / 2
        groups = dict(max(crown, key=lambda v: len(v[dl]))[dl])
        bmesh.ops.delete(bm, geom=tyre, context="FACES")
        added = build_wheel(bm, dl, uvl, groups, (cy, cz), mid, seg, stations, mat_index)
        report.append((name, len(tyre), added))
    bm.to_mesh(obj.data)
    obj.data.update()
    bm.free()
    return report


def main():
    for lod, (seg, stations) in LODS.items():
        obj = bpy.data.objects[lod]
        for name, removed, added in rebuild(obj, seg, stations):
            print(lod, name, "removed", removed, "added", added)
        print(lod, "faces", len(obj.data.polygons))


if __name__ == "__main__":
    main()
