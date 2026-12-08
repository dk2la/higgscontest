"""Blockout previz of the opening shot: floor-level operator -> eye level -> top-down office reveal."""
import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out_dir = argv[0]
frames = [int(f) for f in argv[1:]]  # optional list of still frames

FPS, END = 24, 288
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, END
scene.render.fps = FPS
scene.render.resolution_x, scene.render.resolution_y = 1280, 720
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
try:
    scene.eevee.taa_render_samples = 48
except Exception:
    pass
scene.view_settings.view_transform = "Filmic" if "Filmic" in [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties["view_transform"].enum_items] else scene.view_settings.view_transform

world = bpy.data.worlds.new("World"); scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.01, 0.025, 0.02, 1); bg.inputs[1].default_value = 0.15

def mat(name, color, emission=None, strength=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = 0.9
    if emission:
        b.inputs["Emission Color"].default_value = (*emission, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m

M = dict(
    floor=mat("floor", (0.03, 0.09, 0.065)),
    desk=mat("desk", (0.55, 0.63, 0.70)),
    part=mat("part", (0.40, 0.47, 0.53)),
    chair=mat("chair", (0.22, 0.30, 0.30)),
    dark=mat("dark", (0.02, 0.02, 0.025)),
    skin=mat("skin", (0.80, 0.62, 0.50)),
    suit=mat("suit", (0.35, 0.39, 0.44)),
    box=mat("box", (0.16, 0.20, 0.19)),
    cup=mat("cup", (0.9, 0.9, 0.9)),
    tube=mat("tube", (1, 1, 1), (0.75, 0.95, 1.0), 0.0),
)

def box(name, loc, size, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name; o.scale = size
    o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o

def empty(name, loc, rot=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); scene.collection.objects.link(e)
    e.location = loc; e.rotation_euler = rot
    return e

def key_emission(m, pairs):
    inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f, v in pairs:
        inp.default_value = v
        inp.keyframe_insert("default_value", frame=f)

REVEAL = [(1, 0.0), (150, 0.0), (235, 1.0)]

# floor and walls
box("floor", (0, 0, -0.05), (16, 12, 0.1), M["floor"])
box("wall_back", (0, 6, 1.5), (16, 0.1, 3), M["floor"])
box("wall_left", (-8, 0, 1.5), (0.1, 12, 3), M["floor"])
box("wall_right", (8, 0, 1.5), (0.1, 12, 3), M["floor"])

# partitions (cross)
box("part_x", (0, 0, 0.6), (3.6, 0.05, 1.2), M["part"])
box("part_y", (0, 0, 0.6), (0.05, 2.0, 1.2), M["part"])

def workstation(i, sx, sy, hero=False):
    """One desk in a quadrant; operator sits on the outer side facing the partition."""
    root = empty(f"ws{i}", (sx * 0.92, 0, 0), (0, 0, 0 if sy < 0 else math.pi))
    # local space: desk in front (+y is toward partition), operator at y=-1.15
    box(f"desk{i}", (0, -0.48, 0.73), (1.7, 0.85, 0.05), M["desk"], root)
    for lx in (-0.8, 0.8):
        box(f"leg{i}", (lx, -0.48, 0.355), (0.05, 0.8, 0.71), M["desk"], root)
    scr = mat(f"screen{i}", (0.1, 0.2, 0.22), (0.45, 0.9, 0.95), 2.5 if hero else 0.0)
    if not hero:
        key_emission(scr, [(1, 0), (150, 0), (235, 2.5)])
    box(f"mon_stand{i}", (0, -0.2, 0.80), (0.1, 0.1, 0.1), M["part"], root)
    box(f"monitor{i}", (0, -0.2, 1.03), (0.6, 0.04, 0.36), M["part"], root)
    box(f"screen{i}", (0, -0.223, 1.03), (0.55, 0.005, 0.31), scr, root)
    box(f"keyboard{i}", (0, -0.55, 0.765), (0.45, 0.15, 0.02), M["part"], root)
    box(f"phone{i}", (0.6, -0.4, 0.785), (0.2, 0.25, 0.06), M["part"], root)
    # chair
    box(f"seat{i}", (0, -1.2, 0.45), (0.5, 0.5, 0.08), M["chair"], root)
    box(f"back{i}", (0, -1.45, 0.8), (0.5, 0.06, 0.65), M["chair"], root)
    box(f"post{i}", (0, -1.2, 0.22), (0.08, 0.08, 0.42), M["chair"], root)
    # operator
    body = box(f"body{i}", (0, -1.2, 0.82), (0.46, 0.3, 0.66), M["suit"], root)
    box(f"thighs{i}", (0, -0.95, 0.55), (0.42, 0.5, 0.14), M["suit"], root)
    box(f"shins{i}", (0, -0.72, 0.27), (0.42, 0.14, 0.5), M["suit"], root)
    for lx in (-0.27, 0.27):
        box(f"arm{i}", (lx, -0.88, 0.85), (0.1, 0.6, 0.1), M["suit"], root, rot=(math.radians(-12), 0, 0))
    head = empty(f"headpivot{i}", (0, -1.17, 1.17)); head.parent = root
    box(f"head{i}", (0, 0, 0.17), (0.3, 0.3, 0.32), M["skin"], head)
    box(f"band{i}", (0, 0, 0.345), (0.34, 0.06, 0.04), M["dark"], head)
    box(f"ear{i}", (0.165, 0, 0.18), (0.04, 0.12, 0.14), M["dark"], head)
    box(f"mic{i}", (0.15, 0.14, 0.08), (0.02, 0.26, 0.02), M["dark"], head, rot=(0, 0, math.radians(20)))
    return root, head

ws = [workstation(0, -1, -1, hero=True), workstation(1, 1, -1), workstation(2, -1, 1), workstation(3, 1, 1)]

# hero operator talks: small head nods
hero_head = ws[0][1]
for f in range(1, END + 1, 9):
    hero_head.rotation_euler = (math.radians(5 if (f // 9) % 2 else -3), 0, math.radians(4 if (f // 18) % 2 else -4))
    hero_head.keyframe_insert("rotation_euler", frame=f)

# coffee drinker at workstation 1: cup in hand
box("cup", (1.32, -0.95, 1.12), (0.08, 0.08, 0.1), M["cup"])

# two coworkers chatting, standing
def standing(name, loc, rz):
    r = empty(name, loc, (0, 0, rz))
    box(name + "_legs", (0, 0, 0.42), (0.36, 0.24, 0.84), M["suit"], r)
    box(name + "_body", (0, 0, 1.15), (0.46, 0.3, 0.62), M["suit"], r)
    box(name + "_head", (0, 0, 1.63), (0.3, 0.3, 0.32), M["skin"], r)
    return r
standing("chat_a", (3.0, 1.7, 0), math.radians(110))
standing("chat_b", (3.7, 2.0, 0), math.radians(-70))
box("chat_cup", (3.22, 1.82, 1.2), (0.08, 0.08, 0.1), M["cup"])

# cardboard boxes in the corners
for j, (x, y, s) in enumerate([(-6.2, 3.8, 1.0), (-6.6, 2.6, 0.8), (-5.4, 4.3, 0.7), (6.3, -3.6, 1.0), (6.7, -2.4, 0.7), (6.0, 4.0, 0.9), (-6.4, -3.8, 0.9)]):
    box(f"cardboard{j}", (x, y, s / 2), (s * 1.2, s, s), M["box"], rot=(0, 0, 0.3 * j))
box("cardboard_top", (-6.25, 3.75, 1.3), (0.8, 0.7, 0.6), M["box"], rot=(0, 0, 0.5))

# fluorescent tube above the cluster
box("tube", (0, 0.9, 3.0), (2.6, 0.08, 0.06), M["tube"])
key_emission(M["tube"], [(1, 0), (150, 0), (235, 6)])

def light(name, kind, loc, energy, color, **kw):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    for k, v in kw.items():
        setattr(d, k, v)
    o = bpy.data.objects.new(name, d); scene.collection.objects.link(o); o.location = loc
    return o

# pool of light on the hero operator only
spot = light("hero_spot", "SPOT", (-0.92, -0.9, 3.0), 350, (0.75, 0.95, 1.0), spot_size=math.radians(60), spot_blend=0.6)
key = light("hero_key", "SPOT", (-3.4, 0.6, 2.6), 900, (0.8, 0.95, 1.0), spot_size=math.radians(40), spot_blend=0.7)
hero_aim = empty("hero_aim", (-0.92, -1.05, 0.8))
kc = key.constraints.new("TRACK_TO"); kc.target = hero_aim; kc.track_axis = "TRACK_NEGATIVE_Z"; kc.up_axis = "UP_Y"
for f, v in [(1, 1.0), (170, 1.0), (240, 0.25)]:
    spot.data.energy = 350 * v; spot.data.keyframe_insert("energy", frame=f)
    key.data.energy = 900 * v; key.data.keyframe_insert("energy", frame=f)
# hero monitor glow on his face
light("hero_glow", "POINT", (-0.92, -0.5, 1.05), 12, (0.45, 0.9, 0.95))
# room light fades in for the reveal
area = light("tube_light", "AREA", (0, 0.9, 2.9), 0, (0.75, 0.95, 1.0), shape="RECTANGLE", size=2.6, size_y=0.3)
for f, v in [(1, 0), (150, 0), (235, 260)]:
    area.data.energy = v; area.data.keyframe_insert("energy", frame=f)

# camera: floor level -> eye level -> top-down
cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); scene.collection.objects.link(cam)
scene.camera = cam
target = empty("target", (0, 0, 0))
c = cam.constraints.new("TRACK_TO"); c.target = target; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

keys = [  # frame, camera loc, target loc, lens
    (1,   (-3.3, -0.25, 0.07), (-0.92, -1.0, 1.15), 15),
    (96,  (-3.1, -0.55, 0.75), (-0.92, -1.0, 1.15), 17),
    (168, (-2.5, -2.3, 1.55),  (-0.6, -0.5, 1.0), 22),
    (264, (0.0, -0.7, 7.4),    (0, 0.25, 0), 26),
    (288, (0.0, -0.7, 7.7),   (0, 0.25, 0), 26),
]
for f, cl, tl, lens in keys:
    cam.location = cl; cam.keyframe_insert("location", frame=f)
    target.location = tl; target.keyframe_insert("location", frame=f)
    cam_d.lens = lens; cam_d.keyframe_insert("lens", frame=f)

scene.render.image_settings.file_format = "PNG"
if frames:
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = f"{out_dir}/still_{f:04d}.png"
        bpy.ops.render.render(write_still=True)
else:
    scene.render.filepath = f"{out_dir}/f_"
    bpy.ops.render.render(animation=True)
