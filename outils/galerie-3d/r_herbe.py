from scene import *
reset(); M = make_mats(); world(30, -72)
for i in range(1):
    o = bpy.data.objects.new('a', grass_mesh('g', M['grass'], 2, 130)); bpy.context.scene.collection.objects.link(o)
    camera((0, 0, 0), (1, 0, 0), ortho=.72); c = bpy.context.scene.camera; d = Vector((.45, -.88, .12)).normalized(); c.location = Vector((0, 0, .33)) + d * 20; c.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); render('out/herbe.png', 256, 256, 32, transparent=True)
