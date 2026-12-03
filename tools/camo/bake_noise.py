"""Bake the noise fields for the camouflage patterns into the hull textures' UV layout (in Blender).

Usage: in Blender with type87_work.blend open, run this script. It writes
source/camo/<set>_noise.png (2048 px) for t87_hull1 and t87_hull2, which build_camo.py thresholds
into the pattern.

The pattern has to run on over UV seams, so it can't be drawn in texture space: three independent
noise fields (R, G, B) are computed from the model's 3D position (object coordinates of LOD 1) and
baked into each texture's UV layout with Cycles and saved as 16-bit PNG. Overlapping UVs (mirrored parts) get one of the
values, which only means those parts share a pattern. A temporary copy of LOD 1 is baked and
removed afterwards; the work file is not changed.
"""
import os

import bpy

SIZE = 2048
MARGIN = 16  # px of bleed around the UV islands, so the threshold doesn't show seams
SETS = {"Material_Main": "t87_hull1", "Material.004": "t87_hull2"}
# per channel: noise scale (blobs about 1 / scale m) and distortion; low detail keeps the blobs'
# edges smooth, as on painted vehicles
CHANNELS = [(0.75, 0.3), (1.0, 0.3), (1.6, 0.3)]


def noise_material(name, image):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    coords = nodes.new("ShaderNodeTexCoord")
    combine = nodes.new("ShaderNodeCombineColor")
    for i, (scale, distortion) in enumerate(CHANNELS):
        noise = nodes.new("ShaderNodeTexNoise")
        noise.noise_dimensions = "4D"
        noise.inputs["W"].default_value = 10.0 * i
        noise.inputs["Scale"].default_value = scale
        noise.inputs["Detail"].default_value = 1.5
        noise.inputs["Roughness"].default_value = 0.55
        noise.inputs["Distortion"].default_value = distortion
        links.new(coords.outputs["Object"], noise.inputs["Vector"])
        # noise mostly lies within 0.25..0.75: stretch it to use the whole range of the PNG
        stretch = nodes.new("ShaderNodeMapRange")
        stretch.inputs["From Min"].default_value = 0.2
        stretch.inputs["From Max"].default_value = 0.8
        links.new(noise.outputs["Fac"], stretch.inputs["Value"])
        links.new(stretch.outputs["Result"], combine.inputs[i])
    emission = nodes.new("ShaderNodeEmission")
    output = nodes.new("ShaderNodeOutputMaterial")
    links.new(combine.outputs["Color"], emission.inputs["Color"])
    links.new(emission.outputs["Emission"], output.inputs["Surface"])
    target = nodes.new("ShaderNodeTexImage")
    target.image = image
    nodes.active = target
    return mat


def main():
    root = os.path.dirname(bpy.data.filepath)
    out_dir = os.path.join(root, "source", "camo")
    os.makedirs(out_dir, exist_ok=True)
    scene = bpy.context.scene
    lod = bpy.data.objects["1.000 Resolution"]

    tmp = lod.copy()
    tmp.data = lod.data.copy()
    tmp.name = "camo_bake"
    scene.collection.objects.link(tmp)
    images = {}
    temp_mats = []
    dummy = bpy.data.images.new("camo_bake_dummy", 8, 8)
    for slot in tmp.material_slots:
        name = slot.material.name if slot.material else ""
        if name in SETS:
            image = bpy.data.images.new("camo_noise_" + SETS[name], SIZE, SIZE, float_buffer=True)
            images[name] = image
        else:
            image = dummy
        slot.link = "OBJECT"
        mat = noise_material("camo_bake_" + (SETS.get(name) or "other"), image)
        slot.material = mat
        temp_mats.append(mat)

    settings = scene.render.image_settings
    old = (scene.render.engine, scene.cycles.samples, scene.render.bake.margin, settings.file_format,
           settings.color_mode, settings.color_depth, scene.view_settings.view_transform)
    view_layer = bpy.context.view_layer
    hidden = {o.name: o.hide_get() for o in view_layer.objects}
    try:
        scene.render.engine = "CYCLES"
        scene.cycles.samples = 1
        scene.render.bake.margin = MARGIN
        settings.file_format = "PNG"
        settings.color_mode = "RGB"
        settings.color_depth = "16"
        scene.view_settings.view_transform = "Standard"
        for o in view_layer.objects:
            o.select_set(False)
        tmp.hide_set(False)
        tmp.select_set(True)
        view_layer.objects.active = tmp
        bpy.ops.object.bake(type="EMIT")
        for name, image in images.items():
            path = os.path.join(out_dir, SETS[name] + "_noise.png")
            image.save_render(path, scene=scene)
            print("baked", path)
    finally:
        (scene.render.engine, scene.cycles.samples, scene.render.bake.margin, settings.file_format,
         settings.color_mode, settings.color_depth, scene.view_settings.view_transform) = old
        mesh = tmp.data
        bpy.data.objects.remove(tmp)
        bpy.data.meshes.remove(mesh)
        for mat in temp_mats:
            bpy.data.materials.remove(mat)
        for image in list(images.values()) + [dummy]:
            bpy.data.images.remove(image)
        for name, h in hidden.items():
            o = bpy.data.objects.get(name)
            if o and o.name in view_layer.objects:
                o.hide_set(h)


if __name__ == "__main__":
    main()
