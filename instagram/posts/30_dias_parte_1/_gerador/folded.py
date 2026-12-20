# -*- coding: utf-8 -*-
"""Foto realista (render 3D Cycles) de uma camiseta dobrada com a arte original da loja.

Uso: python3 folded.py <arte.png> <cor: preta|branca> <cenario: madeira|concreto|linho> <saida.png> [amostras] [escala]
Requer o módulo bpy (pip install bpy).
"""
import math
import random
import sys

import bpy
from mathutils import Vector

ART, COR, CEN, OUT = sys.argv[1:5]
SAMPLES = int(sys.argv[5]) if len(sys.argv) > 5 else 128
SCALE = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
random.seed(hash((ART, CEN)) & 0xffff)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = "CYCLES"
S.cycles.device = "CPU"
S.cycles.samples = SAMPLES
S.cycles.use_denoising = True
S.render.resolution_x = int(1080 * SCALE)
S.render.resolution_y = int(1350 * SCALE)
S.render.filepath = OUT
S.view_settings.view_transform = "Standard"
try:
    S.view_settings.look = "AgX - Medium High Contrast"
except TypeError:
    pass
S.view_settings.exposure = float(__import__("os").environ.get("EXPO", "-0.15" if COR == "preta" else "-0.55"))
if __import__("os").environ.get("VT"): S.view_settings.view_transform = __import__("os").environ["VT"]
if __import__("os").environ.get("LOOK"): S.view_settings.look = __import__("os").environ["LOOK"]

W, H, T = 0.30, 0.38, 0.028  # camiseta dobrada: 30 x 38 cm, 2,8 cm de altura
ROT = math.radians(random.uniform(-9, -4))


def node_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def link(nt, a, b):
    nt.links.new(a, b)


