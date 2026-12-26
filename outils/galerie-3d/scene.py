import bpy, math, random, sys, json, os, bmesh
from mathutils import Vector, Matrix, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
R = random.Random(7)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c) + (1,)
def mat(name, col, rough=.5, metal=0, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(col) if isinstance(col, str) else col
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
    return m
def nodes(m): return m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
HAZE = dict(d0=60, d1=2600, col=(0.55, .62, .72, 1), k=.9)
def add_haze(m):
    """perspective aérienne : mélange vers la couleur du ciel avec la distance (rayons caméra)"""
    n, l = m.node_tree.nodes, m.node_tree.links
    out = [x for x in n if x.type == 'OUTPUT_MATERIAL'][0]; src = out.inputs['Surface'].links[0].from_socket
    cd = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMath'); mr.operation = 'DIVIDE'; mr.inputs[1].default_value = -HAZE['d1'] / 2.2
    l.new(cd.outputs['View Distance'], mr.inputs[0]); ex = n.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; l.new(mr.outputs[0], ex.inputs[0])
    om = n.new('ShaderNodeMath'); om.operation = 'SUBTRACT'; om.inputs[0].default_value = 1; l.new(ex.outputs[0], om.inputs[1])
    ml = n.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = HAZE['k']; l.new(om.outputs[0], ml.inputs[0])
    lp = n.new('ShaderNodeLightPath'); m2 = n.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; l.new(ml.outputs[0], m2.inputs[0]); l.new(lp.outputs['Is Camera Ray'], m2.inputs[1])
    em = n.new('ShaderNodeEmission'); em.inputs['Color'].default_value = HAZE['col']; em.inputs['Strength'].default_value = HAZE.get('s', 1)
    mx = n.new('ShaderNodeMixShader'); l.new(m2.outputs[0], mx.inputs[0]); l.new(src, mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs['Surface'])
def obj(name, verts, faces, m=None, smooth=False, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new(name, me); (col or bpy.context.scene.collection).objects.link(o)
    if m: me.materials.append(m)
    return o
def tube(name, a, b, r, m, seg=20, cap=True, r2=None):
    a, b = Vector(a), Vector(b); d = b - a; q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); r2 = r if r2 is None else r2
    vs = [(math.cos(2*math.pi*i/seg)*rr, math.sin(2*math.pi*i/seg)*rr, z) for z, rr in ((0, r), (d.length, r2)) for i in range(seg)]
    fs = [(i, (i+1) % seg, seg+(i+1) % seg, seg+i) for i in range(seg)] + [tuple(range(seg-1, -1, -1)), tuple(range(seg, 2*seg))]
    o = obj(name, vs, fs, m); o.matrix_world = Matrix.Translation(a) @ q
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o
def box(name, lo, hi, m, bevel=0):
    x0, y0, z0 = lo; x1, y1, z1 = hi
    vs = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    o = obj(name, vs, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], m)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2
    return o
