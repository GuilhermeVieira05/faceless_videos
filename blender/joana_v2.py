# Joana chibi v2 (iteração 2). Uso: blender --background --python blender/joana_v2.py -- <saida_sem_ext> [still]
import bpy, math, sys
args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
out = args[0] if args else '/tmp/joana-v2'; still = 'still' in args
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.fps = 24; sc.frame_start, sc.frame_end = 1, 96
sc.view_settings.view_transform = 'Standard'
def mat(name, rgb, rough=0.55, metal=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m
def finish(o, m, name, smooth=True):
    o.name = name; o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o
def sphere(name, m, loc, r, sc3=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o=bpy.context.object; o.scale=sc3; return finish(o,m,name)
def cyl(name, m, loc, r, d, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=32); return finish(bpy.context.object,m,name)
skin=mat('pele',(0.98,0.74,0.6),0.5); hair=mat('cabelo',(0.32,0.17,0.08),0.45); steel=mat('aco',(0.7,0.72,0.8),0.4,0.35)
tunic=mat('tunica',(0.55,0.2,0.12),0.8); white=mat('branco',(0.82,0.82,0.8),0.7); iris=mat('iris',(0.25,0.14,0.07),0.2); black=mat('preto',(0.02,0.02,0.03),0.2)
gold=mat('ouro',(1,0.72,0.2),0.3,0.8); grass=mat('grama',(0.33,0.55,0.2),0.9); stone=mat('pedra',(0.62,0.55,0.48),0.9); blush=mat('rubor',(1,0.45,0.45),0.7)
red=mat('vermelho',(0.7,0.1,0.1),0.7)
# ---- cabeça (chibi: cabeça grande)
HZ=1.45
sphere('cabeca',skin,(0,0,HZ),0.5,(1,0.95,0.95))
for s in (-1,1):
    sphere('olho_branco',white,(0.17*s,-0.43,HZ-0.02),0.12,(1,0.45,1.25))
    sphere('iris',iris,(0.17*s,-0.465,HZ-0.02),0.085,(1,0.35,1.2))
    sphere('pupila',black,(0.17*s,-0.485,HZ-0.02),0.05,(1,0.3,1.2))
    sphere('brilho',white,(0.145*s,-0.495,HZ+0.03),0.022)
    sphere('rubor',blush,(0.3*s,-0.4,HZ-0.17),0.075,(1,0.3,0.7))
sphere('boca',black,(0,-0.47,HZ-0.2),0.05,(1.6,0.3,0.55))
# cabelo: casca com a testa e o rosto vazados (franja + corte tigela)
hairball=sphere('cabelo',hair,(0,0.05,HZ+0.03),0.55,(1.02,1,0.98))
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-0.62,HZ-0.08)); cut=bpy.context.object; cut.scale=(0.78,0.6,0.62); cut.name='corte'
bm=hairball.modifiers.new('rosto','BOOLEAN'); bm.object=cut; bm.operation='DIFFERENCE'; cut.hide_render=True; cut.display_type='WIRE'
# franja
fr=sphere('franja',hair,(0,-0.36,HZ+0.3),0.2,(1.9,0.5,0.55))
# ---- corpo
body=cyl('corpo',steel,(0,0,0.84),0.27,0.62)
sphere('ombro',steel,(0,0,1.1),0.29,(1,0.9,0.5))
bpy.ops.mesh.primitive_cone_add(radius1=0.5,radius2=0.27,depth=0.5,location=(0,0,0.5),vertices=48); finish(bpy.context.object,tunic,'saia')
cyl('cinto',gold,(0,0,0.62),0.285,0.07)
for s in (-1,1):
    cyl('perna',skin,(0.14*s,0,0.2),0.075,0.4); sphere('bota',steel,(0.14*s,-0.04,0.06),0.12,(1,1.3,0.7))
