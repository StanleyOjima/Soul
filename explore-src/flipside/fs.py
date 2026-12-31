import bpy,bmesh,math,sys,random
from mathutils import Vector
from shapely.geometry import LineString
which=sys.argv[1]; W,H,S=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=S; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=6; cy.transmission_bounces=8; cy.caustics_refractive=False; cy.caustics_reflective=False
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast' 
def hx(h): 
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(n,col,metal=0,rough=.3,trans=0,ior=1.45,emit=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=hx(col); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=hx(col); b.inputs['Emission Strength'].default_value=emit
    return m
def prism(poly,h,mt,bev=.03,seg=4,z=0):
    me=bpy.data.meshes.new('p'); bm=bmesh.new(); vs=[bm.verts.new((x,y,z)) for x,y in list(poly.exterior.coords)[:-1]]; f=bm.faces.new(vs); 
    if f.normal.z>0: pass
    bm.normal_update()
    r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,h),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); o.data.materials.append(mt)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(50)
    for p in me.polygons: p.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=False
    return o
def area(loc,tgt,size,power,col,sy=None):
    l=bpy.data.lights.new('l','AREA'); l.energy=power; l.color=hx(col)[:3]; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
def cam(loc,tgt,lens,fs=None,fd=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o
    if fs: c.dof.use_dof=True; c.dof.aperture_fstop=fs; c.dof.focus_distance=fd
def world(col,st):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=hx(col); b.inputs[1].default_value=st
def stad(L,R,n=64):   # stadium path, counter-clockwise, param by arc length
    pts=[]
    for i in range(n+1): a=-math.pi/2+math.pi*i/n; pts.append((L+R*math.cos(a),R*math.sin(a)))
    for i in range(n+1): a=math.pi/2+math.pi*i/n; pts.append((-L+R*math.cos(a),R*math.sin(a)))
    pts.append(pts[0]); return LineString(pts)
from shapely.ops import substring

from shapely.geometry import box
CELLS=[[4,0,2.56],[5,0,2.33],[6,0,2.04],[7,0,1.7],[8,0,1.31],[2,1,3.56],[3,1,3.46],[4,1,3.28],[5,1,3.04],[6,1,2.74],[7,1,2.37],[8,1,1.96],[9,1,1.49],[10,1,1.2],[1,2,4.31],[2,2,4.28],[3,2,4.17],[4,2,3.98],[5,2,3.73],[6,2,3.4],[7,2,3.01],[8,2,2.57],[9,2,2.08],[10,2,1.55],[11,2,1.2],[1,3,5.02],[2,3,4.98],[3,3,4.86],[4,3,4.66],[5,3,4.38],[6,3,4.03],[7,3,3.62],[8,3,3.16],[9,3,2.64],[10,3,2.08],[11,3,1.49],[0,4,5.64],[1,4,5.7],[2,4,5.67],[3,4,5.53],[4,4,5.31],[5,4,5.01],[6,4,4.63],[7,4,4.19],[8,4,3.7],[9,4,3.16],[10,4,2.57],[11,4,1.96],[12,4,1.31],[0,5,6.29],[1,5,6.36],[2,5,6.32],[3,5,6.17],[4,5,5.92],[5,5,5.59],[6,5,5.18],[7,5,4.71],[8,5,4.19],[9,5,3.62],[10,5,3.01],[11,5,2.37],[12,5,1.7],[0,6,6.91],[1,6,6.99],[2,6,6.95],[3,6,6.78],[4,6,6.5],[5,6,6.13],[6,6,5.69],[7,6,5.18],[8,6,4.63],[9,6,4.03],[10,6,3.4],[11,6,2.74],[12,6,2.04],[0,7,7.5],[1,7,7.59],[2,7,7.54],[3,7,7.34],[4,7,7.02],[5,7,6.62],[6,7,6.13],[7,7,5.59],[8,7,5.01],[9,7,4.38],[10,7,3.73],[11,7,3.04],[12,7,2.33],[0,8,8.04],[1,8,8.15],[2,8,8.09],[3,8,7.85],[4,8,7.48],[5,8,7.02],[6,8,6.5],[7,8,5.92],[8,8,5.31],[9,8,4.66],[10,8,3.98],[11,8,3.28],[12,8,2.56],[1,9,8.67],[2,9,8.58],[3,9,8.28],[4,9,7.85],[5,9,7.34],[6,9,6.78],[7,9,6.17],[8,9,5.53],[9,9,4.86],[10,9,4.17],[11,9,3.46],[1,10,9.12],[2,10,8.97],[3,10,8.58],[4,10,8.09],[5,10,7.54],[6,10,6.95],[7,10,6.32],[8,10,5.67],[9,10,4.98],[10,10,4.28],[11,10,3.56],[2,11,9.12],[3,11,8.67],[4,11,8.15],[5,11,7.59],[6,11,6.99],[7,11,6.36],[8,11,5.7],[9,11,5.02],[10,11,4.31],[4,12,8.04],[5,12,7.5],[6,12,6.91],[7,12,6.29],[8,12,5.64]]
OUT=sys.argv[5]; T=float(sys.argv[6]) if len(sys.argv)>6 else 1.
def pacta(dark):
    if dark: world('000000',0); G=mat('g','141414',0,.55); CE=mat('c','F4F4F1',0,.42); LI=mat('l','EE4A10',0,.4,emit=1.1)
    else: world('E8602E',.25); G=mat('g','EA5A26',0,.7); CE=mat('c','101010',0,.34,coat=.35); LI=mat('l','FFF6EA',0,.4,emit=1.6)
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,0)); bpy.context.object.data.materials.append(G)
    for i,j,w in CELLS:
        x=(i-6)*.5; y=-(j-6)*.5; r=min(1,math.hypot(i-6,j-6)/6.9); z=math.sqrt(1-r*r); a=w/40
        lit=(i,j)==(2,9); h=(.09+.95*z**1.3*(.45+.55*w/9.1))*T; 
        if lit: h+=.05
        prism(box(x-a,y-a,x+a,y+a),max(.02,h),LI if lit else CE,min(.022,a*.3),3)
        if lit: area((x,y,h+.35),(x,y,0),.42,(6 if dark else 5),'FF4A10' if dark else 'FFE9CF')
if which in('pd','po'):
    d=which=='pd'; pacta(d)
    if d: area((-8.5,-7.5,3.4),(0,0,.3),1.5,1500,'FFF1E2'); area((7,6,6),(0,0,0),5,60,'8C9199')
    else: area((-9,-7.5,4.2),(0,0,.3),1.3,2600,'FFF1E2'); area((5,8,9),(0,0,0),7,700,'FFC2A0'); area((0,0,14),(0,0,0),8,500,'FFE4D4')
    cam((-.12,-7.9,13.4),(-.12,-.12,.22),56,5,15.3)
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
