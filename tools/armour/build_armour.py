"""Build the armour model (in Blender, on type87_work.blend): Fire Geometry and Hit-points LOD.

Usage: in Blender with the work file open, run this script, then save and export.

Set up like the vanilla Gorgon (APC_Wheeled_03): the hull and the turret are hollow shells of armour
plates, so rounds that get through a plate go on and hit what is inside (engine, fuel tank), and
each part is a hit-point selection (armorComponent) with a matching point in the Hit-points LOD.

  Hull, turret  one plate per face of the hull and turret blocks of the Geometry LOD, the face
                pushed inwards by thickness() (material armour.rvmat: the modelled thickness
                counts, and a slanted hit goes through more of it); selections hit_hull and
                hit_main_turret (+ otocvez)
  Gun           the gun block of the old Fire Geometry, metal.rvmat, hit_main_gun
  Wheels        the wheel blocks of the old Fire Geometry, tyre_armored.rvmat, hit_wheel_<n>
  Engine, fuel  boxes inside the hull (ENGINE, FUEL), engine.rvmat / fueltank.rvmat, hit_engine /
                hit_fuel

Each closed part is its own component (Component01..). The gun and the wheels are taken from the
current Fire Geometry (parts with a wheel_* or recoil selection), the hull and turret are rebuilt
from the Geometry LOD, so the script can be run again.

Thickness: in Arma a round goes through about 15 mm of armour.rvmat per unit of calibre at 1 km/s:
7.62x51 ball (calibre 1.6, 830 m/s) about 20 mm, 12.7x99 (calibre 2.6, 880 m/s) about 34 mm. The
real hull is welded steel against small arms and shell splinters (thickness not found,
docs/research.md), so: front 30 mm (stops 7.62 mm, not 12.7 mm), sides and rear 20 mm (7.62 mm
at range), roof and floor 10 mm.
"""
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(bpy.data.filepath), "tools", "lods"))
import build_lods  # noqa: E402

PENETRATION = "a3\\data_f\\penetration\\%s.rvmat"
# Blender axes of the P3D collection: front is -Y, left is +X, up is +Z
ENGINE = ((-0.95, 1.0, 0.75), (-0.1, 2.3, 1.7))  # rear right (docs/research.md)
FUEL = ((0.2, 1.7, 0.7), (0.85, 2.35, 1.15))  # not found; under the rear observer, beside the engine
DISSOLVE_ANGLE = 0.09  # rad (5 deg): faces this close to flat are joined into one plate
HIT_POINTS = {  # selection: (position, bones it moves with)
    "hit_hull_point": ((0.0, 0.1, 1.3), []),
    "hit_main_turret_point": ((-0.02, -0.25, 2.3), ["otocvez"]),
    "hit_main_gun_point": ((-0.093, -2.5, 2.172), ["otocvez", "otochlaven"]),
}
# wheel hit points keep the vanilla Car_F names (HitLFWheel ... name = "wheel_1_1_steering")
WHEEL_POINTS = ["wheel_1_1", "wheel_1_2", "wheel_1_3", "wheel_2_1", "wheel_2_2", "wheel_2_3"]
LIGHTS = ["light_l", "light_r"]  # Reflectors hitpoint selections, at the memory points


def thickness(normal):
    if normal.z > 0.8 or normal.z < -0.8:
        return 0.010  # roof, floor
    if normal.y < -0.5:
        return 0.030  # front, glacis
    return 0.020  # sides, rear


def plates(block):
    """The block's surface as a shell of plates: each face pushed inwards to shared inner
    vertices, so neighbouring plates meet without gaps or overlaps (only the convex hull of each
    plate, which a component has to be, bulges a little where the face isn't flat)."""
    bmesh.ops.dissolve_limit(block, angle_limit=DISSOLVE_ANGLE, verts=block.verts[:], edges=block.edges[:])
    block.normal_update()
    inner = {}
    for v in block.verts:
        n = Vector()
        for f in v.link_faces:
            n += f.normal * f.calc_area()
        n.normalize()
        inner[v] = v.co - n * thickness(n)
    for f in block.faces:
        bm = bmesh.new()
        for v in f.verts:
            bm.verts.new(v.co)
            bm.verts.new(inner[v])
        bmesh.ops.convex_hull(bm, input=bm.verts[:])
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        if len(bm.faces) >= 4:
            yield bm
        bm.free()


def box(lo, hi):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    lo, hi = Vector(lo), Vector(hi)
    for v in bm.verts:
        v.co = Vector([lo[i] if v.co[i] < 0 else hi[i] for i in range(3)])
    return bm