def ball(name, c, r, m, seg=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.shade_smooth()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = c; me.materials.append(m); return o

# ---------------------------------------------------------------- matières
def make_mats():
    M = {}
    o = mat('orange', '#D9430F', .34, 0, Coat_Weight=.35, Coat_Roughness=.12); n, l, b = nodes(o)
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 40; bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .025; l.new(nz.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    M['orange'] = o
    st = mat('satin', (.62, .63, .635, 1), .33, 1); n, l, b = nodes(st)          # bardage inox satiné, joints de panneaux
    tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0])
    vary = n.new('ShaderNodeTexNoise'); vary.inputs['Scale'].default_value = .35; rr = n.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = .24; rr.inputs['To Max'].default_value = .42; l.new(tc.outputs['Object'], vary.inputs[0]); l.new(vary.outputs[0], rr.inputs[0]); l.new(rr.outputs[0], b.inputs['Roughness'])
    wv = n.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value = .8; bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .05; bp.inputs['Distance'].default_value = .2; l.new(tc.outputs['Object'], wv.inputs[0]); l.new(wv.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    M['satin'] = st
    M['joint'] = mat('joint', '#2a2d30', .6)
    M['dark'] = mat('dark', '#1b1d20', .55, .2)
    M['white'] = mat('white', '#f3f1ec', .5)
    M['resin'] = mat('resin', '#dcdad4', .08)
    gl = mat('glass', (1, 1, 1, 1), .0, 0, Transmission_Weight=1, IOR=1.12); M['glass'] = gl
    M['rod'] = mat('rod', (.75, .76, .78, 1), .22, 1)
    c = mat('concrete', '#a9a59b', .85); n, l, b = nodes(c); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 8
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb('#8d897f'); cr.color_ramp.elements[1].color = srgb('#bdb9ae'); l.new(nz.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs['Base Color']); M['concrete'] = c
    lt = bpy.data.materials.new('light'); lt.use_nodes = True; nn = lt.node_tree.nodes; nn.clear(); e = nn.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .86, .68, 1); e.inputs[1].default_value = 9; oo = nn.new('ShaderNodeOutputMaterial'); lt.node_tree.links.new(e.outputs[0], oo.inputs[0]); M['light'] = lt
    # sol : terre sèche, aiguilles de pin, herbe rase
    g = mat('ground', '#7a6348', .95); n, l, b = nodes(g); tc = n.new('ShaderNodeTexCoord')
    def noise(sc, det=6, rough=.6):
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = rough; l.new(tc.outputs['Object'], t.inputs[0]); return t
    a = noise(.16); r1 = n.new('ShaderNodeValToRGB'); e = r1.color_ramp.elements; e[0].position = .36; e[0].color = srgb('#8a6d4c'); e[1].position = .66; e[1].color = srgb('#6d6a3a'); l.new(a.outputs[0], r1.inputs[0])
    f = noise(7, 10, .7); r2 = n.new('ShaderNodeValToRGB'); e = r2.color_ramp.elements; e[0].position = .3; e[0].color = srgb('#4a3522'); e[1].position = .72; e[1].color = srgb('#c0a27a'); l.new(f.outputs[0], r2.inputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = .55; l.new(r1.outputs[0], mx.inputs[6]); l.new(r2.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .7; bp.inputs['Distance'].default_value = .12; f2 = noise(14, 12, .75); l.new(f2.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal']); M['ground'] = g
    # végétal
    def leaf(name, c1, c2, tr=.35, rough=.55):
        m = mat(name, c1, rough); n, l, b = nodes(m); oi = n.new('ShaderNodeObjectInfo'); geo = n.new('ShaderNodeNewGeometry'); ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = .55
        l.new(geo.outputs['Random Per Island'], mu.inputs[0]); m3 = n.new('ShaderNodeMath'); m3.operation = 'MULTIPLY'; m3.inputs[1].default_value = .45; l.new(oi.outputs['Random'], m3.inputs[0]); l.new(mu.outputs[0], ad.inputs[0]); l.new(m3.outputs[0], ad.inputs[1])
        cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb(c1); cr.color_ramp.elements[1].color = srgb(c2); l.new(ad.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs['Base Color'])
        ts = n.new('ShaderNodeBsdfTranslucent'); l.new(cr.outputs[0], ts.inputs[0]); ms = n.new('ShaderNodeMixShader'); ms.inputs[0].default_value = tr; out = [x for x in n if x.type == 'OUTPUT_MATERIAL'][0]
        l.new(b.outputs[0], ms.inputs[1]); l.new(ts.outputs[0], ms.inputs[2]); l.new(ms.outputs[0], out.inputs[0]); return m
    M['pine'] = leaf('pine', '#33431c', '#6f7f35'); M['oak'] = leaf('oak', '#5b6a22', '#b08a2c', .45); M['grass'] = leaf('grass', '#7d7a3a', '#b9a366', .4); M['bush'] = leaf('bush', '#3f4d25', '#7f8550')
    bk = mat('bark', '#5a4334', .95); n, l, b = nodes(bk); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (6, 6, 1.6); l.new(tc.outputs['Object'], mp.inputs[0]); v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1.6; l.new(mp.outputs[0], v.inputs[0])
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb('#8a6a53'); cr.color_ramp.elements[1].color = srgb('#33251c'); l.new(v.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs['Base Color']); bp = n.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .05; l.new(v.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal']); M['bark'] = bk
    M['stone'] = mat('stone', '#b7ab94', .9)
    # vallée : parcelles de vigne, champs, bois
    v = mat('valley', '#6b7040', .95); n, l, b = nodes(v); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.007, .011, .0); mp.inputs['Rotation'].default_value = (0, 0, .5); l.new(tc.outputs['Object'], mp.inputs[0])
    vo = n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 1; vo.inputs['Randomness'].default_value = .75; l.new(mp.outputs[0], vo.inputs[0]); cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; el = cr.color_ramp.elements
    sepc = n.new('ShaderNodeSeparateColor'); l.new(vo.outputs['Color'], sepc.inputs[0]); l.new(sepc.outputs[0], cr.inputs[0])
    for i, (p, c) in enumerate([(0, '#5d6b34'), (.2, '#8d8147'), (.36, '#3e4c25'), (.55, '#a58d58'), (.68, '#6f7a3c'), (.84, '#4a5a2c')]):
        if i < 2: el[i].position = p; el[i].color = srgb(c)
        else: x = el.new(p); x.color = srgb(c)
    wv = n.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = .12; wv.inputs['Distortion'].default_value = 1.2; l.new(tc.outputs['Object'], wv.inputs[0]); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .012; nz.inputs['Detail'].default_value = 9; l.new(tc.outputs['Object'], nz.inputs[0])
    wood = n.new('ShaderNodeValToRGB'); wood.color_ramp.elements[0].position = .5; wood.color_ramp.elements[1].position = .56; l.new(nz.outputs[0], wood.inputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(wood.outputs[0], mx.inputs[0]); l.new(cr.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = srgb('#2f3d1f'); mu = n.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = .35; l.new(mx.outputs[2], mu.inputs[6]); l.new(wv.outputs[0], mu.inputs[7]); l.new(mu.outputs[2], b.inputs['Base Color']); M['valley'] = v
    h = mat('hills', '#56663a', .95); n, l, b = nodes(h); tc = n.new('ShaderNodeTexCoord'); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .02; nz.inputs['Detail'].default_value = 10; l.new(tc.outputs['Object'], nz.inputs[0]); cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .42; cr.color_ramp.elements[0].color = srgb('#33421f'); cr.color_ramp.elements[1].position = .66; cr.color_ramp.elements[1].color = srgb('#9a9070'); l.new(nz.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs['Base Color']); M['hills'] = h
    return M

# ---------------------------------------------------------------- galerie
def build_gallery(M, lights=True, only=None):
    C = []
    ms = G.members()
    for m in ms:
        if only and m['g'] not in only: continue
        if m['g'] == 'brace': C.append(tube(m['id'], m['a'], m['b'], m['r'], M['rod'], 10)); continue
        C.append(tube(m['id'], m['a'], m['b'], m['r'], M['orange'], 28))
    # nœuds, brides d'assemblage boulonnées, goussets
    for s in (-1, 1):
        y = s * G.W
        for k, x in enumerate(G.AX):
            r = G.taper(x, .25, .165)
            C.append(ball(f'nh{k}{s}', (x, y, G.ZT), r, M['orange']))
            if k: C.append(ball(f'nb{k}{s}', (x, y, G.ZB), r, M['orange']))
            for z in (G.ZT, G.ZB):
                for xj in ([x + 1.1] if k < 5 else []):
                    if z == G.ZB and k == 0: continue
                    rr = G.taper(x, .25, .165) + .035
                    for dx in (-.03, .03): C.append(tube('bride', (xj + dx - .02, y, z), (xj + dx + .02, y, z), rr, M['orange'], 28))
                    for i in range(10):
                        a = 2 * math.pi * i / 10; yy, zz = y + math.cos(a) * (rr - .02), z + math.sin(a) * (rr - .02)
                        C.append(tube('boulon', (xj - .075, yy, zz), (xj + .075, yy, zz), .014, M['rod'], 6))
        # goussets d'appui (pivot) et tête de tirants
        C.append(box('gousset', (-.28, y - .06, G.ZB - .62), (.28, y + .06, G.ZB + .1), M['orange'], .02))
        for dy in (-.17, .17): C.append(box('chape', (-.3, y + dy - .045, G.ZB - 1.02), (.3, y + dy + .045, G.ZB - .28), M['orange'], .02))
        C.append(tube('axe', (0, y - .32, G.ZB - .48), (0, y + .32, G.ZB - .48), .11, M['rod'], 24))
        C.append(box('platine', (-.6, y - .5, G.ZB - 1.1), (.6, y + .5, G.ZB - 1.0), M['orange'], .02))
        C.append(box('tete', (-6.42, y - .42, G.ZT - .36), (-5.58, y + .42, G.ZT - .3), M['orange'], .02))
        for sx in (-.2, .2): C.append(box('raid', (-6 + sx - .02, y - .4, G.ZT - .32), (-6 + sx + .02, y + .4, G.ZT + .02), M['orange'], .01))
    for x, y in G.TIES:
        z = 1.72
        C.append(tube('tirant', (x, y, z), (x, y, G.ZT - .33), .032, M['rod'], 14))
        C.append(tube('ridoir', (x, y, z + .45), (x, y, z + .95), .055, M['rod'], 14)); C.append(tube('ecrou', (x, y, G.ZT - .3), (x, y, G.ZT - .2), .07, M['rod'], 6)); C.append(tube('chapeb', (x, y, z - .05), (x, y, z + .12), .07, M['orange'], 12))
    if not only: C += build_box(M, lights)
    return C
def build_box(M, lights=True):
    C = []; B = G.BOX; x0, x1, y, z0, z1, fl = B['x0'], B['x1'], B['y'], B['z0'], B['z1'], B['floor']; t = .22
    C.append(box('flancG', (x0, -y, z0), (x1, -y + t, z1), M['satin'], .012)); C.append(box('flancD', (x0, y - t, z0), (x1, y, z1), M['satin'], .012))
    C.append(box('toit', (x0, -y + t, z1 - .3), (x1, y - t, z1), M['satin'], .012)); C.append(box('sous', (x0, -y + t, z0), (x1, y - t, z0 + .2), M['dark']))
    C.append(box('blancG', (0, -y + t, fl), (24, -y + t + .02, z1 - .3), M['white'])); C.append(box('blancD', (0, y - t - .02, fl), (24, y - t, z1 - .3), M['white'])); C.append(box('plaf', (0, -y + t, z1 - .34), (24, y - t, z1 - .3), M['white']))
    C.append(box('sol', (0, -y + t, fl - .1), (24, y - t, fl), M['resin'])); C.append(box('solext', (x0, -y + t, fl - .1), (0, y - t, fl), M['dark'])); C.append(box('solterr', (24, -y + t, fl - .1), (x1, y - t, fl), M['dark'])); C.append(box('nezdalle', (x1 - .06, -y + t, z0), (x1, y - t, fl), M['dark']))
    n = 23                                                      # joints creux des panneaux
    for i in range(1, n):
        x = x0 + (x1 - x0) * i / n
        for s in (-1, 1): C.append(box('jv', (x - .012, s * y - .004, z0 + .02), (x + .012, s * y + .004, z1 - .02), M['joint']))
        C.append(box('jt', (x - .012, -y, z1 - .003), (x + .012, y, z1 + .003), M['joint']))
    for z in (z0 + 1.75, z0 + 3.5):
        for s in (-1, 1): C.append(box('jh', (x0 + .02, s * y - .004, z - .01), (x1 - .02, s * y + .004, z + .01), M['joint']))
    for xg in (0.02, 23.98):                                    # façades vitrées
        C.append(box('vitre', (xg - .012, -y + t, fl), (xg + .012, y - t, z1 - .34), M['glass']))
        for yy in (-y + t, -.95, .95, y - t): C.append(box('mont', (xg - .05, yy - .035, fl), (xg + .05, yy + .035, z1 - .3), M['dark']))
        for zz in (fl + .02, z1 - .36): C.append(box('trav', (xg - .05, -y + t, zz - .03), (xg + .05, y - t, zz + .03), M['dark']))
    C.append(box('gc', (x1 - .1, -y + t, fl), (x1 - .08, y - t, fl + 1.1), M['glass'])); C.append(tube('mc', (x1 - .09, -y + t, fl + 1.1), (x1 - .09, y - t, fl + 1.1), .025, M['rod']))
    if lights:
        for i in range(8):
            x = 1.5 + 3 * i; C.append(box('lum', (x - .6, -.05, z1 - .37), (x + .6, .05, z1 - .345), M['light'])); C.append(box('lum', (x - .6, 1.4, z1 - .37), (x + .6, 1.46, z1 - .345), M['light'])); C.append(box('lum', (x - .6, -1.46, z1 - .37), (x + .6, -1.4, z1 - .345), M['light']))
    # passerelle
    for s in (-1, 1):
        C.append(box('lisse', (-11.2, s * 1.05 - .06, fl - .28), (x0 + .02, s * 1.05 + .06, fl - .05), M['dark'])); C.append(tube('mcp', (-11.2, s * 1.05, fl + 1.05), (x0 + .02, s * 1.05, fl + 1.05), .03, M['rod']))
        for i in range(9): C.append(tube('pot', (-11.1 + i * 1.18, s * 1.05, fl - .05), (-11.1 + i * 1.18, s * 1.05, fl + 1.05), .02, M['dark'], 8))
        for j in range(4): C.append(tube('cab', (-11.2, s * 1.05, fl + .2 + j * .21), (x0, s * 1.05, fl + .2 + j * .21), .006, M['rod'], 6))
    C.append(box('tablier', (-11.2, -1.05, fl - .06), (x0 + .02, 1.05, fl - .02), M['dark']))
    return C
def build_foundations(M, deep=False):
    C = []
    for s in (-1, 1):
        C.append(box('massifP', (-1.1, s * G.W - 1.0, -1.6), (1.1, s * G.W + 1.0, G.ZB - 1.08), M['concrete'], .03)); C.append(box('massifT', (-7.0, s * G.W - 1.0, -.6), (-5.0, s * G.W + 1.0, 1.7), M['concrete'], .03))
        if deep:
            for cx, zt in ((0, -1.4), (-6, -.4)):
                for dx in (-.65, 0, .65):
                    for dy in (-.6, .6):
                        x, yy = cx + dx, s * G.W + dy; L = 20; tx, ty = dx * 3.2 / .65 * .9, dy * 1.2
                        C.append(tube('mp', (x, yy, zt), (x + tx, yy + ty, zt - L), .11, M['concrete'], 14)); C.append(tube('mpa', (x, yy, zt + .3), (x + tx, yy + ty, zt - L + .3), .045, M['rod'], 10))
    return C

# ---------------------------------------------------------------- terrain et végétation
def build_terrain(M, half=95, n=300):
    vs, fs = [], []
    # maille plus fine au centre
    def u(i): t = 2 * i / n - 1; return math.copysign(abs(t) ** 1.55, t) * half
    for i in range(n + 1):
        for j in range(n + 1): x, y = u(i) + 8, u(j); vs.append((x, y, G.ground(x, y)))
    for i in range(n):
        for j in range(n): a = i * (n + 1) + j; fs.append((a, a + n + 1, a + n + 2, a + 1))
    return obj('terrain', vs, fs, M['ground'], True)
def build_far(M):
    vs, fs = [], []; n = 160                       # plaine jusqu'à 9 km, raccordée au bord du terrain
    def z(x, y):
        d = math.hypot(x - 8, y); base = G.ground(max(-87, min(103, x)), max(-95, min(95, y)))
        t = G.smooth(85, 420, d); far = -46 + 9 * math.sin(x * .0021 + 1) * math.cos(y * .0017) + 5 * math.sin(x * .006 + y * .004)
        if x < -40: far += 40 * G.smooth(40, 500, -x)
        return G.lerp(base - .6, far, t)
    rs = [70 * (9000 / 70) ** (i / 70) for i in range(71)]
    for r in rs:
        for k in range(n): a = 2 * math.pi * k / n; x, y = 8 + r * math.cos(a) * 1.25, r * math.sin(a) * 1.25; vs.append((x, y, z(x, y) - (1.5 if r < 75 else 0)))
    for i in range(70):
        for k in range(n): a, b = i * n + k, i * n + (k + 1) % n; fs.append((a, a + n, b + n, b))
    C = [obj('plaine', vs, fs, M['valley'], True)]
    def ridge(dist, hmax, seed, a0, a1, w):
        vs, fs = [], []; N, K = 420, 14; rr = random.Random(seed); ph = [rr.uniform(0, 6.3) for _ in range(9)]
        for i in range(N + 1):
            a = a0 + (a1 - a0) * i / N; e = math.sin(math.pi * i / N) ** .5
            top = hmax * e * (.62 + .2 * math.sin(a * 5 + ph[0]) + .1 * math.sin(a * 13 + ph[1]) + .05 * math.sin(a * 31 + ph[2]) + .028 * math.sin(a * 71 + ph[3]) + .014 * math.sin(a * 160 + ph[4]))
            for k in range(K + 1):
                t = k / K; d = dist + w * t; rug = 1 + .1 * math.sin(a * 60 + t * 9 + ph[5]) * math.sin(math.pi * t) + .06 * math.sin(a * 140 - t * 14 + ph[6]) * math.sin(math.pi * t)
                vs.append((math.cos(a) * d, math.sin(a) * d, -50 + top * (G.smooth(0, 1, t) ** .85) * rug))
        for i in range(N):
            for k in range(K): p = i * (K + 1) + k; fs.append((p, p + K + 1, p + K + 2, p + 1))
        return obj('crete', vs, fs, M['hills'], True)
    C += [ridge(3300, 230, 3, -1.9, 1.7, 1400), ridge(6200, 640, 5, -1.5, 2.1, 2600), ridge(2300, 120, 9, 1.0, 3.6, 900), ridge(2600, 150, 12, -3.4, -1.0, 900)]
    return C
def needle_tuft(rr, n=46, L=.2):
    vs, fs = [], []
    for _ in range(n):
        th, ph = rr.uniform(0, 6.283), rr.uniform(-.25, 1.45); d = Vector((math.cos(th) * math.cos(ph), math.sin(th) * math.cos(ph), math.sin(ph))); l = L * rr.uniform(.65, 1.15); s = d.cross(Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-1, 1)))).normalized() * .0052
        o = d * .02; e = d * l + Vector((0, 0, -.1 * l)); i = len(vs); vs += [o - s, o + s, e + s * .4, e - s * .4]; fs.append((i, i + 1, i + 2, i + 3))
    return vs, fs
def make_pine(M, seed, h=11):
    """pin d'Alep : tronc sinueux, houppier haut et irrégulier"""
    rr = random.Random(seed); vs, fs, lv, lf = [], [], [], []
    tufts = [needle_tuft(rr) for _ in range(5)]
    def limb(pts, rs, seg=8):
        base = len(vs)
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); q = d.to_track_quat('Z', 'Y')
            for k in range(seg): a = 2 * math.pi * k / seg; vs.append(p + q @ Vector((math.cos(a) * rs[i], math.sin(a) * rs[i], 0)))
        for i in range(len(pts) - 1):
            for k in range(seg): a, b = base + i * seg + k, base + i * seg + (k + 1) % seg; fs.append((a, b, b + seg, a + seg))
    lean = Vector((rr.uniform(-.13, .13), rr.uniform(-.13, .13), 0)); ph = rr.uniform(0, 6)
    P = [Vector((lean.x * z * z / h * .9 + .16 * math.sin(z * .55 + ph), lean.y * z * z / h * .9 + .16 * math.cos(z * .5 + ph), z)) for z in [h * i / 12 for i in range(13)]]
    limb(P, [.19 * h / 11 * (1 - .8 * (i / 12) ** 1.1) * (1.35 if i == 0 else 1) for i in range(13)], 12)
    def tuft(p, sc):
        v, f = tufts[rr.randrange(5)]; b = len(lv); e = Euler((rr.uniform(-.5, .5), rr.uniform(-.5, .5), rr.uniform(0, 6.28))).to_matrix()
        lv.extend([p + e @ (x * sc) for x in v]); lf.extend([tuple(b + i for i in q) for q in f])
    nb = 30
    for b in range(nb):
        t = .42 + .58 * (b / nb) ** .85; z = h * t; i = min(11, int(t * 12)); o = P[i].lerp(P[i + 1], t * 12 - i); a = b * 2.4 + rr.uniform(-.5, .5)
        L = h * (.34 * math.sin(math.pi * min(1, (t - .30) / .74)) ** .7 + .05) * rr.uniform(.65, 1.2); up = rr.uniform(.05, .5) + .5 * (t - .4)
        pts = [o + Vector((math.cos(a) * L * s, math.sin(a) * L * s, L * (up * s - .18 * s * s) + .08 * math.sin(s * 7 + b))) for s in (0, .25, .5, .75, 1)]
        r0 = .06 * h / 11 * (1.25 - t * .6); limb(pts, [r0 * (1 - .75 * s) for s in (0, .25, .5, .75, 1)], 6)
        for c in range(9):
            s = .28 + .72 * c / 8; k = min(3, int(s * 4)); q = pts[k].lerp(pts[k + 1], s * 4 - k); a2 = a + rr.choice((-1, 1)) * rr.uniform(.4, 1.3); l2 = L * .3 * rr.uniform(.6, 1.2) * (1.15 - .5 * s)
            e2 = q + Vector((math.cos(a2) * l2, math.sin(a2) * l2, l2 * rr.uniform(.1, .6))); limb([q, q.lerp(e2, .5) + Vector((0, 0, .03)), e2], [r0 * .3, r0 * .2, r0 * .1], 4)
            for d in range(5): w = q.lerp(e2, .3 + .7 * d / 4); tuft(w + Vector((rr.uniform(-.14, .14), rr.uniform(-.14, .14), rr.uniform(-.02, .16))), rr.uniform(1.15, 1.9) * h / 11)
    return vs, fs, lv, lf
def make_oak(M, seed, h=5.5, leaves=5200):
    rr = random.Random(seed); vs, fs, lv, lf = [], [], [], []
    def limb(pts, rs, seg=6):
        base = len(vs)
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); q = d.to_track_quat('Z', 'Y')
            for k in range(seg): a = 2 * math.pi * k / seg; vs.append(p + q @ Vector((math.cos(a) * rs[i], math.sin(a) * rs[i], 0)))
        for i in range(len(pts) - 1):
            for k in range(seg): a, b = base + i * seg + k, base + i * seg + (k + 1) % seg; fs.append((a, b, b + seg, a + seg))
    tips = []
    def grow(p, d, L, r, lev):
        e = p + d * L; m = p.lerp(e, .5) + Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-.4, .6))) * L * .1; limb([p, m, e], [r, r * .8, r * .6], 7 if lev < 2 else 4)
        if lev >= 4: tips.append(e); tips.append(m); return
        for _ in range(rr.choice((2, 3, 3))):
            nd = (d + Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-.25, .7))) * .75).normalized(); grow(e, nd, L * rr.uniform(.62, .82), r * .58, lev + 1)
    grow(Vector((0, 0, -.1)), Vector((rr.uniform(-.1, .1), rr.uniform(-.1, .1), 1)).normalized(), h * .3, h * .017, 0)
    for _ in range(leaves):
        p = rr.choice(tips) + Vector((rr.gauss(0, .2), rr.gauss(0, .2), rr.gauss(0, .16))); q = Euler((rr.uniform(-1.1, 1.1), rr.uniform(-1.1, 1.1), rr.uniform(0, 6.28))).to_matrix(); s = rr.uniform(.04, .075); b = len(lv)
        lv.extend([p + q @ Vector(v) * s for v in ((-.45, 0, 0), (-.2, .5, .1), (.35, .45, .12), (.9, 0, 0), (.35, -.45, .12), (-.2, -.5, .1))]); lf.append((b, b + 1, b + 2, b + 3, b + 4, b + 5))
    return vs, fs, lv, lf
