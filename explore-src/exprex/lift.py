import sys,math,random
sys.argv_=sys.argv[:]; which,W,H,SP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; DO=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=SP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=7; sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='Standard'; sc.render.use_persistent_data=True
A='/home/claude/cs/ex/'
def hx(h): 
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return (*[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c],1)
def mat(n,col=None,metal=0,rough=.4,emit=0,img=None,coat=0,bump=None,scale=1):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if col: b.inputs['Base Color'].default_value=hx(col)
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A+img); nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    elif emit: b.inputs['Emission Color'].default_value=hx(col); b.inputs['Emission Strength'].default_value=emit
    if bump:
        n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=bump[0]; n1.inputs['Detail'].default_value=8; n1.inputs['Distortion'].default_value=bump[3] if len(bump)>3 else 0; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[0].color=hx(bump[1]); r.color_ramp.elements[1].color=hx(bump[2]); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=bump[4] if len(bump)>4 else (1,1,1); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n1.inputs[0]); nt.links.new(n1.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return m
def box(x0,x1,y0,y1,z0,z1,m,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
    if bev: k=o.modifiers.new('b','BEVEL'); k.width=bev; k.segments=3
    return o
def quad(x0,x1,z0,z1,y,m,uv=(0,0,1,1)):
    me=bpy.data.meshes.new('q'); me.from_pydata([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[],[(0,1,2,3)]); l=me.uv_layers.new(); u=[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])]
    for i in range(4): l.data[i].uv=u[i]
    o=bpy.data.objects.new('q',me); sc.collection.objects.link(o); me.materials.append(m); return o
def area(loc,tgt,sx,sy,p,col):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=p; l.color=hx(col)[:3]; o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False; return o
OW,OH,D=3.55,4.55,3.4   # half width, height, depth of the lift
wall=mat('wall',img='a/slab.webp',rough=.32,coat=.25); br=mat('br','8C6240',.6,.38); wood=mat('wood',None,0,.42,bump=(1.4,'4A2A16','8A5631',.6,(3,3,.35)),coat=.12); dark=mat('dark','0C0A09',0,.5)
floor_=mat('fl',None,0,.22,bump=(1.1,'CDBFA8','F1E9DC',1.6),coat=.3); hall=mat('hall',None,0,.24,bump=(.5,'17110D','2E231B',1.8),coat=.6); led=mat('led','FFE9CC',emit=9)
# marble wall round the opening (texture runs across all four pieces)
X,Z=11,11
def wq(x0,x1,z0,z1): quad(x0,x1,z0,z1,0,wall,((x0+X)/(2*X),(z0+1)/(Z+1),(x1+X)/(2*X),(z1+1)/(Z+1)))
wq(-X,-OW,0,Z-1); wq(OW,X,0,Z-1); wq(-OW,OW,OH,Z-1)
for s in(-1,1): box(min(s*OW,s*(OW+.16)),max(s*OW,s*(OW+.16)),-.1,.5,0,OH+.05,br,.02)
box(-OW-.17,OW+.17,-.11,.5,OH,OH+.17,br,.02); box(-X,-OW-.16,-.05,.02,0,.42,br,.01); box(OW+.16,X,-.05,.02,0,.42,br,.01)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,-30,0)); bpy.context.object.data.materials.append(hall)
# cabin
box(-OW-.3,OW+.3,.02,D+.3,-.2,.0,floor_); box(-OW-.3,OW+.3,.3,D+.3,OH+.02,OH+.2,dark)
quad(-OW-.2,OW+.2,0,OH+.1,D,dark); box(-OW-.35,-OW-.2,.4,D,0,OH,dark); box(OW+.2,OW+.35,.4,D,0,OH,dark)
import bmesh
def rods(P_,r):
    me=bpy.data.meshes.new('r'); bm=bmesh.new()
    for x,y in P_: 
        g=bmesh.ops.create_cone(bm,segments=14,radius1=r,radius2=r,depth=OH,cap_ends=False); bmesh.ops.translate(bm,verts=g['verts'],vec=(x,y,OH/2))
    bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('r',me); sc.collection.objects.link(o); me.materials.append(wood); [setattr(p,'use_smooth',True) for p in me.polygons]
n=46; rods([(-OW-.1+(2*OW+.2)*i/(n-1),D-.05) for i in range(n)],.066); rods([(s*(OW+.12),.62+(D-.7)*i/17) for i in range(18) for s in(-1,1)],.066)
box(-OW-.15,OW+.15,D-.2,D-.12,.03,.075,led); [box(min(s*(OW+.03),s*(OW-.02)),max(s*(OW+.03),s*(OW-.02)),.55,D-.15,.03,.07,led) for s in(-1,1)]
bpy.ops.mesh.primitive_torus_add(major_radius=1.25,minor_radius=.05,location=(0,1.9,OH-.06)); bpy.context.object.scale=(1.9,.9,1); bpy.context.object.data.materials.append(led)
area((0,1.8,OH-.12),(0,1.8,0),4.6,1.8,95,'FFDDB4')
# call button
box(OW+.42,OW+.66,-.06,.0,1.55,2.45,br,.02)
for z,e in((2.2,1),(1.8,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=.07,depth=.04,location=(OW+.54,-.08,z),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('bt','FFF1DC',emit=5) if e else br)
# doors
lf=mat('lf',img='a/d_leaf.webp',rough=.36,metal=.25)
if DO<1:
    for s in(-1,1):
        o=quad(-OW/2,OW/2,0,OH,.16,lf,(0,0,1,1) if s<0 else (1,0,0,1)); o.location.x=s*(OW/2+DO*OW)
        e=box(-.02,.02,.10,.2,0,OH,br); e.location.x=s*(DO*OW+.02)
# the screen
if which in('mon','monp'):
    sw=5.0; sh=sw/1.6; z0=1.02; y=1.25; al=mat('al','C9CACC',.95,.28)
    box(-sw/2-.075,sw/2+.075,y,y+.1,z0-.075,z0+sh+.075,mat('bz','070707',0,.25,coat=.5),.05); quad(-sw/2,sw/2,z0,z0+sh,y-.012,mat('sc',img='hero.png',rough=.35,emit=.92))
    box(-.3,.3,y+.12,y+.2,.05,z0+.6,al,.03); box(-.95,.95,y-.35,y+.55,0,.05,al,.02)
area((-5.5,-8,8.5),(0,0,2),5,3,640,'FFE8CC'); area((7,-7,5),(3,0,2),3,4,170,'FFD9B0')
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=hx('8A7A6A'); w.node_tree.nodes['Background'].inputs[1].default_value=.10
c=bpy.data.cameras.new('c'); cz=2.42; zc=2.42; dist=13.2
c.sensor_fit='HORIZONTAL'; fw={'mon':9.0,'monw':10,'monp':7.6}.get(which,8.7)
if W/H>1.6: fw=11.6
c.sensor_width=36; c.lens=36*dist/fw; o=bpy.data.objects.new('c',c); o.location=(0,-dist,cz); o.rotation_euler=(math.pi/2,0,0); c.shift_y=0; sc.collection.objects.link(o); sc.camera=o
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