def part_mesh(obj, test):
    """The parts of obj whose vertex groups pass test, as one bmesh, with their groups."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    names = {g.index: g.name for g in obj.vertex_groups}
    dl = bm.verts.layers.deform.verify()
    keep = set()
    bm.verts.index_update()
    for p in build_lods.parts(bm):
        groups = {names[k] for f in p for v in f.verts for k in v[dl].keys()}
        if test(groups):
            keep.update(p)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in keep], context="FACES")
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bm.verts.index_update()
    return bm, names


def material(name):
    mat = bpy.data.materials.get("t87_pen_" + name)
    if mat is None:
        mat = bpy.data.materials.new("t87_pen_" + name)
        mat.a3ob_properties_material.texture_type = "TEX"
        mat.a3ob_properties_material.material_path = PENETRATION % name
    return mat


class Builder:
    """Collects closed parts with their material and selections into one mesh."""

    def __init__(self):
        self.bm = bmesh.new()
        self.dl = self.bm.verts.layers.deform.verify()
        self.groups = []
        self.materials = []
        self.count = 0

    def group(self, name):
        if name not in self.groups:
            self.groups.append(name)
        return self.groups.index(name)

    def add(self, part, mat, selections, part_groups=None):
        self.count += 1
        if mat not in self.materials:
            self.materials.append(mat)
        mi = self.materials.index(mat)
        names = ["Component%02d" % self.count] + selections
        src_dl = part.verts.layers.deform.active
        vmap = {}
        for v in part.verts:
            nv = self.bm.verts.new(v.co)
            for name in names:
                nv[self.dl][self.group(name)] = 1.0
            if part_groups and src_dl:
                for k, w in v[src_dl].items():
                    name = part_groups[k]
                    if not name.startswith("Component"):
                        nv[self.dl][self.group(name)] = w
            vmap[v] = nv
        for f in part.faces:
            nf = self.bm.faces.new([vmap[v] for v in f.verts])
            nf.material_index = mi

    def write(self, obj):
        obj.vertex_groups.clear()
        for name in self.groups:
            obj.vertex_groups.new(name=name)
        obj.data.materials.clear()
        for mat in self.materials:
            obj.data.materials.append(mat)
        self.bm.to_mesh(obj.data)
        obj.data.update()


def main():
    fire = bpy.data.objects["Fire Geometry"]
    geometry = bpy.data.objects["Geometry"]
    out = Builder()

    blocks, gnames = part_mesh(geometry, lambda g: True)
    dl = blocks.verts.layers.deform.verify()
    turret_index = next(k for k, n in gnames.items() if n == "otocvez")
    for p in build_lods.parts(blocks):
        is_turret = any(turret_index in v[dl] for f in p for v in f.verts)
        block = bmesh.new()
        vmap = {v: block.verts.new(v.co) for v in {v for f in p for v in f.verts}}
        for f in p:
            block.faces.new([vmap[v] for v in f.verts])
        selections = ["hit_main_turret", "otocvez"] if is_turret else ["hit_hull"]
        n_plates = 0
        for slab in plates(block):
            out.add(slab, material("armour"), selections)
            n_plates += 1
        print("turret" if is_turret else "hull", n_plates, "plates")
        block.free()
    blocks.free()

    moving, fnames = part_mesh(fire, lambda g: any(n.startswith("wheel_") or n == "recoil" for n in g))
    mdl = moving.verts.layers.deform.verify()
    for p in build_lods.parts(moving):
        groups = {fnames[k] for f in p for v in f.verts for k in v[mdl].keys()}
        part = bmesh.new()
        pdl = part.verts.layers.deform.verify()
        vmap = {}
        for v in {v for f in p for v in f.verts}:
            nv = part.verts.new(v.co)
            for k, w in v[mdl].items():
                nv[pdl][k] = w
            vmap[v] = nv
        for f in p:
            part.faces.new([vmap[v] for v in f.verts])
        wheel = next((n for n in groups if n in WHEEL_POINTS), None)
        if wheel:
            out.add(part, material("tyre_armored"), ["hit_" + wheel], fnames)
        else:
            out.add(part, material("metal"), ["hit_main_gun"], fnames)
        part.free()
    moving.free()

    for name, (lo, hi), mat in (("hit_engine", ENGINE, "engine"), ("hit_fuel", FUEL, "fueltank")):
        b = box(lo, hi)
        out.add(b, material(mat), [name])
        b.free()

    out.write(fire)
    print("Fire Geometry", out.count, "components", len(fire.data.polygons), "faces")
    build_hit_points(fire)


def build_hit_points(fire):
    obj = bpy.data.objects.get("Hit-points")
    if obj is None:
        obj = bpy.data.objects.new("Hit-points", bpy.data.meshes.new("Hit-points"))
        for col in fire.users_collection:
            col.objects.link(obj)
        obj.a3ob_properties_object.is_a3_lod = True
        obj.a3ob_properties_object.lod = "13"
    obj.matrix_world = fire.matrix_world
    points = dict(HIT_POINTS)
    points["hit_engine_point"] = (tuple((Vector(ENGINE[0]) + Vector(ENGINE[1])) / 2), [])
    points["hit_fuel_point"] = (tuple((Vector(FUEL[0]) + Vector(FUEL[1])) / 2), [])
    wheels = wheel_centres(fire)
    for wheel in WHEEL_POINTS:
        points[wheel + "_steering"] = (wheels[wheel], [wheel + "_damper"])
    memory = bpy.data.objects["Memory"]
    for light in LIGHTS:
        g = memory.vertex_groups[light].index
        v = next(v for v in memory.data.vertices if any(e.group == g for e in v.groups))
        points[light] = (tuple(v.co), [])

    bm = bmesh.new()
    dl = bm.verts.layers.deform.verify()
    groups = []
    for name, (co, bones) in points.items():
        v = bm.verts.new(co)
        for g in [name] + bones:
            if g not in groups:
                groups.append(g)
            v[dl][groups.index(g)] = 1.0
    obj.vertex_groups.clear()
    for g in groups:
        obj.vertex_groups.new(name=g)
    bm.to_mesh(obj.data)
    obj.data.update()
    bm.free()
    print("Hit-points", len(points), "points")


def wheel_centres(fire):
    centres = {}
    for wheel in WHEEL_POINTS:
        g = fire.vertex_groups["hit_" + wheel].index
        vs = [v.co for v in fire.data.vertices if any(e.group == g for e in v.groups)]
        lo = Vector([min(v[i] for v in vs) for i in range(3)])
        hi = Vector([max(v[i] for v in vs) for i in range(3)])
        centres[wheel] = tuple((lo + hi) / 2)
    return centres


if __name__ == "__main__":
    main()