def tree_mesh(name, data, mb, ml):
    vs, fs, lv, lf = data; k = len(vs); me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs] + [tuple(v) for v in lv], [], list(fs) + [tuple(i + k for i in f) for f in lf]); me.materials.append(mb); me.materials.append(ml)
    mi = [0] * len(fs) + [1] * len(lf); me.polygons.foreach_set('material_index', mi); sm = [True] * len(fs) + [False] * len(lf); me.polygons.foreach_set('use_smooth', sm); me.update(); return me
def bush_mesh(name, M, seed, r=.55, n=900):
    rr = random.Random(seed); vs, fs = [], []
    for _ in range(n):
        d = Vector((rr.gauss(0, 1), rr.gauss(0, 1), abs(rr.gauss(0, 1)) * .8)).normalized() * r * rr.uniform(.55, 1.05); q = Euler((rr.uniform(0, 6), rr.uniform(0, 6), rr.uniform(0, 6))).to_matrix(); s = rr.uniform(.025, .05); b = len(vs)
        vs += [d + q @ Vector(v) * s for v in ((-1, 0, 0), (0, .4, 0), (1, 0, 0), (0, -.4, 0))]; fs.append((b, b + 1, b + 2, b + 3))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(M); return me
def grass_mesh(name, M, seed, n=60):
    rr = random.Random(seed); vs, fs = [], []
    for _ in range(n):
        a, r = rr.uniform(0, 6.28), rr.uniform(0, .16); o = Vector((math.cos(a) * r, math.sin(a) * r, -.03)); h = rr.uniform(.12, .34); t = Vector((math.cos(a), math.sin(a), 0)) * h * rr.uniform(.2, .6); s = Vector((-math.sin(a), math.cos(a), 0)) * .005; b = len(vs)
        vs += [o - s, o + s, o + t * .4 + Vector((0, 0, h * .65)) + s * .7, o + t * .4 + Vector((0, 0, h * .65)) - s * .7, o + t + Vector((0, 0, h))]; fs += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(M); return me
