"""Modelo 3D paramétrico. Executar com Blender 4.3 em segundo plano."""

import bpy as b, math, json, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from math import pi, sin, cos, exp, sqrt

b.ops.wm.read_factory_settings(use_empty=True)
s = b.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = 18
s.cycles.use_denoising = False
s.render.film_transparent = True
s.render.resolution_percentage = 100
s.world = b.data.worlds.new("Luz")
s.world.color = (0.34, 0.36, 0.42)
s.view_settings.look = "AgX - Medium High Contrast"


def mat(name, c, metal=0, rough=0.35, grain=None):
    m = b.data.materials.new(name)
    m.use_nodes = True
    tree = m.node_tree
    bs = tree.nodes.get("Principled BSDF")
    for k, v in [("Base Color", (*c, 1)), ("Metallic", metal), ("Roughness", rough)]:
        bs.inputs[k].default_value = v
    if grain:

        def node(k):
            return tree.nodes.new("ShaderNode" + k)

        def link(a, i, z, j):
            tree.links.new(a.outputs[i], z.inputs[j])

        co = node("TexCoord")
        mp = node("Mapping")
        ns = node("TexNoise")
        r = node("ValToRGB")
        mp.inputs["Scale"].default_value = (2, 48, 9)
        ns.inputs["Scale"].default_value = 3
        ns.inputs["Detail"].default_value = 4
        for e, v, p in zip(r.color_ramp.elements, [grain, c], [0.25, 0.72]):
            e.color = (*v, 1)
            e.position = p
        link(co, "Generated", mp, 0)
        link(mp, 0, ns, 0)
        link(ns, 0, r, 0)
        link(r, 0, bs, "Base Color")
    return m


wood = mat("Jacarandá", (0.18, 0.060, 0.023), 0, 0.4, (0.026, 0.008, 0.005))
eb = mat("Ébano", (0.078, 0.034, 0.021), 0, 0.46, (0.012, 0.006, 0.006))
top = mat("Cedro", (0.86, 0.43, 0.125), 0, 0.3, (0.53, 0.2, 0.044))
sil = mat("Níquel", (0.76, 0.75, 0.68), 0.88, 0.23)
brass = mat("Latão", (0.84, 0.48, 0.15), 0.8, 0.26)
bone = mat("Marfim sintético", (0.88, 0.78, 0.56))
nylon = mat("Náilon", (0.75, 0.74, 0.68), 0.26, 0.25)
dark = mat("Fundo", (0.005, 0.002, 0.001))


def finish(m, bevel=0):
    o = b.context.object
    o.data.materials.append(m)
    if bevel:
        mod = o.modifiers.new("borda", "BEVEL")
        mod.width = bevel
        mod.segments = 4
        mod.harden_normals = True
    return o


def box(x, y, z, a, h, k, m, r=0.02):
    b.ops.mesh.primitive_cube_add(size=1, location=(x, y, z))
    o = b.context.object
    o.dimensions = (a, h, k)
    b.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(m, r)


def rod(a, z, r, m):
    v = Vector(z) - Vector(a)
    b.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=r, depth=v.length, location=(Vector(z) + Vector(a)) * 0.5
    )
    o = finish(m)
    o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    for p in o.data.polygons:
        p.use_smooth = abs(p.normal.z) < 0.1


def disk(x, y, z, r, m):
    b.ops.mesh.primitive_cylinder_add(
        vertices=128, radius=r, depth=0.032, location=(x, y, z)
    )
    finish(m)


def solid(pts, lo, hi, m, r):
    n = len(pts)
    mesh = b.data.meshes.new(m.name)
    mesh.from_pydata(
        [(x, y, z) for z in [lo, hi] for x, y in pts],
        [],
        [list(reversed(range(n))), list(range(n, 2 * n))]
        + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)],
    )
    obj = b.data.objects.new(m.name, mesh)
    s.collection.objects.link(obj)
    b.context.view_layer.objects.active = obj
    finish(m, r)


def fret(k):
    return 65 * (1 - 2 ** (-k / 12))


def width(x):
    return 2.6 + 0.013 * x


def sy(k, x):
    return (3.5 - k) * (0.87 + 0.0026 * x)


for end, z, h, m, r in [(35, -2.5, -0.68, wood, 0.64), (43, -0.72, 0, eb, 0.055)]:
    solid(
        [(0, -width(0)), (end, -width(end)), (end, width(end)), (0, width(0))],
        z,
        h,
        m,
        r,
    )
