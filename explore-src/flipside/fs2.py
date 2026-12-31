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
    import os; z=float(os.environ.get('CZ',1)); loc=tuple(t+(l-t)*z for l,t in zip(loc,tgt)); fd=fd and fd*z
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

sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure={'bb':-.35,'sm':-.2,'w1':-.1,'w2':-.45,'w3':.1}.get(which,0)
D='/home/claude/fs/'; TAN=math.tan(math.radians(11.6)); CS,SN=math.cos(math.radians(11.6)),math.sin(math.radians(11.6))
from shapely.geometry import Polygon,LineString,box
from shapely import affinity
def tex(n,f,rough=.55,emit=0,sx=1,sy=1,ox=0,oy=0,w=1,h=1):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f); t.extension='EXTEND'; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/w,1/h,1); mp.inputs['Location'].default_value=(.5+ox/w,.5+oy/h,0)
    nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=.15
    if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def slab(poly,h,face,side,z=0,bev=.02):
    o=prism(poly,h,side,bev,3,z); o.data.materials.append(face); 
    for p in o.data.polygons: p.material_index=1 if p.normal.z>.9 else 0
    return o
def sun(d,e,col,ang):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=hx(col)[:3]; l.angle=math.radians(ang); o=bpy.data.objects.new('s',l); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
def ground(col,rough=.7,bump=0,scale=6):
    m=mat('gr',col,0,rough); bpy.ops.mesh.primitive_plane_add(size=120); bpy.context.object.data.materials.append(m)
    if bump:
        nt=m.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=9; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.05; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Normal'])
    return m
def letters(paths,k,ox,oy,h,z,mt,bev=.02):   # svg 'M x y L ... Z' outlines, evenodd
    import re
    c=bpy.data.curves.new('w','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=h/2; c.bevel_depth=bev; c.bevel_resolution=3
    for d in paths:
        for sub in re.findall(r'M([^MZ]*)Z?',d):
            P_=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+) (-?[\d.]+)',sub)]
            if P_[0]==P_[-1]: P_=P_[:-1]
            s_=c.splines.new('POLY'); s_.points.add(len(P_)-1); s_.use_cyclic_u=True
            for pt,(x,y) in zip(s_.points,P_): pt.co=(ox+x*k,oy-y*k,0,1)
    o=bpy.data.objects.new('w',c); o.location=(0,0,z+h/2); sc.collection.objects.link(o); c.materials.append(mt); return o
def text(tx,size,loc,ext,mt,sp=.95,rot=0,align='LEFT',bev=.03,leading=.92):
    c=bpy.data.curves.new('t','FONT'); c.body=tx; c.font=bpy.data.fonts.load(D+'bl/mona.ttf'); c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=3; c.space_character=sp; c.space_line=leading; c.align_x=align; o=bpy.data.objects.new('t',c); o.location=loc; o.rotation_euler=(0,0,rot); sc.collection.objects.link(o); c.materials.append(mt); return o
if which=='bb':   # the billboard, cut once, its lower half slid over
    W_,H_=13.0,6.7; world('BFE0D0',.35); ground('1C4034',.75,.5,5)
    r=box(-W_/2,-H_/2,W_/2,H_/2); cy0=-.55; up=Polygon([(-40,cy0-40*TAN),(40,cy0+40*TAN),(40,60),(-40,60)]); lo=Polygon([(-40,cy0-40*TAN),(40,cy0+40*TAN),(40,-60),(-40,-60)])
    side=mat('sd','E9F2DC',0,.5); g=.07; dx,dy=1.05*CS,1.05*SN
    slab(affinity.translate(r.intersection(up),-dx*.35,g-dy*.35),.55,tex('a',D+'tex/bbt.png',w=W_,h=H_,ox=dx*.35,oy=-g+dy*.35),side,.25)
    slab(affinity.translate(r.intersection(lo),dx*.65,-g+dy*.65),.55,tex('b',D+'tex/bbb.png',.5,w=W_,h=H_,ox=-dx*.65,oy=g-dy*.65),side,.62)
    sun((.62,-.55,-.62),4.6,'FFF0D8',.9); 
    # light through a grill: bars held off to the side
    k=mat('k','000000',0,1)
    for i in range(7):
        b=prism(affinity.rotate(box(-30,-.42,30,.42),11.6,origin=(0,0)),.1,k,.01,1); b.location=(-9.5+0,9.6+(i-3)*2.6+(-1.2),9.5); b.visible_camera=False
    cam((0,-7.5,21.5),(.15,-.1,.2),46)