def clear_zone(x, y):
    """zone dégagée : la galerie, son approche, et une trouée devant"""
    if abs(y) < 7.5 and -14 < x < 33: return True
    return False
def tree_positions(keep=None, n=230, seed=11):
    rr = random.Random(seed); P = []
    tries = 0
    while len(P) < n and tries < 20000:
        tries += 1; x, y = rr.uniform(-60, 88), rr.uniform(-72, 72); d = math.hypot(x - 8, y)
        if clear_zone(x, y) or (abs(x + 13.5 + .05 * y) < 2.4): continue
        if keep and keep(x, y): continue
        if any((x - a) ** 2 + (y - b) ** 2 < (3.3 if d < 40 else 4.4) ** 2 for a, b, *_ in P): continue
        P.append((x, y, rr.random(), rr.uniform(0, 6.28), rr.uniform(.72, 1.18)))
    return P
def build_forest(M, keep=None, n=230, ground_cover=True):
    pines = [tree_mesh(f'pin{i}', make_pine(M, 20 + i, h), M['bark'], M['pine']) for i, h in enumerate((11.5, 10, 12.5, 9))]
    oaks = [tree_mesh(f'chene{i}', make_oak(M, 40 + i, h), M['bark'], M['oak']) for i, h in enumerate((5.5, 6.5, 4.6))]
    col = bpy.data.collections.new('foret'); bpy.context.scene.collection.children.link(col)
    for x, y, u, rot, sc in tree_positions(keep, n):
        me = pines[int(u * 97) % 4] if u < .62 else oaks[int(u * 97) % 3]; o = bpy.data.objects.new('arbre', me); col.objects.link(o); o.location = (x, y, G.ground(x, y) - .08); o.rotation_euler = (0, 0, rot); o.scale = (sc,) * 3
    if ground_cover:
        rr = random.Random(5); bs = [bush_mesh(f'b{i}', M['bush'], i) for i in range(3)]; gs = [grass_mesh(f'g{i}', M['grass'], i) for i in range(4)]
        for _ in range(420):
            x, y = rr.uniform(-40, 62), rr.uniform(-48, 48)
            if (abs(y) < 6 and -13 < x < 8) or abs(x + 13.5) < 2: continue
            o = bpy.data.objects.new('buisson', bs[rr.randrange(3)]); col.objects.link(o); o.location = (x, y, G.ground(x, y) - .05); s = rr.uniform(.5, 1.6); o.scale = (s, s, s * rr.uniform(.7, 1.1)); o.rotation_euler = (0, 0, rr.uniform(0, 6))
        for _ in range(9000):
            x, y = rr.gauss(12, 20), rr.gauss(0, 20)
            if abs(x + 13.5) < 1.6 or G.noise(x * 2.3, y * 2.1) < -.25: continue
            o = bpy.data.objects.new('herbe', gs[rr.randrange(4)]); col.objects.link(o); o.location = (x, y, G.ground(x, y)); s = rr.uniform(.6, 1.6); o.scale = (s,) * 3; o.rotation_euler = (0, 0, rr.uniform(0, 6))
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
        for v in bm.verts: v.co *= 1 + .22 * math.sin(v.co.x * 3 + 1) * math.cos(v.co.y * 4) + .1 * math.sin(v.co.z * 7)
        me = bpy.data.meshes.new('caillou'); bm.to_mesh(me); bm.free(); me.materials.append(M['stone'])
        for _ in range(900):
            x, y = rr.gauss(10, 18), rr.gauss(0, 17); s = rr.uniform(.03, .12) if rr.random() < .93 else rr.uniform(.18, .5); o = bpy.data.objects.new('caillou', me); col.objects.link(o); o.location = (x, y, G.ground(x, y)); o.scale = (s, s * rr.uniform(.6, 1.1), s * rr.uniform(.45, .8)); o.rotation_euler = (0, 0, rr.uniform(0, 6))
    return col
