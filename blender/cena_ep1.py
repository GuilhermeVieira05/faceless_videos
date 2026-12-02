# Cena 2.5D parametrizada. blender --background --python blender/cena_ep1.py -- <fundo> <elenco.png> <saida.mp4> <segundos> <estilo 0-3> [still]
import bpy, math, sys, random, os
CAST = float(os.environ.get('CAST','3.6'))
a = sys.argv[sys.argv.index('--')+1:]
BG, CH, OUT, SECS, STYLE = a[0], a[1], a[2], float(a[3]), int(a[4]); still = 'still' in a
FPS = 24; N = int(SECS*FPS)
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.eevee.taa_render_samples = 16
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, N
sc.view_settings.view_transform = 'Standard'
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.02,0.02,0.03,1)

def img_plane(name, path, loc, w, h, emit=1.0, alpha=True):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=(math.pi/2,0,0)); o = bpy.context.object; o.name = name; o.scale = (w, h, 1)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(path); tex.interpolation = 'Smart'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = emit
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(tex.outputs['Color'], em.inputs['Color'])
    if alpha:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(tex.outputs['Alpha'], mix.inputs['Fac']); nt.links.new(tr.outputs['BSDF'], mix.inputs[1]); nt.links.new(em.outputs['Emission'], mix.inputs[2]); nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
        m.surface_render_method = 'BLENDED' if hasattr(m, 'surface_render_method') else None
    else:
        nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    o.data.materials.append(m); return o

# fundo bem ao longe, personagem no meio, brilho/partículas na frente
bg = img_plane('fundo', BG, (0, 7, 0.7), 8.6, 15.3, alpha=False)
ch = img_plane('elenco', CH, (0, 0, -0.4 - (4.2-CAST)*0.9), CAST, CAST)
# sombra de contato (elipse suave no chão sob os pés)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.05, 0.02, -2.5)); sh = bpy.context.object; sh.name = 'sombra'; sh.scale = (2.0, 0.9, 1)
m = bpy.data.materials.new('sombra'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-0.5,-0.5,0); 
ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (0,0,0,1); ramp.color_ramp.elements[1].position = 0.5; ramp.color_ramp.elements[1].color = (1,1,1,1)
inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
mulf = nt.nodes.new('ShaderNodeMath'); mulf.operation = 'MULTIPLY'; mulf.inputs[1].default_value = 0.55
bl = nt.nodes.new('ShaderNodeBsdfDiffuse'); bl.inputs['Color'].default_value = (0,0,0,1)
tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader'); out = nt.nodes.new('ShaderNodeOutputMaterial')
nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector']); nt.links.new(gr.outputs['Fac'], ramp.inputs['Fac'])
nt.links.new(ramp.outputs['Color'], inv.inputs[1]); nt.links.new(inv.outputs['Value'], mulf.inputs[0]); nt.links.new(mulf.outputs['Value'], mix.inputs['Fac'])
nt.links.new(tr.outputs['BSDF'], mix.inputs[1]); nt.links.new(bl.outputs['BSDF'], mix.inputs[2]); nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
sh.data.materials.append(m)
# partículas de luz flutuando (poeira dourada) em profundidades variadas
gold = bpy.data.materials.new('brilho'); gold.use_nodes = True; n = gold.node_tree; n.nodes.clear()
e = n.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (1,0.85,0.5,1); e.inputs['Strength'].default_value = 3
o_ = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs['Emission'], o_.inputs['Surface'])
for i in range(40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.006,0.016), location=(random.uniform(-2.5,2.5), random.uniform(-5,3), random.uniform(-2.5,3)), segments=12, ring_count=8)
    p = bpy.context.object; p.data.materials.append(gold)
    p.keyframe_insert('location', frame=1); p.location.z += random.uniform(0.6,1.4); p.location.x += random.uniform(-0.4,0.4); p.keyframe_insert('location', frame=N)
# balanço leve da personagem
ch.keyframe_insert('rotation_euler', frame=1); ch.keyframe_insert('location', frame=1)
ch.rotation_euler.y = math.radians(2.2); ch.location.z += 0.05; ch.keyframe_insert('rotation_euler', frame=N//2); ch.keyframe_insert('location', frame=N//2)
ch.rotation_euler.y = 0; ch.location.z -= 0.05; ch.keyframe_insert('rotation_euler', frame=N); ch.keyframe_insert('location', frame=N)
# câmera: aproxima e desliza de lado (paralaxe real entre camadas)
P=[((-0.35,-11,0.2),(0.35,-9.0,0.1)),((0.35,-11,0.2),(-0.35,-9.0,0.1)),((-0.2,-9.2,0.1),(0.4,-10.6,0.25)),((0.0,-11.5,0.6),(0.0,-8.6,-0.1))][STYLE]
bpy.ops.object.camera_add(location=P[0], rotation=(math.pi/2,0,0)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50; cam.data.sensor_fit = 'VERTICAL'
cam.data.dof.use_dof = True; cam.data.dof.focus_object = ch; cam.data.dof.aperture_fstop = 2.8
cam.keyframe_insert('location', frame=1); cam.location = P[1]; cam.keyframe_insert('location', frame=N)
for fc in cam.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(cam.animation_data.action,'layers') else cam.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'BEZIER'
if still:
    sc.frame_set(N//2); sc.render.filepath = OUT + '.png'; bpy.ops.render.render(write_still=True)
else:
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = OUT + '_'; bpy.ops.render.render(animation=True)