if which=='sm':   # Smell that? on the grill
    world('0B1512',.35); random.seed(3)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-2.3)); co=mat('co','FF2A00',0,.8,emit=1.5); bpy.context.object.data.materials.append(co)
    nt=co.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.1; n.inputs['Detail'].default_value=6; rp=nt.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=.36; e[0].color=hx('7A0D00'); e[1].position=.66; e[1].color=hx('FFA22B'); m_=e.new(.5); m_.color=hx('F23A00'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color'])
    rk=mat('rk','191512',0,.95); 
    for i in range(760):
        x,y=random.uniform(-11,11),random.uniform(-7.5,8.5); r=random.uniform(.32,.62); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(x,y,-1.85+random.uniform(-.25,.2))) ; o=bpy.context.object; o.scale=(1,random.uniform(.7,1.1),random.uniform(.6,.9)); o.rotation_euler=(random.random()*3,random.random()*3,random.random()*3); o.data.materials.append(rk)
        for v in o.data.vertices: v.co*=random.uniform(.84,1.12)
    bar=mat('bar','131a18',.9,.38)
    for i in range(-7,9): prism(affinity.rotate(box(-20,-.33,20,.33),11.6,origin=(0,0)),.42,bar,.1,5).location=(0,i*1.12,-.42)
    text('Smell\nthat?',4.15,(-4.75,.62,.42),.40,mat('li','C4F68C',0,.38,coat=.4),.93,math.radians(0),bev=.06,leading=.86)
    area((-7,-5,9),(0,0,0),4,1300,'F4FFE6'); area((8,8,7),(0,0,0),5,520,'BFF0D0'); area((0,-1,-1.2),(0,0,3),9,420,'FF3A08')
    cam((0,-6.6,15.6),(0,-.25,.1),43)
if which in('w1','w2','w3'):
    import re as _r
    sv=open('/home/claude/soul/assets/img/cs-pa-logo-h.svg').read(); PT=_r.findall(r'<path d="([^"]*)"',sv); LT,C1,C2=PT[:-2],PT[-2],PT[-1]; wx,wy=539.87/2,51
def pword(k,cx,cy,h,z,ma,mc,lit,hc=None,bev=.02):
    letters(LT,k,cx-wx*k,cy+wy*k,h,z,ma,bev); letters([C1],k,cx-wx*k,cy+wy*k,hc or h,z,mc,bev); letters([C2],k,cx-wx*k,cy+wy*k,hc or h,z,lit,bev)
if which=='w1':   # the name as a sign, the last cell switched on
    world('8C9199',.12); ground('1B1A19',.8,.6,4); ch=mat('ch','F4F4F1',0,.45); lit=mat('lt','F2400A',0,.4,emit=.95)
    k=.0232; pword(k,0,.1,.75,0,ch,ch,lit,.95,.025); cx=(478.53-wx)*k; cyy=.1+(wy-69.7)*k; area((cx,cyy,1.6),(cx,cyy,0),.6,34,'FF4A10')
    sun((.75,-.42,-.42),4.2,'FFEBD6',.7); q=mat('k','000000',0,1)
    for i in range(5):
        b=prism(affinity.rotate(box(-40,-(.9 if i%2 else 1.9),40,(.9 if i%2 else 1.9)),60,origin=(0,0)),.1,q,.01,1); b.location=(-17+(i-2)*6.4,9,10); b.visible_camera=False
    cam((0,-7.6,16.6),(.05,.0,.2),45)
if which=='w2':   # the name in ink, standing on Laterite, low light
    world('F0A080',.45); ground('E8501C',.7); ink=mat('ink','101010',0,.34,coat=.3); ch=mat('ch','F4F4F1',0,.42)
    pword(.0232,0,.15,1.15,0,ink,ink,ch,1.5,.03)
    sun((.78,-.40,-.40),4.4,'FFEBD6',.8); area((-6,-7,7),(0,0,0),4,420,'FFE6D6')
    cam((0,-8.4,15.6),(.12,-.15,.3),45)
if which=='w3':   # 15 focus areas: the index as tiles, one lit
    world('000000',.0); ground('0E0E0E',.6); gr=mat('gr2','2C2C2C',0,.42,coat=.08); lit=mat('lt','EE4A10',0,.45,emit=.25); ch=mat('ch','F4F4F1',0,.45); dk=mat('dk','141414',0,.5)
    T_='Cy Ai Lx Ip Nw Cl Do In Os Se Dc Ds Rs Bc Et'.split(); fo=bpy.data.fonts.load('/home/claude/cs/bb/g500.ttf')
    for n,t in enumerate(T_):
        c_,r_=n%5,n//5; x=(c_-2)*2.62; y=(1-r_)*2.62; on=n==0; h=[.5,.8,.4,.65,.5,.7,.45,.9,.55,.4,.45,.6,.8,.5,.7][n]+(0.75 if on else 0)
        prism(box(x-1.22,y-1.22,x+1.22,y+1.22),h,lit if on else gr,.05,4)
        cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=fo; cu.size=1.45; cu.extrude=.03; cu.space_character=.95; o=bpy.data.objects.new('t',cu); o.location=(x-.98,y-.42,h+.03); sc.collection.objects.link(o); cu.materials.append(dk if on else ch)
        if on: area((x,y,h+1.6),(x,y,0),1.2,16,'FF7A40')
    random.seed(11)
    for c_ in range(-3,8):
        for r_ in range(-4,7):
            if 0<=c_<5 and 0<=r_<3: continue
            x=(c_-2)*2.62; y=(1-r_)*2.62; prism(box(x-1.22,y-1.22,x+1.22,y+1.22),random.uniform(.25,.8),gr,.05,4)
    sun((.72,-.50,-.42),1.5,'FFEFE0',1.5); area((-9,9,9),(0,0,0),7,900,'B9C2CE'); area((0,-12,8),(0,0,0),6,350,'FFE6D6')
    cam((-1.7,-8.6,16.2),(-.1,-.1,.4),43,8,18.3)
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
