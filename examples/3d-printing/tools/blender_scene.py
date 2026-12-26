"""Runs inside Blender, started by tools/render.py. Uses only bpy, no project packages.

A plain studio scene: 1 Blender unit = 1 mm, a grey floor at the bed, three soft
lights, and a camera framed on the parts.
"""
import json
import sys

import bpy
from mathutils import Vector

cfg = json.loads(sys.argv[sys.argv.index("--") + 1])
COLOURS = [(0.95, 0.50, 0.12), (0.20, 0.45, 0.85), (0.35, 0.75, 0.40), (0.80, 0.35, 0.65)]
VIEWS = {"iso": (1.0, -1.25, 0.95), "front": (0.0, -1.0, 0.25), "side": (1.0, 0.0, 0.25), "top": (0.0, -0.05, 1.0)}

scene = bpy.context.scene
for ob in list(scene.objects):
    bpy.data.objects.remove(ob, do_unlink=True)


def material(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = 0.45
    return m


def bounds(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    return (Vector([min(p[i] for p in pts) for i in range(3)]),
            Vector([max(p[i] for p in pts) for i in range(3)]))


# import the parts and lay them out along X, 15 mm apart
parts, x = [], 0.0
for i, path in enumerate(cfg["files"]):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=path)
    objs = [o for o in bpy.data.objects if o not in before]
    lo, hi = bounds(objs)
    for o in objs:
        o.data.materials.append(material(f"part{i}", COLOURS[i % len(COLOURS)]))
        o.location.x += x - lo.x
        o.location.y -= (lo.y + hi.y) / 2
    bpy.context.view_layer.update()
    x += (hi.x - lo.x) + 15.0
    parts += objs

lo, hi = bounds(parts)
centre = (lo + hi) / 2
radius = max((hi - lo).length / 2, 1.0)

bpy.ops.mesh.primitive_plane_add(size=radius * 40, location=(centre.x, centre.y, lo.z))
bpy.context.active_object.data.materials.append(material("bed", (0.82, 0.82, 0.80)))

world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.93, 0.95, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.35

# key, fill and rim lights, scaled to the part so any size renders the same
for offset, energy, size in (((-1.2, -1.4, 1.8), 2.2, 1.2), ((1.6, -0.6, 1.0), 0.8, 1.5), ((0.4, 1.6, 1.4), 1.2, 0.8)):
    bpy.ops.object.light_add(type="AREA", location=centre + Vector(offset) * radius * 2.5)
    light = bpy.context.active_object
    light.data.size = size * radius * 2
    light.data.energy = energy * (radius * 2.5) ** 2 * 50
    light.rotation_euler = (centre - light.location).to_track_quat("-Z", "Y").to_euler()

cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
cam.data.lens = 50
cam.data.clip_start, cam.data.clip_end = radius * 0.01, radius * 100
scene.collection.objects.link(cam)
scene.camera = cam
direction = Vector(VIEWS[cfg["view"]]).normalized()
scene.render.resolution_x, scene.render.resolution_y = cfg["res"]
cam.location = centre + direction * radius * 4
cam.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
bpy.context.view_layer.update()
corners = [c for o in parts for c in (o.matrix_world @ Vector(b) for b in o.bound_box)]
fit, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), [v for c in corners for v in c])
cam.location = Vector(fit) + direction * (Vector(fit) - centre).length * 0.08   # a little margin

for engine in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try:
        scene.render.engine = engine
        break
    except TypeError:
        continue
transforms = [t.identifier for t in scene.view_settings.bl_rna.properties["view_transform"].enum_items]
scene.view_settings.view_transform = "AgX" if "AgX" in transforms else "Filmic"
scene.view_settings.exposure = -1.0

scene.render.filepath = cfg["out"]
bpy.ops.render.render(write_still=True)
