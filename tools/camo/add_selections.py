"""Add the texture selections camo1..camo3 to the visual LODs (in Blender, on type87_work.blend).

Usage: in Blender with the work file open, run this script, then tools/lods/build_lods.py (LODs 4
and 8 are copies of LOD 2 and get the selections from it), then save and export.

Each selection holds the faces of one texture set, so the config's hiddenSelectionsTextures can
swap that set's _co map for a paint scheme (model.cfg lists them in sections[]). The vertex groups
are added to LODs 1, 2, 4 and 8 in the same order, because build_lods copies LOD 2's mesh into
LODs 4 and 8 and the weights refer to the groups by index.
"""
import bpy

LODS = ["1.000 Resolution", "2.000 Resolution", "4.000 Resolution", "8.000 Resolution"]
SOURCE_LODS = LODS[:2]
SELECTIONS = {"camo1": "Material_Main", "camo2": "Material.004", "camo3": "Material.005"}


def main():
    for name in LODS:
        obj = bpy.data.objects[name]
        for group in SELECTIONS:
            if group not in obj.vertex_groups:
                obj.vertex_groups.new(name=group)

    for name in SOURCE_LODS:
        obj = bpy.data.objects[name]
        mesh = obj.data
        slots = [slot.material.name if slot.material else "" for slot in obj.material_slots]
        for group, material in SELECTIONS.items():
            vg = obj.vertex_groups[group]
            verts = {v for p in mesh.polygons if slots[p.material_index] == material for v in p.vertices}
            vg.add(list(verts), 1.0, "REPLACE")
            print(name, group, len(verts), "vertices")


if __name__ == "__main__":
    main()