def person(M, x, y, z, rot=0, c='#2c3440', name='visiteur'):
    m = mat('hab', c, .8); sk = mat('peau', '#6a4632', .6); o = []
    o.append(tube(name, (x - .07, y, z), (x - .06, y, z + .85), .075, m, 10, r2=.095)); o.append(tube(name, (x + .1, y + .04, z), (x + .06, y, z + .85), .075, m, 10, r2=.095)); o.append(tube(name, (x, y, z + .82), (x, y, z + 1.42), .15, m, 14, r2=.19)); o.append(ball(name, (x, y, z + 1.42), .17, m, 14)); o.append(ball(name, (x, y, z + 1.66), .115, sk, 16))
    for s in (-1, 1): o.append(tube(name, (x, y + s * .19, z + 1.42), (x + .05, y + s * .25, z + .85), .045, m, 8))
    return o

# ---------------------------------------------------------------- lumière, caméra, rendu
def world(elev=16, azim=-60, strength=.12, turb=None):
    """azim : direction du soleil dans le plan (degrés, 0 = +x)"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']; s = n.new('ShaderNodeTexSky'); s.sky_type = 'MULTIPLE_SCATTERING'
    s.sun_elevation = math.radians(elev); s.sun_rotation = math.radians(90 - azim); s.sun_disc = False; s.altitude = 250
    for a, v in (('aerosol_density', 1.4), ('air_density', 1.0), ('ozone_density', 1.6)):
        if hasattr(s, a): setattr(s, a, v)
    # voile nuageux léger
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 4.5); l.new(tc.outputs['Generated'], mp.inputs[0]); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.9; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .58; nz.inputs['Distortion'].default_value = .5; l.new(mp.outputs[0], nz.inputs[0])
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .5; cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].position = .78; cr.color_ramp.elements[1].color = (.55, .55, .55, 1); l.new(nz.outputs[0], cr.inputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(cr.outputs[0], mx.inputs[0]); l.new(s.outputs[0], mx.inputs[6]); w['mix'] = 1; mx.inputs[7].default_value = (7.5, 6.6, 5.9, 1); l.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = strength
    sun = bpy.data.lights.new('soleil', 'SUN'); sun.energy = 4.2; sun.angle = math.radians(.9); sun.color = (1, .80, .60) if elev < 25 else (1, .93, .85); o = bpy.data.objects.new('soleil', sun); bpy.context.scene.collection.objects.link(o)
    d = Vector((math.cos(math.radians(azim)) * math.cos(math.radians(elev)), math.sin(math.radians(azim)) * math.cos(math.radians(elev)), math.sin(math.radians(elev)))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return o
def camera(loc, look, lens=35, dof=None, fstop=4, ortho=None, shift=(0, 0)):
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens; c.clip_end = 20000; c.shift_x, c.shift_y = shift
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    if dof: c.dof.use_dof = True; c.dof.focus_distance = dof; c.dof.aperture_fstop = fstop
    bpy.context.scene.camera = o; return o
def render(path, w, h, spp=96, exposure=0, look='AgX - Medium High Contrast', transparent=False, q=93):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 7; s.cycles.transparent_max_bounces = 8; s.cycles.transmission_bounces = 6; s.cycles.diffuse_bounces = 3; s.cycles.glossy_bounces = 4; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.sample_clamp_indirect = 6
    s.render.resolution_x, s.render.resolution_y = w, h; s.render.film_transparent = transparent; s.view_settings.view_transform = 'AgX'; s.view_settings.look = look; s.view_settings.exposure = exposure; s.render.use_persistent_data = False; s.render.threads_mode = 'AUTO'
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'; s.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)
