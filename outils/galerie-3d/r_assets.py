"""Textures de la 3D temps réel, tirées de la même scène : panorama, sol vu de dessus (ombres des arbres), arbres détourés."""
import sys, time; from scene import *
SUN = (30, -72); H = 72
what = sys.argv[1]; t = time.time(); reset(); M = make_mats()
if what == 'pano':
    for x in ('ground', 'valley', 'hills'): add_haze(M[x])
    build_far(M); build_terrain(M, 95, 120); world(*SUN)
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o); o.location = (10, 0, 6); o.rotation_euler = (math.radians(90), 0, math.radians(-90)); c.type = 'PANO'; c.clip_end = 20000
    try: c.panorama_type = 'EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type = 'EQUIRECTANGULAR'
    bpy.context.scene.camera = o; render('out/pano.png', 3072, 1536, 48)
elif what == 'sol':
    build_terrain(M, 95, 300); col = build_forest(M, None, 230)
    for o in col.objects:
        if o.name.startswith('arbre'): o.visible_camera = False
    world(*SUN); camera((8, 0, 200), (8, 0.0001, 0), ortho=2 * H); bpy.context.scene.camera.rotation_euler = (0, 0, 0); render('out/sol.png', 1536, 1536, 14)
elif what == 'arbres':
    world(*SUN); 
    data = [(tree_mesh(f'p{i}', make_pine(M, 20 + i, h), M['bark'], M['pine']), 0) for i, h in enumerate((11.5, 10, 12.5, 9))] + [(tree_mesh(f'c{i}', make_oak(M, 40 + i, h), M['bark'], M['oak']), 1) for i, h in enumerate((5.5, 6.5, 4.6))] + [(bush_mesh('b', M['bush'], 1), 2)]
    S = [14, 14, 14, 14, 8, 8, 8, 2]
    camera((30, -40, 4), (0, 0, 0)); cam = bpy.context.scene.camera
    for i, (me, k) in enumerate(data):
        o = bpy.data.objects.new('a', me); bpy.context.scene.collection.objects.link(o); s = S[i]; cam.data.type = 'ORTHO'; cam.data.ortho_scale = s
        d = Vector((.45, -.88, .12)).normalized(); cam.location = Vector((0, 0, s / 2 - .02 * s)) + d * 60; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); render(f'out/arbre{i}.png', 512, 512, 40, transparent=True); bpy.data.objects.remove(o)
print(what, round(time.time() - t), 's')