# ------------------------------------------------------------------ mesa / superfície
bpy.ops.mesh.primitive_plane_add(size=3)
table = bpy.context.object
m, nt, out = node_mat("mesa")
bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
tc = nt.nodes.new("ShaderNodeTexCoord")
bump = nt.nodes.new("ShaderNodeBump")
ramp = nt.nodes.new("ShaderNodeValToRGB")
if CEN == "madeira":
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (0, 0, math.radians(90) + ROT * 0.4)
    link(nt, tc.outputs["Object"], mp.inputs["Vector"])
    warp = nt.nodes.new("ShaderNodeTexNoise")
    warp.inputs["Scale"].default_value = 3.0
    warp.inputs["Detail"].default_value = 3
    wmix = nt.nodes.new("ShaderNodeMix")
    wmix.data_type = "VECTOR"
    wmix.inputs["Factor"].default_value = 0.035
    link(nt, mp.outputs["Vector"], warp.inputs["Vector"])
    link(nt, mp.outputs["Vector"], wmix.inputs[4])
    link(nt, warp.outputs["Color"], wmix.inputs[5])
    gmp = nt.nodes.new("ShaderNodeMapping")
    gmp.inputs["Scale"].default_value = (2.0, 70.0, 2.0)
    link(nt, wmix.outputs[1], gmp.inputs["Vector"])
    grain = nt.nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 1.0
    grain.inputs["Detail"].default_value = 8
    grain.inputs["Roughness"].default_value = 0.6
    link(nt, gmp.outputs["Vector"], grain.inputs["Vector"])
    big = nt.nodes.new("ShaderNodeTexNoise")
    big.inputs["Scale"].default_value = 4
    link(nt, mp.outputs["Vector"], big.inputs["Vector"])
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.inputs["Scale"].default_value = 1.0
    brick.inputs["Mortar Size"].default_value = 0.0015
    brick.inputs["Brick Width"].default_value = 1.6
    brick.inputs["Row Height"].default_value = 0.14
    brick.offset = 0.37
    link(nt, mp.outputs["Vector"], brick.inputs["Vector"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "FLOAT"
    mix.inputs["Factor"].default_value = 0.35
    link(nt, grain.outputs["Fac"], mix.inputs[2])
    link(nt, big.outputs["Fac"], mix.inputs[3])
    link(nt, mix.outputs[0], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[1].position = 0.8
    ramp.color_ramp.elements[0].color = (0.23, 0.12, 0.055, 1)
    ramp.color_ramp.elements[1].color = (0.46, 0.28, 0.15, 1)
    seam = nt.nodes.new("ShaderNodeMix")
    seam.data_type = "RGBA"
    seam.blend_type = "MULTIPLY"
    link(nt, brick.outputs["Fac"], seam.inputs["Factor"])
    link(nt, ramp.outputs["Color"], seam.inputs[6])
    seam.inputs[7].default_value = (0.25, 0.2, 0.17, 1)
    bsdf.inputs["Roughness"].default_value = 0.42
    bump.inputs["Strength"].default_value = 0.12
    hb = nt.nodes.new("ShaderNodeMath")
    hb.operation = "SUBTRACT"
    link(nt, grain.outputs["Fac"], hb.inputs[0])
    link(nt, brick.outputs["Fac"], hb.inputs[1])
    link(nt, hb.outputs[0], bump.inputs["Height"])
    link(nt, seam.outputs[2], bsdf.inputs["Base Color"])
    link(nt, bump.outputs["Normal"], bsdf.inputs["Normal"])
elif CEN == "concreto":
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 9.0
    noise.inputs["Detail"].default_value = 15.0
    noise.inputs["Roughness"].default_value = 0.65
    fine = nt.nodes.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value = 400.0
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "FLOAT"
    mix.inputs["Factor"].default_value = 0.3
    link(nt, tc.outputs["Object"], noise.inputs["Vector"])
    link(nt, tc.outputs["Object"], fine.inputs["Vector"])
    link(nt, noise.outputs["Fac"], mix.inputs[2])
    link(nt, fine.outputs["Fac"], mix.inputs[3])
    link(nt, mix.outputs[0], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].position = 0.3
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[0].color = (0.30, 0.30, 0.29, 1)
    ramp.color_ramp.elements[1].color = (0.56, 0.55, 0.53, 1)
    bsdf.inputs["Roughness"].default_value = 0.8
    bump.inputs["Strength"].default_value = 0.25
    link(nt, fine.outputs["Fac"], bump.inputs["Height"])
else:  # linho (lençol/toalha de mesa)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (0, 0, ROT * 0.5)
    w1 = nt.nodes.new("ShaderNodeTexWave")
    w1.inputs["Scale"].default_value = 900
    w1.inputs["Distortion"].default_value = 1.5
    w2 = nt.nodes.new("ShaderNodeTexWave")
    w2.bands_direction = "Y"
    w2.inputs["Scale"].default_value = 900
    w2.inputs["Distortion"].default_value = 1.5
    folds = nt.nodes.new("ShaderNodeTexNoise")
    folds.inputs["Scale"].default_value = 2.5
    folds.inputs["Detail"].default_value = 3
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "FLOAT"
    mix.inputs["Factor"].default_value = 0.5
    link(nt, tc.outputs["Object"], mp.inputs["Vector"])
    for n in (w1, w2, folds):
        link(nt, mp.outputs["Vector"], n.inputs["Vector"])
    link(nt, w1.outputs["Fac"], mix.inputs[2])
    link(nt, w2.outputs["Fac"], mix.inputs[3])
    link(nt, folds.outputs["Fac"], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].color = (0.36, 0.33, 0.29, 1)
    ramp.color_ramp.elements[1].color = (0.48, 0.45, 0.40, 1)
    bsdf.inputs["Roughness"].default_value = 0.9
    bsdf.inputs["Sheen Weight"].default_value = 0.4
    bump.inputs["Strength"].default_value = 0.15
    link(nt, mix.outputs[0], bump.inputs["Height"])
if CEN != "madeira":
    link(nt, ramp.outputs["Color"], bsdf.inputs["Base Color"])
    link(nt, bump.outputs["Normal"], bsdf.inputs["Normal"])
link(nt, bsdf.outputs["BSDF"], out.inputs["Surface"])
table.data.materials.append(m)

# ------------------------------------------------------------------ camiseta dobrada
bpy.ops.mesh.primitive_cube_add(size=1)
body = bpy.context.object
body.scale = (W, H, T)
body.location = (0, 0, T / 2 + 0.0005)
bpy.ops.object.transform_apply(scale=True)
bv = body.modifiers.new("bevel", "BEVEL")
bv.width = T * 0.47
bv.segments = 10
bv.limit_method = "NONE"
sub = body.modifiers.new("sub", "SUBSURF")
sub.levels = sub.render_levels = 4
# ondulação leve do tecido (dobrado à mão, não passado a ferro)
tex = bpy.data.textures.new("ondas", "CLOUDS")
tex.noise_scale = 0.05
tex.noise_depth = 3
d = body.modifiers.new("disp", "DISPLACE")
d.texture = tex
d.strength = 0.009
d.mid_level = 0.5
d.texture_coords = "GLOBAL"
# leve abaulado no centro (o volume das mangas dobradas por baixo)
tex2 = bpy.data.textures.new("abaulado", "BLEND")
tex2.progression = "SPHERICAL"
d2 = body.modifiers.new("disp2", "DISPLACE")
d2.texture = tex2
d2.direction = "Z"
d2.strength = 0.006
d2.texture_coords = "LOCAL"
# contorno levemente irregular (dobrado à mão)
for ax, nm in (("X", "wx"), ("Y", "wy")):
    tx = bpy.data.textures.new(nm, "CLOUDS")
    tx.noise_scale = 0.16
    dd = body.modifiers.new(nm, "DISPLACE")
    dd.texture = tx
    dd.direction = ax
    dd.strength = 0.012
    dd.texture_coords = "GLOBAL"
# vincos longos e macios
tv = bpy.data.textures.new("vincos", "DISTORTED_NOISE")
tv.noise_scale = 0.12
tv.distortion = 2.5
dv = body.modifiers.new("vincos", "DISPLACE")
dv.texture = tv
dv.direction = "Z"
dv.strength = 0.004
dv.texture_coords = "GLOBAL"
for p in body.data.polygons:
    p.use_smooth = True

dark = COR == "preta"
base_rgb = (0.0045, 0.0045, 0.005, 1) if dark else (0.70, 0.70, 0.68, 1)

# collar centre in local coords
CY = H / 2 - 0.068


def fabric_nodes(nt, out, extra_print=True):
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = base_rgb
    bsdf.inputs["Roughness"].default_value = 0.88
    bsdf.inputs["Sheen Weight"].default_value = 0.12 if dark else 0.1
    bsdf.inputs["Sheen Roughness"].default_value = 0.45
    tc = nt.nodes.new("ShaderNodeTexCoord")
    # malha de algodão (trama) + amassados
    knit = nt.nodes.new("ShaderNodeTexWave")
    knit.inputs["Scale"].default_value = 1400
    knit.inputs["Distortion"].default_value = 2.0
    knit.inputs["Detail"].default_value = 1.0
    crum = nt.nodes.new("ShaderNodeTexNoise")
    crum.inputs["Scale"].default_value = 35
    crum.inputs["Detail"].default_value = 6
    crease = nt.nodes.new("ShaderNodeTexWave")
    crease.inputs["Scale"].default_value = 6
    crease.inputs["Distortion"].default_value = 6
    crease.inputs["Detail"].default_value = 2
    m1 = nt.nodes.new("ShaderNodeMath")
    m1.operation = "MULTIPLY_ADD"
    m1.inputs[1].default_value = 0.35
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MULTIPLY_ADD"
    m2.inputs[1].default_value = 0.2
    for n in (knit, crum, crease):
        link(nt, tc.outputs["Object"], n.inputs["Vector"])
    link(nt, knit.outputs["Fac"], m1.inputs[0])
    link(nt, crum.outputs["Fac"], m1.inputs[2])
    link(nt, crease.outputs["Fac"], m2.inputs[0])
    link(nt, m1.outputs[0], m2.inputs[2])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.4
    bump.inputs["Distance"].default_value = 0.0006
    link(nt, m2.outputs[0], bump.inputs["Height"])
    link(nt, bump.outputs["Normal"], bsdf.inputs["Normal"])
    if not extra_print:
        link(nt, bsdf.outputs["BSDF"], out.inputs["Surface"])
        return
    # estampa (arte original) na frente, abaixo da gola
    img = bpy.data.images.load(ART)
    iw, ih = img.size
    aw = 0.215
    ah = aw * ih / iw
    top = CY - 0.085  # topo da arte, abaixo da gola
    cy = top - ah / 2
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.vector_type = "TEXTURE"
    mp.inputs["Location"].default_value = (-0.5 * aw, cy - 0.5 * ah, 0)
    mp.inputs["Scale"].default_value = (aw, ah, 1)
    it = nt.nodes.new("ShaderNodeTexImage")
    it.image = img
    it.extension = "CLIP"
    it.interpolation = "Cubic"
    link(nt, tc.outputs["Object"], mp.inputs["Vector"])
    link(nt, mp.outputs["Vector"], it.inputs["Vector"])
    # só na face de cima
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    link(nt, geo.outputs["Normal"], sep.inputs[0])
    gt = nt.nodes.new("ShaderNodeMath")
    gt.operation = "GREATER_THAN"
    gt.inputs[1].default_value = 0.6
    link(nt, sep.outputs["Z"], gt.inputs[0])
    fac = nt.nodes.new("ShaderNodeMath")
    fac.operation = "MULTIPLY"
    link(nt, it.outputs["Alpha"], fac.inputs[0])
    link(nt, gt.outputs[0], fac.inputs[1])
    ink = nt.nodes.new("ShaderNodeBsdfPrincipled")
    # a tinta herda a textura do tecido (DTF/DTG fino), um pouco menos opaca
    tint = nt.nodes.new("ShaderNodeMix")
    tint.data_type = "RGBA"
    # na peça preta a cena é mais clara: sem escurecer a tinta, o vermelho estoura e o laranja vira amarelo
    tint.inputs["Factor"].default_value = 0.42 if dark else 0.0
    link(nt, it.outputs["Color"], tint.inputs[6])
    tint.inputs[7].default_value = base_rgb
    link(nt, tint.outputs[2], ink.inputs["Base Color"])
    ink.inputs["Roughness"].default_value = 0.62
    ink.inputs["Sheen Weight"].default_value = 0.1
    b2 = nt.nodes.new("ShaderNodeBump")
    b2.inputs["Strength"].default_value = 0.12
    b2.inputs["Distance"].default_value = 0.0006
    link(nt, m2.outputs[0], b2.inputs["Height"])
    link(nt, b2.outputs["Normal"], ink.inputs["Normal"])
    mixs = nt.nodes.new("ShaderNodeMixShader")
    link(nt, fac.outputs[0], mixs.inputs[0])
    link(nt, bsdf.outputs["BSDF"], mixs.inputs[1])
    link(nt, ink.outputs["BSDF"], mixs.inputs[2])
    link(nt, mixs.outputs[0], out.inputs["Surface"])


m, nt, out = node_mat("camiseta")
fabric_nodes(nt, out)
body.data.materials.append(m)

# gola canelada
bpy.ops.mesh.primitive_torus_add(major_radius=0.0665, minor_radius=0.006, major_segments=96, minor_segments=16,
                                 location=(0, CY, T + 0.0045))
col = bpy.context.object
col.scale = (1.0, 0.88, 0.6)
for p in col.data.polygons:
    p.use_smooth = True
m, nt, out = node_mat("gola")
bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
bsdf.inputs["Base Color"].default_value = base_rgb
bsdf.inputs["Roughness"].default_value = 0.85
bsdf.inputs["Sheen Weight"].default_value = 0.2
uv = nt.nodes.new("ShaderNodeTexCoord")
rib = nt.nodes.new("ShaderNodeTexWave")
rib.bands_direction = "X"
rib.inputs["Scale"].default_value = 70
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
link(nt, uv.outputs["UV"], rib.inputs["Vector"])
bump = nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.5
link(nt, rib.outputs["Fac"], bump.inputs["Height"])
link(nt, bump.outputs["Normal"], bsdf.inputs["Normal"])
link(nt, bsdf.outputs["BSDF"], out.inputs["Surface"])
col.data.materials.append(m)
# costas da gola, por dentro (tecido rebaixado e na sombra)
bpy.ops.mesh.primitive_circle_add(vertices=96, radius=0.064, fill_type="NGON", location=(0, CY, T + 0.0058))
inner = bpy.context.object
inner.scale = (1.0, 0.88, 1)
m, nt, out = node_mat("dentro")
_b = base_rgb
base_rgb = tuple(c * (0.4 if dark else 0.8) for c in _b[:3]) + (1,)
fabric_nodes(nt, out, extra_print=False)
base_rgb = _b
inner.data.materials.append(m)
# etiqueta interna
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, CY + 0.04, T + 0.0062))
lab = bpy.context.object
lab.scale = (0.022, 0.011, 1)
m, nt, out = node_mat("etiqueta")
b = nt.nodes.new("ShaderNodeBsdfPrincipled")
b.inputs["Base Color"].default_value = (0.35, 0.34, 0.32, 1) if dark else (0.05, 0.05, 0.05, 1)
b.inputs["Roughness"].default_value = 0.6
link(nt, b.outputs["BSDF"], out.inputs["Surface"])
lab.data.materials.append(m)

# agrupa e gira a peça
shirt = [body, col, inner, lab]
pivot = bpy.data.objects.new("pivot", None)
S.collection.objects.link(pivot)
for o in shirt:
    o.parent = pivot
pivot.rotation_euler = (0, 0, ROT)
pivot.location = (random.uniform(-0.006, 0.006), 0.0, 0)

# ------------------------------------------------------------------ objeto de cena: caneca de café
if CEN in ("madeira", "concreto"):
    MX, MY = -0.205, 0.215
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.042, depth=0.095, end_fill_type="NOTHING", location=(MX, MY, 0.0475))
    mug = bpy.context.object
    sol = mug.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.0045
    bm = mug.modifiers.new("bev", "BEVEL")
    bm.width = 0.0015
    bm.segments = 3
    for p in mug.data.polygons:
        p.use_smooth = True
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.042, depth=0.006, location=(MX, MY, 0.003))
    fundo = bpy.context.object
    bpy.ops.mesh.primitive_torus_add(major_radius=0.025, minor_radius=0.0058, location=(MX + 0.062, MY, 0.05),
                                     rotation=(math.radians(90), 0, 0))
    handle = bpy.context.object
    handle.scale = (0.8, 1.15, 1)
    for p in handle.data.polygons:
        p.use_smooth = True
    m, nt, out = node_mat("ceramica")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (0.82, 0.80, 0.76, 1) if CEN == "concreto" else (0.80, 0.42, 0.16, 1)
    b.inputs["Roughness"].default_value = 0.22
    b.inputs["Coat Weight"].default_value = 0.5
    link(nt, b.outputs["BSDF"], out.inputs["Surface"])
    for o in (mug, fundo, handle):
        o.data.materials.append(m)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.0378, depth=0.06, location=(MX, MY, 0.055))
    cafe = bpy.context.object
    m, nt, out = node_mat("cafe")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (0.035, 0.014, 0.006, 1)
    b.inputs["Roughness"].default_value = 0.04
    link(nt, b.outputs["BSDF"], out.inputs["Surface"])
    cafe.data.materials.append(m)
