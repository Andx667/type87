"""Blender half of tools/promo/build_promo.py. Not meant to be run directly.

Runs in Blender with type87_work.blend open: keeps the full-detail parts (collection Type87),
puts them on open ground under a sky and renders one shot. Takes one JSON file after "--":
camera (loc, target, lens, fstop, focus), sun (azimuth, elevation in degrees, strength),
turret (turret rotation in degrees), size, samples, exposure, transparent (no ground or sky,
for the logo) and out.
"""
import json
import math
import sys

import bpy
from mathutils import Vector, noise

job = json.load(open(sys.argv[sys.argv.index("--") + 1]))
scene = bpy.context.scene

# Only the full-detail parts; the LODs, the work camera and lights go
keep = set(bpy.data.collections["Type87"].all_objects)
for obj in list(scene.objects):
    if obj not in keep:
        bpy.data.objects.remove(obj)
for obj in keep:
    obj.hide_render = False
    obj.hide_set(False)
bpy.data.objects["turret"].rotation_euler.z += math.radians(job.get("turret", 0))
bpy.context.view_layer.update()

# Ground: flat around the vehicle, rising into low hills in the distance so the horizon isn't a
# hard line; grass and dry earth mixed by noise, with a little bump
bpy.ops.mesh.primitive_grid_add(x_subdivisions=240, y_subdivisions=240, size=1200, location=(0, 0, 0))
ground = bpy.context.active_object
for v in ground.data.vertices:
    dist = v.co.xy.length
    ramp_in = min(max((dist - 80) / 220, 0), 1)
    ramp_in = ramp_in * ramp_in * (3 - 2 * ramp_in)
    v.co.z = ramp_in * (22 * (noise.noise(v.co * 0.006) + 0.6) + 8 * noise.noise(v.co * 0.02))
ground.data.shade_smooth()
mat = bpy.data.materials.new("ground")
mat.use_nodes = True
nt = mat.node_tree
bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
coords = nt.nodes.new("ShaderNodeTexCoord")
big = nt.nodes.new("ShaderNodeTexNoise")
big.inputs["Scale"].default_value = 0.15
big.inputs["Detail"].default_value = 6.0
fine = nt.nodes.new("ShaderNodeTexNoise")
fine.inputs["Scale"].default_value = 6.0
fine.inputs["Detail"].default_value = 12.0
mix_fac = nt.nodes.new("ShaderNodeMath")
mix_fac.operation = "MULTIPLY_ADD"
mix_fac.inputs[1].default_value = 0.35
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.5
ramp.color_ramp.elements[0].color = tuple(job.get("grass", (0.045, 0.1, 0.018))) + (1,)
ramp.color_ramp.elements[1].position = 0.72
ramp.color_ramp.elements[1].color = tuple(job.get("earth", (0.15, 0.11, 0.065))) + (1,)
bump = nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.4
nt.links.new(coords.outputs["Object"], big.inputs["Vector"])
nt.links.new(coords.outputs["Object"], fine.inputs["Vector"])
nt.links.new(fine.outputs["Fac"], mix_fac.inputs[0])
nt.links.new(big.outputs["Fac"], mix_fac.inputs[2])
nt.links.new(mix_fac.outputs["Value"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
nt.links.new(fine.outputs["Fac"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
bsdf.inputs["Roughness"].default_value = 0.95
ground.data.materials.append(mat)

# Sun: a sun lamp for the shadows, the sky texture (without its own sun disc) for the light around
sun_spec = job.get("sun", {})
azimuth = math.radians(sun_spec.get("azimuth", 135))
elevation = math.radians(sun_spec.get("elevation", 35))
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sun.data.energy = sun_spec.get("strength", 4.0)
sun.data.angle = math.radians(1.5)
to_sun = Vector((math.cos(elevation) * math.sin(azimuth), math.cos(elevation) * math.cos(azimuth), math.sin(elevation)))
sun.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
scene.collection.objects.link(sun)

world = bpy.data.worlds.new("promo")
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
sky = world.node_tree.nodes.new("ShaderNodeTexSky")
for sky_type in ("MULTIPLE_SCATTERING", "SINGLE_SCATTERING", "NISHITA", "HOSEK_WILKIE"):
    try:
        sky.sky_type = sky_type
        break
    except TypeError:
        continue
for attr, value in (("sun_disc", False), ("sun_elevation", elevation), ("sun_rotation", azimuth),
                    ("altitude", 200.0), ("air_density", 1.0), ("dust_density", 2.0)):
    if hasattr(sky, attr):
        setattr(sky, attr, value)
world.node_tree.links.new(sky.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = job.get("sky", 0.25)
scene.world = world

if job.get("transparent"):
    ground.hide_render = True
    scene.render.film_transparent = True

cam_spec = job["camera"]
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
scene.collection.objects.link(cam)
cam.location = cam_spec["loc"]
cam.rotation_euler = (Vector(cam_spec["target"]) - Vector(cam_spec["loc"])).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = cam_spec.get("lens", 50)
cam.data.clip_end = 1000
if cam_spec.get("fstop"):
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector(cam_spec.get("focus", cam_spec["target"])) - Vector(cam_spec["loc"])).length
    cam.data.dof.aperture_fstop = cam_spec["fstop"]
scene.camera = cam

try:
    scene.render.engine = "CYCLES"
except TypeError:
    pass
scene.cycles.samples = job.get("samples", 128)
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA", "HIP", "ONEAPI"):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
            if any(d.type == backend for d in prefs.devices):
                for d in prefs.devices:
                    d.use = True
                scene.cycles.device = "GPU"
                print("PROMO device", backend)
                break
        except TypeError:
            continue
except Exception as e:
    print("PROMO gpu fail", e)
w, h = job["size"]
scene.render.resolution_x, scene.render.resolution_y = w, h
scene.render.resolution_percentage = job.get("percent", 100)
try:
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = job.get("look", "AgX - Medium High Contrast")
except TypeError:
    pass
scene.view_settings.exposure = job.get("exposure", 0)
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.filepath = job["out"]
bpy.ops.render.render(write_still=True)
print("PROMO done", job["out"])
