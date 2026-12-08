"""Box blockout of the whole "Exit Interview" trailer.

Usage: blender -b --python full-blockout.py -- <output-dir> [frame ...]
Without frame numbers it renders frames 1..1296 as PNG; with them it renders stills.
"""
import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out_dir = argv[0]
stills = [int(f) for f in argv[1:] if "-" not in f]
ranges = [tuple(int(x) for x in f.split("-")) for f in argv[1:] if "-" in f]

FPS, END = 24, 1296
R = math.radians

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
    scene.eevee.taa_render_samples = 24
except Exception:
    pass

world = bpy.data.worlds.new("World"); scene.world = world
world.use_nodes = True
BG = world.node_tree.nodes["Background"]


# ---------------------------------------------------------------- helpers
def mat(name, color, emission=None, strength=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = 0.9
    if emission:
        b.inputs["Emission Color"].default_value = (*emission, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def key_emission(m, pairs):
    inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f, v in pairs:
        inp.default_value = v
        inp.keyframe_insert("default_value", frame=f)


def key_color(m, pairs):
    inp = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    for f, c in pairs:
        inp.default_value = (*c, 1)
        inp.keyframe_insert("default_value", frame=f)


def empty(name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); scene.collection.objects.link(e)
    e.location = loc; e.rotation_euler = rot
    if parent:
        e.parent = parent
    return e


def box(name, loc, size, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name; o.scale = size
    o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o


def key(o, f, loc=None, rot=None, scale=None):
    if loc is not None:
        o.location = loc; o.keyframe_insert("location", frame=f)
    if rot is not None:
        o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=f)
    if scale is not None:
        o.scale = scale; o.keyframe_insert("scale", frame=f)


def visible(stage, f0, f1):
    """Keep an object group on set only during [f0, f1]; park it far below otherwise."""
    home = Vector(stage.location); away = home + Vector((0, 0, -500))
    if f0 > 1:
        key(stage, 1, loc=away); key(stage, f0 - 1, loc=away)
    key(stage, f0, loc=home); key(stage, f1, loc=home); key(stage, f1 + 1, loc=away)


def light(name, kind, loc, energy, color, parent=None, **kw):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    for k, v in kw.items():
        setattr(d, k, v)
    o = bpy.data.objects.new(name, d); scene.collection.objects.link(o); o.location = loc
    if parent:
        o.parent = parent
    return o


def key_energy(l, pairs):
    for f, v in pairs:
        l.data.energy = v; l.data.keyframe_insert("energy", frame=f)


def aim(obj, target_loc):
    t = empty(obj.name + "_aim", target_loc)
    c = obj.constraints.new("TRACK_TO"); c.target = t
    c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    return t


sun = light("sun", "SUN", (0, 0, 50), 0, (1, 0.95, 0.85))
sun.rotation_euler = (R(52), 0, R(35))


def env(f0, f1, bg, strength, sun_energy=0.0, sun_color=(1, 0.95, 0.85)):
    for f in (f0, f1):
        BG.inputs[0].default_value = (*bg, 1); BG.inputs[0].keyframe_insert("default_value", frame=f)
        BG.inputs[1].default_value = strength; BG.inputs[1].keyframe_insert("default_value", frame=f)
        sun.data.energy = sun_energy; sun.data.keyframe_insert("energy", frame=f)
        sun.data.color = sun_color; sun.data.keyframe_insert("color", frame=f)


def shot(name, f0, f1, keys):
    """keys: list of (t in 0..1, camera location, target location, lens)."""
    cd = bpy.data.cameras.new(name); cam = bpy.data.objects.new(name, cd); scene.collection.objects.link(cam)
    cd.clip_start = 0.02; cd.clip_end = 500
    tgt = empty(name + "_target")
    c = cam.constraints.new("TRACK_TO"); c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    for t, cl, tl, lens in keys:
        f = round(f0 + t * (f1 - f0))
        key(cam, f, loc=cl); key(tgt, f, loc=tl)
        cd.lens = lens; cd.keyframe_insert("lens", frame=f)
    mk = scene.timeline_markers.new(name, frame=f0); mk.camera = cam
    return cam


def dense(fn, n=12):
    return [fn(i / n) for i in range(n + 1)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


# ---------------------------------------------------------------- materials
M = dict(
    floor=mat("floor", (0.03, 0.09, 0.065)),
    desk=mat("desk", (0.55, 0.63, 0.70)),
    part=mat("part", (0.40, 0.47, 0.53)),
    chair=mat("chair", (0.22, 0.30, 0.30)),
    dark=mat("dark", (0.02, 0.02, 0.025)),
    skin=mat("skin", (0.80, 0.62, 0.50)),
    suit=mat("suit", (0.35, 0.39, 0.44)),
    boss=mat("boss", (0.45, 0.48, 0.52)),
    cardboard=mat("cardboard", (0.16, 0.20, 0.19)),
    white=mat("white", (0.9, 0.9, 0.9)),
    yellow=mat("yellow", (0.95, 0.68, 0.10)),
    coral=mat("coral", (0.95, 0.38, 0.30)),
    hair=mat("hair", (0.03, 0.03, 0.04)),
    brown=mat("brown", (0.35, 0.18, 0.10)),
    coat=mat("coat", (0.30, 0.19, 0.11)),
    mustard=mat("mustard", (0.75, 0.55, 0.10)),
    asphalt=mat("asphalt", (0.03, 0.035, 0.045)),
    sidewalk=mat("sidewalk", (0.30, 0.31, 0.33)),
    night=mat("night", (0.05, 0.07, 0.12)),
    window=mat("window", (1, 0.8, 0.4), (1.0, 0.75, 0.35), 4.0),
    lamp=mat("lamp", (1, 0.8, 0.5), (1.0, 0.7, 0.35), 12.0),
    sand=mat("sand", (0.85, 0.78, 0.60)),
    road=mat("road", (0.55, 0.55, 0.58)),
    green=mat("green", (0.20, 0.60, 0.25)),
    turq=mat("turq", (0.15, 0.70, 0.70)),
    roof=mat("roof", (0.60, 0.42, 0.38)),
    skyline=mat("skyline", (0.25, 0.12, 0.18)),
    bulb=mat("bulb", (1, 0.9, 0.6), (1.0, 0.85, 0.5), 10.0),
    leaf=mat("leaf", (0.8, 0.4, 0.1)),
    doorglow=mat("doorglow", (1, 0.8, 0.5), (1.0, 0.75, 0.45), 3.0),
)
M["mia_jacket"] = mat("mia_jacket", (0.95, 0.68, 0.10))   # seated Mia: fades to grey at the end
M["phone_screen"] = mat("phone_screen", (0.8, 0.9, 1.0), (0.8, 0.9, 1.0), 4.0)

# frame ranges of the edit
S = dict(open1=(1, 96), caller=(97, 168), open2=(169, 336), keypress=(337, 408), asphalt=(409, 468),
         bike=(469, 540), roof=(541, 600), voice=(601, 672), door=(673, 744), walk=(745, 864),
         desk=(865, 984), call=(985, 1032), vibrate=(1033, 1092), unknown=(1093, 1212), final=(1213, 1296))


# ---------------------------------------------------------------- figures
def figure(name, pal, loc=(0, 0, 0), rz=0.0, wide=1.0, eyes=False):
    """Standing box figure. Local front is -y. Returns dict with stage/root/head/arm pivots."""
    stage = empty(name + "_stage")
    root = empty(name, loc, (0, 0, rz), stage)
    w = wide
    if "skirt" in pal:
        box(name + "_legs", (0, 0, 0.30), (0.24, 0.16, 0.60), pal["skin"], root)
        box(name + "_skirt", (0, 0, 0.74), (0.40, 0.26, 0.34), pal["skirt"], root)
    else:
        box(name + "_legs", (0, 0, 0.42), (0.34 * w, 0.22 * w, 0.84), pal["legs"], root)
    box(name + "_body", (0, 0, 1.14), (0.44 * w, 0.28 * w, 0.60), pal["body"], root)
    head = empty(name + "_head", (0, 0, 1.46), parent=root)
    box(name + "_headbox", (0, 0, 0.17), (0.30, 0.30, 0.32), pal["skin"], head)
    if "hair" in pal:
        box(name + "_haircap", (0, 0.02, 0.34), (0.34, 0.34, 0.08), pal["hair"], head)
        box(name + "_hairback", (0, 0.18, 0.02), (0.34, 0.06, 0.70), pal["hair"], head)
    if eyes:
        for sx in (-0.07, 0.07):
            box(name + "_eye", (sx, -0.155, 0.2), (0.085, 0.01, 0.085), M["white"], head)
            box(name + "_pupil", (sx, -0.162, 0.2), (0.04, 0.01, 0.04), M["dark"], head)
    arms = {}
    for tag, sx in (("neg", -1), ("pos", 1)):
        p = empty(f"{name}_arm_{tag}", (sx * (0.22 * w + 0.06), 0, 1.40), parent=root)
        box(f"{name}_armbox_{tag}", (0, 0, -0.27), (0.10, 0.10, 0.55), pal["body"], p)
        arms[tag] = p
    return dict(stage=stage, root=root, head=head, arm_neg=arms["neg"], arm_pos=arms["pos"])


PAL_MIA = dict(skin=M["skin"], skirt=M["coral"], body=M["yellow"], hair=M["hair"])
PAL_BOSS = dict(skin=M["skin"], legs=M["boss"], body=M["boss"])
PAL_CALLER = dict(skin=M["skin"], legs=M["dark"], body=M["coat"])
PAL_OP = dict(skin=M["skin"], legs=M["suit"], body=M["suit"])


def walk(fig, f0, f1, p0, p1, swing=("neg", "pos"), step=6):
    fs = list(range(f0, f1, step)) + [f1]
    for i, f in enumerate(fs):
        t = (f - f0) / (f1 - f0)
        x, y, _ = lerp(p0, p1, t)
        key(fig["root"], f, loc=(x, y, 0.04 if i % 2 else 0.0))
        for tag in swing:
            a = R(28) * (1 if i % 2 else -1) * (1 if tag == "neg" else -1)
            key(fig["arm_" + tag], f, rot=(a, 0, 0))


# ---------------------------------------------------------------- office set
box("floor", (0, 0, -0.05), (24, 13, 0.1), M["floor"])
box("wall_back", (0, 6.05, 1.6), (24, 0.1, 3.2), M["floor"])
box("wall_front", (0, -6.5, 1.6), (24, 0.1, 3.2), M["floor"])
box("wall_left", (-12, 0, 1.6), (0.1, 13, 3.2), M["floor"])
box("wall_right", (12, 0, 1.6), (0.1, 13, 3.2), M["floor"])

REVEAL0, REVEAL1 = 250, 312
screens = []


ops = []


def seated_operator(i, root):
    piv = empty(f"op_piv{i}", (0, -1.2, 0.45), parent=root)
    box(f"op_body{i}", (0, 0, 0.37), (0.46, 0.3, 0.66), M["suit"], piv)
    box(f"op_thighs{i}", (0, 0.25, 0.10), (0.42, 0.5, 0.14), M["suit"], piv)
    box(f"op_shins{i}", (0, 0.48, -0.18), (0.42, 0.14, 0.5), M["suit"], piv)
    for lx in (-0.27, 0.27):
        box(f"op_arm{i}", (lx, 0.32, 0.40), (0.1, 0.6, 0.1), M["suit"], piv, rot=(R(-12), 0, 0))
    head = empty(f"op_head{i}", (0, 0.03, 0.72), parent=piv)
    ops.append((piv, head))
    box(f"op_headbox{i}", (0, 0, 0.17), (0.3, 0.3, 0.32), M["skin"], head)
    headset(f"op_hs{i}", head)
    return head


def headset(name, parent, loc=(0, 0, 0)):
    h = empty(name, loc, parent=parent)
    box(name + "_band", (0, 0, 0.345), (0.34, 0.06, 0.04), M["dark"], h)
    box(name + "_ear", (0.165, 0, 0.18), (0.04, 0.12, 0.14), M["dark"], h)
    box(name + "_ear2", (-0.165, 0, 0.18), (0.04, 0.12, 0.14), M["dark"], h)
    box(name + "_mic", (0.15, 0.14, 0.08), (0.02, 0.26, 0.02), M["dark"], h, rot=(0, 0, R(20)))
    return h


def workstation(i, cx, sx, sy, occupant="op", hero=False):
    """Desk in one quadrant of a cluster. Local +y points at the partition; the seat is at y=-1.2."""
    root = empty(f"ws{i}", (cx + sx * 0.92, 0, 0), (0, 0, 0 if sy < 0 else math.pi))
    box(f"desk{i}", (0, -0.48, 0.73), (1.7, 0.85, 0.05), M["desk"], root)
    for lx in (-0.8, 0.8):
        box(f"leg{i}", (lx, -0.48, 0.355), (0.05, 0.8, 0.71), M["desk"], root)
    scr = mat(f"screen{i}", (0.1, 0.2, 0.22), (0.45, 0.9, 0.95), 2.5 if hero else 0.0)
    if not hero:
        key_emission(scr, [(1, 0), (REVEAL0, 0), (REVEAL1, 2.5)])
    box(f"mon_stand{i}", (0, -0.2, 0.80), (0.1, 0.1, 0.1), M["part"], root)
    box(f"monitor{i}", (0, -0.2, 1.03), (0.6, 0.04, 0.36), M["part"], root)
    box(f"screen{i}", (0, -0.223, 1.03), (0.55, 0.005, 0.31), scr, root)
    box(f"keyboard{i}", (0, -0.55, 0.765), (0.45, 0.15, 0.02), M["part"], root)
    box(f"phone{i}", (0.6, -0.4, 0.785), (0.2, 0.25, 0.06), M["part"], root)
    box(f"seat{i}", (0, -1.2, 0.45), (0.5, 0.5, 0.08), M["chair"], root)
    box(f"back{i}", (0, -1.45, 0.8), (0.5, 0.06, 0.65), M["chair"], root)
    box(f"post{i}", (0, -1.2, 0.22), (0.08, 0.08, 0.42), M["chair"], root)
    head = seated_operator(i, root) if occupant == "op" else None
    return root, head


CLUSTERS = (-6.0, 0.0, 6.0)
tube_lights = []
ws_i = 0
hero_head = None
mia_ws = None
for cx in CLUSTERS:
    box(f"part_x{cx}", (cx, 0, 0.6), (3.6, 0.05, 1.2), M["part"])
    box(f"part_y{cx}", (cx, 0, 0.6), (0.05, 2.0, 1.2), M["part"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            is_hero = cx == 0 and sx == -1 and sy == -1
            is_mia = cx == 6 and sx == -1 and sy == -1
            root, head = workstation(ws_i, cx, sx, sy, None if is_mia else "op", hero=is_hero)
            if is_hero:
                hero_head = head
            if is_mia:
                mia_ws = root
            ws_i += 1
    tm = mat(f"tube{cx}", (1, 1, 1), (0.75, 0.95, 1.0), 0.0)
    key_emission(tm, [(1, 0), (REVEAL0, 0), (REVEAL1, 6)])
    box(f"tube{cx}", (cx, 0.9, 3.0), (2.6, 0.08, 0.06), tm)
    a = light(f"tube_light{cx}", "AREA", (cx, 0.9, 2.9), 0, (0.75, 0.95, 1.0), shape="RECTANGLE", size=2.6, size_y=0.3)
    key_energy(a, [(1, 0), (REVEAL0, 0), (REVEAL1, 240)])

# hero operator talks
for f in range(1, S["keypress"][1] + 1, 9):
    key(hero_head, f, rot=(R(5 if (f // 9) % 2 else -3), 0, R(4 if (f // 18) % 2 else -4)))
# background life: every operator does something different, out of sync
for k, (piv, head) in enumerate(ops):
    if head is hero_head:
        continue
    kind, ph = k % 6, k * 17
    for f in range(1, END + 1, 6):
        t = (f + ph) / FPS
        hx = hz = px = pz = 0.0
        if kind == 0:      # talks on a call
            hx, hz = 4 * math.sin(t * 2.2), 6 * math.sin(t * 1.1)
        elif kind == 1:    # types
            px, hx = 2.5 * math.sin(t * 5), -5
        elif kind == 2:    # swivels, stares at the ceiling
            pz, hx = 38 * math.sin(t * 0.9), 14
        elif kind == 3:    # leans back and stretches
            c = max(0.0, math.sin(t * 0.8)); px, hx = 20 * c, 18 * c
        elif kind == 4:    # looks around
            hz = 50 * math.sin(t * 0.7)
        else:              # nods off, jolts awake
            c = (t * 0.35) % 1; hx = -38 * min(1.0, c * 1.6) if c < 0.8 else 0.0
        key(piv, f, rot=(R(px), 0, R(pz))); key(head, f, rot=(R(hx), 0, R(hz)))
cup = box("coffee_cup", (1.32, -0.95, 1.12), (0.08, 0.08, 0.1), M["white"])
for f in range(1, END + 1, 12):
    up = (f // 12) % 5 < 2
    key(cup, f, loc=(1.32, -0.95 if up else -0.62, 1.22 if up else 0.80))

# pool of light on the hero operator, dimmed once the room light is on
spot = light("hero_spot", "SPOT", (-0.92, -0.9, 3.0), 350, (0.75, 0.95, 1.0), spot_size=R(60), spot_blend=0.6)
keyl = light("hero_key", "SPOT", (-3.4, 0.6, 2.6), 900, (0.8, 0.95, 1.0), spot_size=R(40), spot_blend=0.7)
aim(keyl, (-0.92, -1.05, 0.8))
for f, v in [(1, 1.0), (REVEAL0, 1.0), (REVEAL1, 0.2)]:
    spot.data.energy = 350 * v; spot.data.keyframe_insert("energy", frame=f)
    keyl.data.energy = 900 * v; keyl.data.keyframe_insert("energy", frame=f)
light("hero_glow", "POINT", (-0.92, -0.5, 1.05), 12, (0.45, 0.9, 0.95))

# two coworkers chatting
chat = [figure(nm, PAL_OP, loc, rz) for nm, loc, rz in (("chat_a", (3.0, 2.6, 0), R(110)), ("chat_b", (3.7, 2.9, 0), R(-70)))]
box("chat_cup", (0, -0.08, -0.5), (0.08, 0.08, 0.1), M["white"], chat[0]["arm_pos"])
for f in range(1, END + 1, 8):
    t = f / FPS
    key(chat[0]["arm_pos"], f, rot=(R(-70 + 25 * math.sin(t * 2.3)), 0, 0))
    key(chat[0]["head"], f, rot=(R(5 * math.sin(t * 3.1)), 0, R(12 * math.sin(t * 1.3))))
    key(chat[1]["arm_neg"], f, rot=(R(-35 + 30 * max(0, math.sin(t * 1.7))), 0, 0))
    key(chat[1]["head"], f, rot=(R(-8 * max(0, math.sin(t * 2.6))), 0, R(10 * math.sin(t * 0.9 + 1))))
# one operator carries a stack of paper across the room
runner = figure("runner", PAL_OP, (-4, -3.4, 0), R(90))
box("runner_paper", (0, -0.30, 1.08), (0.32, 0.24, 0.20), M["white"], runner["root"])
for tag in ("neg", "pos"):
    runner["arm_" + tag].rotation_euler = (R(-65), 0, 0)
key(runner["root"], 1, loc=(-4, -3.4, 0), rot=(0, 0, R(90)))
walk(runner, 236, 336, (-4, -3.4, 0), (3.2, -3.4, 0), swing=())
key(runner["root"], 336, rot=(0, 0, R(90))); key(runner["root"], 673, rot=(0, 0, R(90)))
walk(runner, 673, 790, (-9.6, 2.3, 0), (-3.0, 2.3, 0), swing=())
key(runner["root"], 790, rot=(0, 0, R(90))); key(runner["root"], 798, rot=(0, 0, 0))
walk(runner, 798, 864, (-3.0, 2.3, 0), (-3.0, -3.6, 0), swing=())

for j, (x, y, s) in enumerate([(-10.6, 4.6, 1.0), (-10.9, 3.3, 0.8), (10.4, 4.7, 1.0), (10.8, 3.5, 0.7), (10.5, -5.2, 0.9),
                               (-10.5, -5.3, 1.0), (-10.9, -4.2, 0.7), (9.4, 5.1, 0.7)]):
    box(f"cardboard{j}", (x, y, s / 2), (s * 1.2, s, s), M["cardboard"], rot=(0, 0, 0.3 * j))

# door in the back wall
DOOR_X = -9.0
box("doorway_glow", (DOOR_X, 5.99, 1.1), (1.1, 0.02, 2.2), M["doorglow"])
door_pivot = empty("door_pivot", (DOOR_X - 0.55, 5.94, 0))
box("door", (0.55, 0, 1.1), (1.1, 0.06, 2.2), M["part"], door_pivot)
d0 = S["door"][0]
key(door_pivot, 1, rot=(0, 0, 0)); key(door_pivot, d0 + 3, rot=(0, 0, 0)); key(door_pivot, d0 + 26, rot=(0, 0, R(-105)))
key(door_pivot, S["walk"][1], rot=(0, 0, R(-105)))
door_light = light("door_light", "POINT", (DOOR_X, 5.3, 2.0), 0, (1.0, 0.75, 0.45))
key_energy(door_light, [(1, 0), (d0 + 3, 0), (d0 + 26, 160), (S["walk"][1], 160)])

# Mia and the boss, standing in the office
mia_o = figure("mia_office", PAL_MIA, (DOOR_X, 5.55, 0), 0.0, eyes=True)
box("mia_o_case", (0, 0, -0.66), (0.10, 0.30, 0.24), M["brown"], mia_o["arm_pos"])
visible(mia_o["stage"], d0 + 12, S["walk"][1])
key(mia_o["root"], d0 + 12, loc=(DOOR_X, 5.55, 0), rot=(0, 0, 0))
key(mia_o["root"], d0 + 30, loc=(DOOR_X, 5.55, 0))
key(mia_o["root"], S["door"][1], loc=(DOOR_X, 4.5, 0), rot=(0, 0, 0))
w0, w1 = S["walk"]
key(mia_o["root"], w0, rot=(0, 0, R(90))); key(mia_o["root"], w1, rot=(0, 0, R(90)))
walk(mia_o, w0, w1, (-8.6, 3.95, 0), (-1.4, 3.95, 0))
boss = figure("boss", PAL_BOSS, (0, 0, 0), R(90), wide=1.7)
visible(boss["stage"], w0, w1)
walk(boss, w0, w1, (-8.4, 3.15, 0), (-1.2, 3.15, 0), swing=("pos",))
for f, a in ((w0, 0), (w0 + 30, 75), (w0 + 70, 60), (w0 + 100, 75), (w1, 20)):
    key(boss["arm_neg"], f, rot=(0, R(a), 0))

# ---- seated Mia at her cubicle (local space of her workstation: +y is the desk)
mia_stage = empty("mia_seated", parent=mia_ws)
visible(mia_stage, S["desk"][0], END)
J = M["mia_jacket"]
box("ms_body", (0, -1.2, 0.84), (0.42, 0.26, 0.60), J, mia_stage)
box("ms_thighs", (0, -0.95, 0.55), (0.40, 0.5, 0.14), M["coral"], mia_stage)
box("ms_shins", (0, -0.72, 0.27), (0.26, 0.12, 0.5), M["skin"], mia_stage)
ms_head = empty("ms_head", (0, -1.17, 1.17), parent=mia_stage)
box("ms_headbox", (0, 0, 0.17), (0.30, 0.30, 0.32), M["skin"], ms_head)
box("ms_haircap", (0, -0.02, 0.34), (0.34, 0.34, 0.08), M["hair"], ms_head)
box("ms_hairback", (0, -0.18, 0.02), (0.34, 0.06, 0.70), M["hair"], ms_head)
eyes = []
for sx in (-0.07, 0.07):
    eyes.append(box("ms_eye", (sx, 0.155, 0.2), (0.085, 0.01, 0.075), M["white"], ms_head))
    box("ms_pupil", (sx, 0.162, 0.2), (0.04, 0.01, 0.04), M["dark"], ms_head)
box("ms_mouth", (0, 0.155, 0.07), (0.08, 0.01, 0.015), M["coral"], ms_head)
ms_arm = {}
for tag, sx in (("neg", -1), ("pos", 1)):
    p = empty("ms_arm_" + tag, (sx * 0.27, -1.2, 1.10), parent=mia_stage)
    box("ms_armbox_" + tag, (0, 0, -0.27), (0.10, 0.10, 0.55), J, p)
    ms_arm[tag] = p

case = box("ms_case", (-0.55, -0.40, 0.905), (0.40, 0.14, 0.30), M["brown"], mia_stage, rot=(0, 0, R(12)))
CASE_REST = (-0.55, -0.40, 0.905)
phone = empty("ms_phone", parent=mia_stage)
box("ms_phone_body", (0, 0, 0), (0.09, 0.014, 0.17), M["dark"], phone)
box("ms_phone_screen", (0, -0.009, 0), (0.078, 0.004, 0.15), M["phone_screen"], phone)
glow = light("ms_phone_glow", "POINT", (0, -0.08, 0), 0, (0.8, 0.9, 1.0), parent=phone)
ms_hs = headset("ms_headset", mia_stage)

D0, D1 = S["desk"]
U0, U1 = S["unknown"]
P_TEXT, P_CASE_TOP, P_CASE_IN = (0, -0.70, 0.92), (-0.55, -0.40, 1.15), (-0.55, -0.40, 0.92)
P_LOOK, P_EAR = (-0.44, -0.74, 1.08), (-0.215, -1.13, 1.36)
ONE, ZERO = (1, 1, 1), (0.01, 0.01, 0.01)
# texting, then the phone goes into the briefcase
key(phone, D0, loc=P_TEXT, rot=(R(-30), 0, 0), scale=ONE)
key(phone, D0 + 50, loc=P_TEXT, rot=(R(-30), 0, 0), scale=ONE)
key(phone, D0 + 68, loc=P_CASE_TOP, rot=(0, 0, R(12)), scale=ONE)
key(phone, D0 + 78, loc=P_CASE_IN, scale=ZERO)
for f in range(D0, D0 + 50, 4):
    j = R(3) * (1 if (f // 4) % 2 else -1)
    key(ms_arm["neg"], f, rot=(R(60) + j, 0, 0)); key(ms_arm["pos"], f, rot=(R(60) - j, 0, 0))
key(ms_arm["neg"], D0 + 50, rot=(R(60), 0, 0)); key(ms_arm["pos"], D0 + 50, rot=(R(60), 0, 0))
key(ms_arm["neg"], D0 + 68, rot=(R(95), 0, R(22))); key(ms_arm["neg"], D0 + 84, rot=(R(60), 0, 0))
# headset from the desk onto her head
HS_DESK, HS_HEAD = (0.45, -0.62, 0.66), (0, -1.17, 1.17)
key(ms_hs, D0, loc=HS_DESK, rot=(0, 0, R(40))); key(ms_hs, D0 + 84, loc=HS_DESK, rot=(0, 0, R(40)))
key(ms_hs, D0 + 104, loc=HS_HEAD, rot=(0, 0, 0))
for tag in ("neg", "pos"):
    key(ms_arm[tag], D0 + 86, rot=(R(70), 0, 0))
    key(ms_arm[tag], D0 + 104, rot=(R(155), 0, 0))
    key(ms_arm[tag], D1, rot=(R(62), 0, 0))
    key(ms_arm[tag], U0, rot=(R(62), 0, 0))
# the briefcase vibrates
V0 = S["vibrate"][0]
for f in range(V0, U0 + 18):
    k = f - V0
    key(case, f, loc=(CASE_REST[0] + 0.008 * math.sin(k * 2.9), CASE_REST[1] + 0.006 * math.cos(k * 3.7), CASE_REST[2]),
        rot=(0, R(2.5) * math.sin(k * 3.3), R(12) + R(3) * math.sin(k * 2.1)))
key(case, V0 - 1, loc=CASE_REST, rot=(0, 0, R(12))); key(case, U0 + 18, loc=CASE_REST, rot=(0, 0, R(12)))
# she takes the phone out, looks at it, raises it to her ear
key(ms_arm["neg"], U0 + 16, rot=(R(95), 0, R(22)))
key(phone, U0 + 15, loc=P_CASE_IN, scale=ZERO)
key(phone, U0 + 22, loc=P_CASE_TOP, rot=(0, 0, R(12)), scale=ONE)
key(phone, U0 + 44, loc=P_LOOK, rot=(R(-15), 0, R(-12)))
key(ms_arm["neg"], U0 + 44, rot=(R(80), 0, R(18)))
key(phone, U0 + 84, loc=P_LOOK, rot=(R(-15), 0, R(-12)))
key(ms_arm["neg"], U0 + 84, rot=(R(80), 0, R(18)))
key(phone, U0 + 108, loc=P_EAR, rot=(0, 0, R(90)))
key(ms_arm["neg"], U0 + 108, rot=(R(150), R(-10), 0))
key_energy(glow, [(1, 0), (U0 + 15, 0), (U0 + 22, 6), (END, 6)])
# final: eyes widen, the yellow drains out of the jacket
F0, F1 = S["final"]
for e in eyes:
    key(e, F0 + 20, scale=(0.085, 0.01, 0.075)); key(e, F0 + 32, scale=(0.105, 0.01, 0.125))
key_color(J, [(1, (0.95, 0.68, 0.10)), (F0 + 30, (0.95, 0.68, 0.10)), (F1, (0.38, 0.40, 0.42))])

# ---------------------------------------------------------------- evening street set
OS = Vector((0, 200, 0))
box("st_road", OS + Vector((0, -3, -0.05)), (60, 8, 0.1), M["asphalt"])
box("st_sidewalk", OS + Vector((0, 2.5, 0.0)), (60, 3, 0.2), M["sidewalk"])
for i in range(-6, 7):
    h = (7, 5, 9, 6, 8)[i % 5]
    box(f"st_bld{i}", OS + Vector((i * 4.4, 6.2, h / 2)), (4.2, 4, h), M["night"])
    for wy in range(2):
        for wx in (-1, 1):
            if (i + wy + wx) % 3:
                box("st_win", OS + Vector((i * 4.4 + wx * 0.9, 4.18, 2.0 + wy * 2.0)), (0.7, 0.02, 0.9), M["window"])
for lx in (-7, 0, 7):
    box("st_pole", OS + Vector((lx, 1.3, 1.7)), (0.1, 0.1, 3.4), M["dark"])
    box("st_lamp", OS + Vector((lx, 1.1, 3.4)), (0.3, 0.6, 0.12), M["lamp"])
    light(f"st_light{lx}", "POINT", OS + Vector((lx, 0.9, 3.1)), 320, (1.0, 0.7, 0.35))
caller = figure("caller", PAL_CALLER, tuple(OS), R(90))
box("caller_scarf", (0, 0, 1.40), (0.36, 0.34, 0.10), M["mustard"], caller["root"])
box("caller_phone", (0.17, -0.02, 0.17), (0.02, 0.09, 0.17), M["dark"], caller["head"])
c0, c1 = S["caller"]
CP0, CP1 = (OS.x - 3.0, OS.y + 2.3, 0.1), (OS.x + 0.6, OS.y + 2.3, 0.1)
walk(caller, c0, c1, CP0, CP1, swing=("neg",))
for f in (c0, c1):
    key(caller["arm_pos"], f, rot=(R(-168), R(-14), 0))
for f in range(c0, c1 + 1, 6):   # walk() keys z; lift him onto the sidewalk
    pass
caller["stage"].location = (0, 0, 0.1)
# phone on the asphalt, a leaf drifting past
box("ap_phone", OS + Vector((2.5, -1.5, 0.008)), (0.09, 0.17, 0.014), M["dark"], rot=(0, 0, R(25)))
box("ap_screen", OS + Vector((2.5, -1.5, 0.017)), (0.078, 0.15, 0.004), M["phone_screen"], rot=(0, 0, R(25)))
light("ap_glow", "POINT", OS + Vector((2.5, -1.5, 0.12)), 1.5, (0.8, 0.9, 1.0))
light("ap_lamp", "SPOT", OS + Vector((2.2, -1.2, 2.5)), 60, (1.0, 0.7, 0.35), spot_size=R(50), spot_blend=0.8).rotation_euler = (0, 0, 0)
leaf = box("ap_leaf", OS + Vector((2.2, -1.3, 0.02)), (0.07, 0.04, 0.004), M["leaf"])
a0, a1 = S["asphalt"]
key(leaf, a0, loc=OS + Vector((2.15, -1.62, 0.03)), rot=(0, 0, 0))
key(leaf, a1, loc=OS + Vector((2.85, -1.38, 0.02)), rot=(R(40), R(20), R(300)))

# ---------------------------------------------------------------- sunny street set
OD = Vector((200, 0, 0))
box("sn_ground", OD + Vector((10, 0, -0.05)), (90, 30, 0.1), M["sand"])
box("sn_road", OD + Vector((10, 0, 0.0)), (90, 3.2, 0.02), M["road"])
cols = [M["yellow"], M["coral"], M["turq"], M["white"]]
for i in range(-8, 14):
    h = (5, 7, 4, 6, 8)[i % 5]
    box(f"sn_bld{i}", OD + Vector((i * 4.3, 7.5, h / 2)), (4.1, 4, h), cols[i % 4])
    box(f"sn_awn{i}", OD + Vector((i * 4.3, 5.2, 2.3)), (2.6, 0.8, 0.08), cols[(i + 2) % 4], rot=(R(-18), 0, 0))
    if i % 2 == 0:
        box("sn_trunk", OD + Vector((i * 4.3 + 2, 3.4, 0.8)), (0.2, 0.2, 1.6), M["brown"])
        box("sn_crown", OD + Vector((i * 4.3 + 2, 3.4, 2.3)), (1.4, 1.4, 1.6), M["green"])
# Mia on a bicycle (local front is +x)
bike = empty("bike", tuple(OD))
for wx in (-0.52, 0.52):
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.34, depth=0.05, location=(wx, 0, 0.34), rotation=(R(90), 0, 0))
    wobj = bpy.context.active_object; wobj.data.materials.append(M["dark"]); wobj.parent = bike
box("bike_frame", (0, 0, 0.62), (1.0, 0.05, 0.06), M["turq"], bike)
box("bike_fork", (0.50, 0, 0.72), (0.05, 0.05, 0.75), M["turq"], bike, rot=(0, R(-15), 0))
box("bike_bar", (0.42, 0, 1.10), (0.05, 0.5, 0.05), M["dark"], bike)
box("bike_seatpost", (-0.28, 0, 0.78), (0.05, 0.05, 0.4), M["turq"], bike)
box("bm_skirt", (-0.22, 0, 1.02), (0.34, 0.36, 0.16), M["coral"], bike)
box("bm_leg", (-0.02, 0.1, 0.72), (0.12, 0.1, 0.6), M["skin"], bike, rot=(0, R(-25), 0))
box("bm_leg2", (-0.12, -0.1, 0.70), (0.12, 0.1, 0.6), M["skin"], bike, rot=(0, R(15), 0))
box("bm_body", (-0.10, 0, 1.36), (0.28, 0.42, 0.58), M["yellow"], bike, rot=(0, R(22), 0))
box("bm_arm", (0.20, 0.22, 1.30), (0.55, 0.09, 0.09), M["yellow"], bike, rot=(0, R(25), 0))
box("bm_arm2", (0.20, -0.22, 1.30), (0.55, 0.09, 0.09), M["yellow"], bike, rot=(0, R(25), 0))
box("bm_head", (0.06, 0, 1.82), (0.30, 0.30, 0.32), M["skin"], bike)
box("bm_haircap", (0.04, 0, 1.99), (0.34, 0.34, 0.08), M["hair"], bike)
hair_fly = box("bm_hair", (-0.38, 0, 1.80), (0.70, 0.34, 0.06), M["hair"], bike, rot=(0, R(-12), 0))
b0, b1 = S["bike"]
BX0, BX1 = OD.x - 9, OD.x + 9
for i, f in enumerate(list(range(b0, b1, 6)) + [b1]):
    t = (f - b0) / (b1 - b0)
    key(bike, f, loc=(BX0 + (BX1 - BX0) * t, 0, 0))
    key(hair_fly, f, rot=(0, R(-12 + (8 if i % 2 else -6)), 0))
# Mia walking and recording a voice message
mia_v = figure("mia_voice", PAL_MIA, tuple(OD), R(90), eyes=True)
box("mv_case", (0, 0, -0.66), (0.10, 0.30, 0.24), M["brown"], mia_v["arm_neg"])
box("mv_phone", (0, -0.06, -0.60), (0.09, 0.014, 0.17), M["dark"], mia_v["arm_pos"])
v0, v1 = S["voice"]
visible(mia_v["stage"], v0, v1)
VX0, VX1 = OD.x - 2.0, OD.x + 2.2
walk(mia_v, v0, v1, (VX0, 1.4, 0), (VX1, 1.4, 0), swing=("neg",))
for f in (v0, v1):
    key(mia_v["arm_pos"], f, rot=(R(-105), 0, 0))

# ---------------------------------------------------------------- rooftop set
OR = Vector((200, 200, 0))
box("rf_slab", OR + Vector((0, 0, -0.05)), (12, 10, 0.1), M["roof"])
for (x, y, sx_, sy_) in ((0, 5, 12, 0.3), (0, -5, 12, 0.3), (6, 0, 0.3, 10), (-6, 0, 0.3, 10)):
    box("rf_parapet", OR + Vector((x, y, 0.25)), (sx_, sy_, 0.5), M["roof"])
for i in range(-7, 8):
    h = (6, 10, 4, 8, 12, 5)[i % 6]
    box(f"rf_sky{i}", OR + Vector((i * 3.2, 16, h / 2 - 6)), (2.8, 3, h + 6), M["skyline"])
poles = [(-5.5, 4.5), (5.5, 4.5), (5.5, -4.5), (-5.5, -4.5)]
for px, py in poles:
    box("rf_pole", OR + Vector((px, py, 1.6)), (0.08, 0.08, 3.2), M["dark"])
for (ax, ay), (bx, by) in ((poles[0], poles[1]), (poles[0], poles[2]), (poles[3], poles[1])):
    for k in range(1, 12):
        t = k / 12
        z = 3.1 - 0.9 * math.sin(math.pi * t)
        box("rf_bulb", OR + Vector((ax + (bx - ax) * t, ay + (by - ay) * t, z)), (0.12, 0.12, 0.12), M["bulb"])
for (x, y) in ((-4.5, 3.6), (4.2, 3.8), (-4.8, -1.5)):
    box("rf_crate", OR + Vector((x, y, 0.3)), (0.8, 0.6, 0.6), M["brown"])
    box("rf_plant", OR + Vector((x, y, 0.85)), (0.5, 0.5, 0.5), M["green"])
mia_r = figure("mia_roof", PAL_MIA, tuple(OR), 0.0, eyes=True)
r0, r1 = S["roof"]
for i, f in enumerate(list(range(r0, r1, 5)) + [r1]):
    t = (f - r0) / (r1 - r0)
    key(mia_r["root"], f, loc=(OR.x + 0.3 * math.sin(t * 6.28), OR.y + 0.2 * math.cos(t * 6.28), 0.12 if i % 2 else 0.0),
        rot=(0, 0, t * R(360)))
    key(mia_r["arm_neg"], f, rot=(R(-150 + (25 if i % 2 else -15)), R(-20), 0))
    key(mia_r["arm_pos"], f, rot=(R(-150 + (-15 if i % 2 else 25)), R(20), 0))

# ---------------------------------------------------------------- macro sets (built 10x larger)
OK = Vector((-200, 0, 0))     # keyboard: the operator ends the call
box("kb_desk", OK + Vector((0, 0, -0.1)), (14, 9, 0.2), M["desk"])
box("kb_base", OK + Vector((0, 0, 0.06)), (4.2, 1.5, 0.12), M["part"])
for r_ in range(4):
    for c_ in range(13):
        if c_ >= 11 and r_ in (1, 2):
            continue
        box("kb_key", OK + Vector((-1.75 + c_ * 0.29, -0.5 + r_ * 0.3, 0.17)), (0.23, 0.23, 0.1), M["desk"])
enter = box("kb_enter", OK + Vector((1.59, -0.05, 0.17)), (0.52, 0.53, 0.1), M["white"])
box("kb_monitor", OK + Vector((0, 4.2, 2.2)), (6, 0.3, 3.6), M["part"])
kscr = mat("kb_screen", (0.1, 0.2, 0.22), (0.45, 0.9, 0.95), 2.5)
box("kb_screen", OK + Vector((0, 4.03, 2.2)), (5.5, 0.05, 3.1), kscr)
hand = empty("kb_hand", OK + Vector((1.75, -1.2, 0.9)))
box("kb_palm", (0.15, -0.5, 0.1), (0.9, 1.0, 0.35), M["skin"], hand)
box("kb_finger", (-0.15, 0.45, 0.0), (0.2, 0.95, 0.2), M["skin"], hand, rot=(R(-12), 0, 0))
box("kb_sleeve", (0.15, -1.7, 0.15), (1.0, 1.5, 0.5), M["suit"], hand)
k0, k1 = S["keypress"]
HP = OK + Vector((1.75, -1.2, 0.95))
key(hand, k0, loc=HP + Vector((0.3, -0.6, 0.5))); key(hand, k0 + 34, loc=HP)
key(hand, k0 + 40, loc=HP + Vector((0, 0, -0.52))); key(hand, k0 + 48, loc=HP + Vector((0, 0, -0.45)))
key(hand, k1, loc=HP + Vector((0.1, -0.3, 0.3)))
EP = Vector(enter.location)
key(enter, k0 + 36, loc=EP); key(enter, k0 + 40, loc=EP + Vector((0, 0, -0.05))); key(enter, k0 + 52, loc=EP)
light("kb_spot", "SPOT", OK + Vector((0.5, -1, 8)), 2200, (0.75, 0.95, 1.0), spot_size=R(40), spot_blend=0.7)
light("kb_glow", "POINT", OK + Vector((0, 3.0, 2.0)), 250, (0.45, 0.9, 0.95))

OC = Vector((-200, 60, 0))    # desk phone with the CALL key
box("cp_desk", OC + Vector((0, 0, -0.1)), (14, 9, 0.2), M["desk"])
box("cp_base", OC + Vector((0, 0, 0.2)), (2.6, 3.2, 0.4), M["part"])
box("cp_display", OC + Vector((0, 1.05, 0.43)), (2.0, 0.6, 0.06), M["dark"])
for r_ in range(4):
    for c_ in range(3):
        box("cp_key", OC + Vector((-0.75 + c_ * 0.42, -1.1 + r_ * 0.4, 0.44)), (0.3, 0.28, 0.08), M["desk"])
call_m = mat("cp_call", (0.75, 0.8, 0.85), (0.3, 1.0, 0.5), 0.0)
call_key = box("cp_callkey", OC + Vector((0.72, -0.5, 0.46)), (0.85, 0.85, 0.12), call_m)
hand2 = empty("cp_hand", OC + Vector((0.9, -1.75, 1.2)))
box("cp_palm", (0.15, -0.5, 0.1), (0.9, 1.0, 0.35), M["skin"], hand2)
box("cp_finger", (-0.15, 0.45, 0.0), (0.2, 0.95, 0.2), M["skin"], hand2, rot=(R(-12), 0, 0))
box("cp_nail", (-0.15, 0.86, 0.02), (0.18, 0.16, 0.08), M["coral"], hand2, rot=(R(-12), 0, 0))
box("cp_sleeve", (0.15, -1.7, 0.15), (1.0, 1.5, 0.5), M["yellow"], hand2)
p0, p1 = S["call"]
HC = OC + Vector((0.9, -1.75, 1.2))
key(hand2, p0, loc=HC + Vector((0.4, -0.8, 0.7))); key(hand2, p0 + 20, loc=HC)
key(hand2, p0 + 26, loc=HC + Vector((0, 0, -0.5))); key(hand2, p1, loc=HC + Vector((0, 0, -0.46)))
CK = Vector(call_key.location)
key(call_key, p0 + 23, loc=CK); key(call_key, p0 + 26, loc=CK + Vector((0, 0, -0.05)))
key_emission(call_m, [(1, 0), (p0 + 24, 0), (p0 + 27, 6)])
light("cp_spot", "SPOT", OC + Vector((0.3, -0.8, 8)), 2200, (0.75, 0.95, 1.0), spot_size=R(40), spot_blend=0.7)

# ---------------------------------------------------------------- environment per shot
OFFICE = ((0.01, 0.025, 0.02), 0.15)
for name in ("open1", "open2", "keypress", "door", "walk", "desk", "call", "vibrate", "unknown", "final"):
    env(*S[name], *OFFICE)
for name in ("caller", "asphalt"):
    env(*S[name], (0.02, 0.04, 0.09), 0.25)
for name in ("bike", "voice"):
    env(*S[name], (0.45, 0.80, 0.85), 1.0, 4.0)
env(*S["roof"], (0.95, 0.48, 0.32), 0.9, 3.0, (1.0, 0.6, 0.35))

# ---------------------------------------------------------------- cameras
HERO = (-0.92, -1.0, 1.15)
shot("01_opening_floor", *S["open1"], [
    (0.0, (-3.3, -0.25, 0.07), HERO, 15),
    (1.0, (-3.15, -0.5, 0.65), HERO, 17)])
shot("02_caller", *S["caller"], dense(lambda t: (
    t, (CP0[0] + (CP1[0] - CP0[0]) * t + 1.3, OS.y - 2.4, 1.4), (CP0[0] + (CP1[0] - CP0[0]) * t + 0.3, CP0[1], 1.25), 32)))
shot("03_opening_rise", *S["open2"], [
    (0.0, (-3.05, -0.7, 0.9), HERO, 18),
    (0.30, (-2.5, -2.3, 1.55), (-0.6, -0.5, 1.0), 22),
    (0.86, (0.0, -0.7, 12.4), (0, 0.25, 0), 24),
    (1.0, (0.0, -0.7, 12.9), (0, 0.25, 0), 24)])
shot("04_key_press", *S["keypress"], [
    (0.0, tuple(OK + Vector((-3.6, -4.2, 1.7))), tuple(OK + Vector((1.0, -0.1, 0.3))), 40),
    (1.0, tuple(OK + Vector((-2.8, -3.6, 1.5))), tuple(OK + Vector((1.2, -0.1, 0.3))), 45)])
shot("05_phone_on_asphalt", *S["asphalt"], [
    (0.0, tuple(OS + Vector((2.42, -2.05, 0.75))), tuple(OS + Vector((2.5, -1.5, 0))), 40),
    (1.0, tuple(OS + Vector((2.45, -1.95, 0.6))), tuple(OS + Vector((2.5, -1.5, 0))), 44)])
shot("06_bicycle", *S["bike"], dense(lambda t: (
    t, (BX0 + (BX1 - BX0) * t + 2.2, -5.2, 1.1), (BX0 + (BX1 - BX0) * t + 0.6, 0, 1.15), 30)))
shot("07_rooftop", *S["roof"], [
    (0.0, tuple(OR + Vector((-2.4, -3.4, 0.6))), tuple(OR + Vector((0, 0, 1.25))), 30),
    (1.0, tuple(OR + Vector((-0.6, -3.8, 0.8))), tuple(OR + Vector((0, 0, 1.25))), 30)])
shot("08_voice_message", *S["voice"], dense(lambda t: (
    t, (VX0 + (VX1 - VX0) * t + 3.2, 0.3, 1.45), (VX0 + (VX1 - VX0) * t, 1.4, 1.2), 30)))
shot("09_door", *S["door"], [
    (0.0, (-3.3, 0.9, 1.4), (DOOR_X, 5.4, 1.15), 28),
    (1.0, (-3.9, 1.5, 1.4), (DOOR_X, 5.0, 1.15), 30)])
shot("10_walk_with_boss", *S["walk"], dense(lambda t: (
    t, (-8.5 + 7.2 * t - 3.0, 4.3, 1.65), (-8.5 + 7.2 * t + 3.0, 1.6, 0.9), 24), n=20))
MX = 6 - 0.92   # world x of Mia's seat
shot("11_at_the_desk", *S["desk"], [
    (0.0, (MX - 2.0, -0.25, 1.35), (MX - 0.1, -0.95, 1.0), 32),
    (1.0, (MX - 1.8, -0.3, 1.35), (MX - 0.1, -1.0, 1.05), 34)])
shot("12_call_key", *S["call"], [
    (0.0, tuple(OC + Vector((-3.6, -4.6, 2.6))), tuple(OC + Vector((0.5, -0.4, 0.4))), 45),
    (1.0, tuple(OC + Vector((-3.0, -4.0, 2.3))), tuple(OC + Vector((0.6, -0.45, 0.4))), 50)])
shot("13_briefcase_vibrates", *S["vibrate"], [
    (0.0, (MX - 1.75, 0.0, 1.2), (MX - 0.5, -0.45, 0.9), 34),
    (1.0, (MX - 1.6, -0.05, 1.15), (MX - 0.5, -0.45, 0.9), 38)])
shot("14_unknown", *S["unknown"], [
    (0.0, (MX - 1.15, -2.15, 1.55), (MX - 0.35, -0.8, 1.05), 35),
    (0.7, (MX - 1.05, -2.05, 1.55), (MX - 0.35, -0.8, 1.1), 38),
    (1.0, (MX - 1.6, -2.3, 1.55), (MX - 0.1, -1.1, 1.3), 42)])
shot("15_final_close_up", *S["final"], [
    (0.0, (MX + 0.05, -0.44, 1.32), (MX, -1.17, 1.24), 19),
    (1.0, (MX + 0.02, -0.50, 1.32), (MX, -1.17, 1.27), 24)])

# ---------------------------------------------------------------- render
scene.render.image_settings.file_format = "PNG"
if stills:
    for f in stills:
        scene.frame_set(f)
        for mk in sorted(scene.timeline_markers, key=lambda m: m.frame):
            if mk.frame <= f and mk.camera:
                scene.camera = mk.camera
        scene.render.filepath = f"{out_dir}/still_{f:04d}.png"
        bpy.ops.render.render(write_still=True)
else:
    scene.render.filepath = f"{out_dir}/f_"
    for a, b in (ranges or [(1, END)]):
        scene.frame_start, scene.frame_end = a, b
        bpy.ops.render.render(animation=True)