for k in range(1, 20):
    x = fret(k)
    w = width(x) - 0.04
    rod((x, -w, 0.014), (x, w, 0.014), 0.099, sil)
    if k in [3, 5, 7, 9, 12]:
        for y in ([0.85, -0.85] if k == 12 else [0]):
            disk((x + fret(k - 1)) / 2, y, 0.005, 0.147, bone)
        rod(
            ((x + fret(k - 1)) / 2, -width(x), -0.36),
            ((x + fret(k - 1)) / 2, -width(x) - 0.016, -0.36),
            0.085,
            bone,
        )
box(-0.19, 0, -0.16, 0.42, 5.21, 0.78, bone, 0.065)
solid(
    [
        (-18, -3.7),
        (-5, -3.25),
        (-1, -2.57),
        (0, -2.59),
        (0, 2.59),
        (-1, 2.57),
        (-5, 3.25),
        (-18, 3.7),
    ],
    -2.4,
    -0.63,
    wood,
    0.17,
)
for sign in [-1, 1]:
    box(-10.4, sign * 1.72, -0.635, 11.8, 1.49, 0.04, dark)
    for j in range(3):
        x = -5.9 - 4.25 * j
        rod((x, sign * 1.02, -0.51), (x, sign * 2.39, -0.51), 0.45, bone)
        rod((x, sign * 3.2, -1.3), (x, sign * 4.44, -1.3), 0.16, brass)
        box(x, sign * 4.58, -1.3, 1.85, 0.86, 1.08, bone, 0.4)
half = []
for j in range(241):
    u = j / 240
    half.append(
        (
            32.5 + 48 * u,
            37
            * (u * (1 - u)) ** 0.48
            * (
                1
                - 0.34 * exp(-(((u - 0.41) / 0.138) ** 2))
                + 0.16 * sin((u - 0.5) * 6.28)
            ),
        )
    )
outline = [(x, -y) for x, y in half] + half[-2:0:-1]
for z, h, m in [(-10, -1, wood), (-1.02, -0.8, bone), (-0.81, -0.68, top)]:
    solid(outline, z, h, m, 0.05)
for j, (r, m) in enumerate(
    [
        (6.8, eb),
        (6.6, bone),
        (6.42, wood),
        (6.14, brass),
        (5.91, eb),
        (5.35, bone),
        (5.19, wood),
        (4.94, eb),
        (4.74, bone),
        (4.6, dark),
    ]
):
    disk(48, 0, -0.663 + j * 0.006, r, m)
box(65, 0, -0.35, 3.2, 18, 0.7, wood, 0.12)
box(65, 0, 0.13, 0.27, 8, 0.52, bone)
for k in range(1, 7):
    r = [0.046, 0.052, 0.059, 0.055, 0.07, 0.084][k - 1]
    m = nylon if k <= 3 else sil
    rod((0, sy(k, 0), 0.27), (65, sy(k, 65), 0.44), r, m)
    rod((-0.38, sy(k, 0), 0.27), (0, sy(k, 0), 0.27), r, m)
    rod(
        (-0.38, sy(k, 0), 0.27),
        (-5.9 - 4.25 * min(k - 1, 6 - k), 1.75 * (1 if k <= 3 else -1), -0.01),
        r,
        m,
    )


def aim(o, t):
    o.rotation_euler = (Vector(t) - o.location).to_track_quat("-Z", "Y").to_euler()


for pos, power, size in [
    ((6, 13, 22), 8200, 22),
    ((18, -16, 12), 2800, 14),
    ((61, 10, 25), 9700, 27),
    ((-12, -14, 20), 4400, 14),
]:
    b.ops.object.light_add(type="AREA", location=pos)
    o = b.context.object
    o.data.energy = power
    o.data.shape = "DISK"
    o.data.size = size
    aim(o, (pos[0], 0, 0))
b.ops.object.camera_add()
cam = s.camera = b.context.object
cam.data.clip_end = 500
for tag, pos, target, lens, w, h in [
    ("braco", (7.6, -25, 47), (10.3, 0, -0.34), 77, 1920, 664),
    ("inteiro", (25, -45, 136), (31, 0, -1), 46, 1920, 930),
]:
    cam.location = pos
    aim(cam, target)
    cam.data.lens = lens
    s.render.resolution_x = w
    s.render.resolution_y = h
    b.context.view_layer.update()

    def project(x, y, z):
        v = world_to_camera_view(s, cam, Vector((x, y, z)))
        return [round(w * v.x), round(h * (1 - v.y))]

    if tag == "braco":
        out = {}
        for k in range(1, 7):
            for j in range(7):
                x = (fret(j) + fret(j - 1)) * 0.5 if j else -1.39
                out[str(k * 10 + j)] = project(
                    x, sy(k, x), 0.27 + 0.17 * x / 65 if j else 0.14
                )
        json.dump(out, open("perspectiva/pontos.json", "w"))
    s.render.filepath = os.path.abspath("perspectiva/" + tag + ".png")
    b.ops.render.render(write_still=True)