if CEN == "linho":
    # óculos de sol esquecidos? Não: um raminho de eucalipto seria falso. Só a dobra do lençol.
    pass
S.view_settings.exposure = float(__import__("os").environ.get("EXPO", "-0.15" if COR == "preta" else "-0.55"))
if __import__("os").environ.get("VT"): S.view_settings.view_transform = __import__("os").environ["VT"]
if __import__("os").environ.get("LOOK"): S.view_settings.look = __import__("os").environ["LOOK"]

# ------------------------------------------------------------------ luz de janela + sombra de folhas
world = bpy.data.worlds.new("w")
S.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.75, 0.80, 0.88, 1)
bg.inputs["Strength"].default_value = 0.10

bpy.ops.object.light_add(type="AREA", location=(-1.1, 0.4, 1.0))
win = bpy.context.object
win.data.shape = "RECTANGLE"
win.data.size = 1.4
win.data.size_y = 0.9
win.data.energy = 90
win.data.color = (1.0, 0.97, 0.92)
win.rotation_euler = (0, math.radians(-50), math.radians(-15))
direction = Vector((0, 0, 0)) - win.location
win.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

bpy.ops.object.light_add(type="SUN", location=(0, 0, 2))
sun = bpy.context.object
sun.data.energy = 1.6
sun.data.angle = math.radians(1.2)
sun.data.color = (1.0, 0.93, 0.82)
sun.rotation_euler = (math.radians(32), math.radians(-24), math.radians(25))

