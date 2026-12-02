# Teste: Joana chibi feita de formas simples, estandarte e cenário, câmera em movimento. Rodar:
# blender --background --python blender/joana_teste.py -- out/blender/joana-teste
import bpy, math, sys
out = sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '/tmp/joana-teste'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.fps = 24; sc.frame_start, sc.frame_end = 1, 72   # 3 s
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'AgX'
def mat(name, rgb, rough=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m
def add(obj, m, name):
    obj.name = name; obj.data.materials.append(m)
    for p in obj.data.polygons: p.use_smooth = True
    return obj
skin=mat('pele',(0.95,0.72,0.58)); hair=mat('cabelo',(0.25,0.14,0.08)); armor=mat('armadura',(0.7,0.72,0.78),0.25)
tunic=mat('tunica',(0.35,0.18,0.1)); white=mat('bandeira',(0.95,0.95,0.92),0.9); gold=mat('ouro',(0.9,0.7,0.2),0.3)
grass=mat('grama',(0.22,0.4,0.15),0.9); stone=mat('pedra',(0.45,0.4,0.35),0.9); dark=mat('olho',(0.02,0.02,0.03),0.2)
# personagem (cabeça grande = chibi)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(0,0,1.45)); head=add(bpy.context.object, skin,'cabeca')
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.54, location=(0,0.03,1.52)); h=bpy.context.object; h.scale=(1,1,0.8); add(h,hair,'cabelo')
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(0,0,1.45)); 
for s in (-1,1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(0.19*s,-0.45,1.42)); e=bpy.context.object; e.scale=(1,0.5,1.3); add(e,dark,'olho')
bpy.ops.mesh.primitive_capsule_add if False else None
bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=0.7, location=(0,0,0.75)); body=add(bpy.context.object, armor,'corpo')
bpy.ops.mesh.primitive_cone_add(radius1=0.45, radius2=0.3, depth=0.4, location=(0,0,0.5)); add(bpy.context.object, tunic,'saia')
for s in (-1,1):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=0.4, location=(0.15*s,0,0.2)); add(bpy.context.object, armor,'perna')
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(0.38*s,-0.05,0.85)); add(bpy.context.object, skin,'mao')
# estandarte
bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=2.8, location=(0.42,-0.05,1.4)); add(bpy.context.object, gold,'mastro')
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.42,-0.05,2.4), rotation=(math.pi/2,0,0)); flag=add(bpy.context.object, white,'bandeira'); flag.scale=(0.8,1,0.55); flag.location.x=0.85
bpy.ops.object.modifier_add(type='SUBSURF') if False else None
wave = flag.modifiers.new('onda','WAVE'); wave.height=0.07; wave.width=0.8; wave.speed=0.15; wave.use_normal=True
# chão e muralha
bpy.ops.mesh.primitive_plane_add(size=40, location=(0,0,0)); add(bpy.context.object, grass,'chao')
for i,x in enumerate(range(-6,7,2)):
    bpy.ops.mesh.primitive_cube_add(size=1.6, location=(x*1.0, 7, 1.6 if i%2 else 2.2)); w=bpy.context.object; w.scale=(1.2,1,1.8 if i%2 else 2.6); add(w, stone,'muralha')
# luz e céu
bpy.ops.object.light_add(type='SUN', location=(4,-4,6)); L=bpy.context.object; L.data.energy=4; L.rotation_euler=(math.radians(55),0,math.radians(35)); L.data.color=(1,0.8,0.55)
w = bpy.data.worlds.new('ceu'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1.0,0.62,0.35,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.2; sc.world=w
# câmera com aproximação lenta
bpy.ops.object.camera_add(location=(0.2,-6.0,1.4), rotation=(math.radians(88),0,0)); cam=bpy.context.object; sc.camera=cam; cam.data.lens=50
cam.keyframe_insert('location', frame=1); cam.location=(0.2,-4.0,1.5); cam.keyframe_insert('location', frame=72)
# leve balanço do personagem (respiração)
for o in bpy.data.objects:
    if o.name.startswith(('cabeca','cabelo','olho')):
        o.keyframe_insert('location', frame=1); o.location.z += 0.04; o.keyframe_insert('location', frame=36); o.location.z -= 0.04; o.keyframe_insert('location', frame=72)
sc.render.filepath = out + '_'
bpy.ops.render.render(animation=True)