# braços: esquerda abaixada, direita segurando o mastro
cyl('braco_e',steel,(-0.36,-0.03,0.92),0.07,0.38,rot=(0,math.radians(-18),0)); sphere('mao_e',skin,(-0.43,-0.03,0.74),0.085)
cyl('braco_d',steel,(0.37,-0.1,1.0),0.07,0.34,rot=(math.radians(-30),math.radians(20),0)); sphere('mao_d',skin,(0.44,-0.2,0.92),0.09)
# ---- estandarte
cyl('mastro',gold,(0.44,-0.2,1.5),0.028,3.0); sphere('ponta',gold,(0.44,-0.2,3.02),0.06)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=40,y_subdivisions=24,size=1,location=(1.05,-0.2,2.55),rotation=(math.pi/2,0,0)); fl=bpy.context.object; fl.scale=(1.1,1,0.75); fl.name='bandeira'
fl.data.materials.append(white)
for p in fl.data.polygons: p.use_smooth=True
wv=fl.modifiers.new('onda','WAVE'); wv.height=0.16; wv.width=0.9; wv.narrowness=2.0; wv.speed=0.18; wv.use_x=True; wv.use_y=False; wv.use_normal=True
bpy.ops.mesh.primitive_grid_add(x_subdivisions=40,y_subdivisions=24,size=1,location=(1.05,-0.19,2.55),rotation=(math.pi/2,0,0)); bd=bpy.context.object; bd.scale=(1.17,1,0.82); bd.name='borda'; bd.data.materials.append(gold)
wv2=bd.modifiers.new('onda','WAVE'); wv2.height=0.16; wv2.width=0.9; wv2.narrowness=2.0; wv2.speed=0.18; wv2.use_x=True; wv2.use_y=False; wv2.use_normal=True
# ---- cenário: chão, muralha com ameias, torres
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,0)); finish(bpy.context.object,grass,'chao')
cyl('muro',stone,(0,9,2),0.01,0.01)  # placeholder
bpy.data.objects.remove(bpy.context.object)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,9,2)); wl=bpy.context.object; wl.scale=(30,1.4,4); finish(wl,stone,'muralha',False)
for i in range(-14,15):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(i*1.0,8.5,4.35)); c=bpy.context.object; c.scale=(0.6,0.8,0.7); finish(c,stone,'ameia',False)
for x in (-5,5):
    t=cyl('torre',stone,(x,8,3.5),1.4,7); bpy.ops.mesh.primitive_cone_add(radius1=1.7,radius2=0,depth=2.4,location=(x,8,8.2),vertices=32); finish(bpy.context.object,red,'telhado')
# ---- luz e céu
bpy.ops.object.light_add(type='SUN'); L=bpy.context.object; L.data.energy=1.5; L.data.color=(1,0.82,0.6); L.rotation_euler=(math.radians(50),math.radians(10),math.radians(30))
bpy.ops.object.light_add(type='AREA',location=(-3,-4,3)); F=bpy.context.object; F.data.energy=120; F.data.size=4; F.data.color=(0.8,0.88,1)
F.rotation_euler=(math.radians(70),0,math.radians(-35))
w=bpy.data.worlds.new('ceu'); w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
tc=nt.nodes.new('ShaderNodeTexCoord'); gr=nt.nodes.new('ShaderNodeTexGradient'); ramp=nt.nodes.new('ShaderNodeValToRGB'); mp=nt.nodes.new('ShaderNodeMapping')
mp.inputs['Rotation'].default_value=(0,math.radians(-90),0)
ramp.color_ramp.elements[0].color=(1.0,0.55,0.25,1); ramp.color_ramp.elements[1].color=(0.35,0.55,0.9,1)
nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],gr.inputs['Vector']); nt.links.new(gr.outputs['Fac'],ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'],bg.inputs['Color'])
bg.inputs['Strength'].default_value=0.55; sc.world=w
# ---- câmera: aproximação suave e leve órbita
bpy.ops.object.camera_add(location=(0.4,-7.2,1.6)); cam=bpy.context.object; sc.camera=cam; cam.data.lens=50
tg=bpy.data.objects.new('alvo',None); sc.collection.objects.link(tg); tg.location=(0.3,0,1.7)
tc_=cam.constraints.new('TRACK_TO'); tc_.target=tg; tc_.track_axis='TRACK_NEGATIVE_Z'; tc_.up_axis='UP_Y'
cam.data.dof.use_dof=True; cam.data.dof.focus_object=tg; cam.data.dof.aperture_fstop=4.0
cam.keyframe_insert('location',frame=1); cam.location=(0.7,-5.2,1.6); cam.keyframe_insert('location',frame=96)
# respiração: cabeça e cabelo sobem e descem
for o in bpy.data.objects:
    if o.name.split('.')[0] in ('cabeca','cabelo','franja','olho_branco','iris','pupila','brilho','rubor','boca'):
        z=o.location.z; o.keyframe_insert('location',frame=1); o.location.z=z+0.035; o.keyframe_insert('location',frame=48); o.location.z=z; o.keyframe_insert('location',frame=96)
if still:
    sc.frame_set(48); sc.render.filepath=out+'.png'; bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath=out+'_'; bpy.ops.render.render(animation=True)