# gobo: plano invisível com recortes de folhagem projetando sombra
bpy.ops.mesh.primitive_plane_add(size=3, location=(-0.55, 0.35, 0.95))
gobo = bpy.context.object
gobo.rotation_euler = sun.rotation_euler
gobo.visible_camera = False
gobo.visible_glossy = False
m, nt, out = node_mat("gobo")
tc = nt.nodes.new("ShaderNodeTexCoord")
vor = nt.nodes.new("ShaderNodeTexVoronoi")
vor.inputs["Scale"].default_value = 3.2
vor.inputs["Randomness"].default_value = 1.0
nz = nt.nodes.new("ShaderNodeTexNoise")
nz.inputs["Scale"].default_value = 1.4
nz.inputs["Detail"].default_value = 4
mixv = nt.nodes.new("ShaderNodeMix")
mixv.data_type = "FLOAT"
mixv.inputs["Factor"].default_value = 0.55
link(nt, tc.outputs["Object"], vor.inputs["Vector"])
link(nt, tc.outputs["Object"], nz.inputs["Vector"])
link(nt, vor.outputs["Distance"], mixv.inputs[2])
link(nt, nz.outputs["Fac"], mixv.inputs[3])
cr = nt.nodes.new("ShaderNodeValToRGB")
cr.color_ramp.elements[0].position = 0.40
cr.color_ramp.elements[1].position = 0.46
link(nt, mixv.outputs[0], cr.inputs["Fac"])
tr = nt.nodes.new("ShaderNodeBsdfTransparent")
hold = nt.nodes.new("ShaderNodeHoldout")
ms = nt.nodes.new("ShaderNodeMixShader")
link(nt, cr.outputs["Color"], ms.inputs[0])
link(nt, hold.outputs[0], ms.inputs[1])
link(nt, tr.outputs[0], ms.inputs[2])
link(nt, ms.outputs[0], out.inputs["Surface"])
gobo.data.materials.append(m)
# a sombra só cobre um canto (folhagem fora do quadro)
gobo.scale = (0.45, 0.45, 1)

# ------------------------------------------------------------------ câmera (de cima, levemente inclinada)
bpy.ops.object.camera_add(location=(0.02, -0.33, 0.78))
cam = bpy.context.object
S.camera = cam
cam.data.lens = 50
cam.data.sensor_width = 36
target = Vector((0.0, -0.005, 0.0))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.dof.use_dof = True
cam.data.dof.focus_distance = (target - cam.location).length - 0.01
cam.data.dof.aperture_fstop = 5.6

bpy.ops.render.render(write_still=True)
