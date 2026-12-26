import bpy,bmesh,math,sys,random
from mathutils import Vector
from shapely.geometry import LineString
which=sys.argv[1]; W,H,S=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=S; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=10; cy.transmission_bounces=8; cy.caustics_refractive=False; cy.caustics_reflective=False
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
if which=='r1':
    world('000000',0); random.seed(5)
    dark=mat('d','2E4445',.95,.36); teal=mat('t','2E6E6F',.85,.28); ice=mat('i','8FDFE0',0,.3,emit=3.4)
    N=6; gaps={0:[(.10,.92)],1:[(.04,.40),(.45,.97)],2:[(.02,.23),(.27,.62),(.66,.99)],3:[(.05,.33),(.365,.55),(.585,.985)],4:[(0,.17),(.2,.46),(.49,.71),(.74,.97)],5:[(.03,.2),(.225,.37),(.395,.64),(.665,.82),(.845,1.0)]}
    for k in range(N):
        R=.62+k*.56; ln=stad(1.15,R); T=ln.length; h=.7+(N-1-k)*.34
        for j,(a,b) in enumerate(gaps[k]):
            seg=substring(ln,a*T,b*T); hh=h*(1+.10*((j*7+k*3)%3-1))
            m=dark
            prism(seg.buffer(.13,resolution=10).simplify(.002),hh,m,.035,4)
    # the parcel in motion: one lit baton between two hand-offs
    ln=stad(1.15,.62+3*.56); seg=substring(ln,.335*ln.length,.362*ln.length)
    ln=stad(1.15,.62+2*.56); seg=substring(ln,.635*ln.length,.645*ln.length)
    prism(substring(stad(1.15,.62+4*.56),.722*stad(1.15,.62+4*.56).length,.728*stad(1.15,.62+4*.56).length).buffer(.13),.7+.34+.22,ice,.05,5)
    area((-8,3,5),(0,0,1),3,2300,'DAF3F3',1.0); area((9,1,3.5),(0,0,1),3,3600,'3FA0A2',1.0); area((0,9,6),(0,0,1.5),7,800,'BFEFF0',1.0); area((-6,-8,1.6),(-1,-2,.6),3.2,1300,'63AAAB',.8); area((5,-9,5),(1,-2,.8),3.2,900,'8FD0D1',.8)
    cam((0,-13.6,8.2),(0,-.1,.55),41)
if which=='r4':
    world('E8FBFB',.55); sc.render.film_transparent=True; cy.film_transparent_glass=True; cy.film_transparent_roughness=.3
    M=[mat('a','1B2224',.85,.24,coat=.4),mat('b','0D3B3A',.6,.22,coat=.6),mat('c','2F7273',.45,.24,coat=.6),mat('d','63AAAB',.25,.22,coat=.7),mat('e','A8DEDF',0,.12,.75,1.35,coat=.5),mat('g','E9FBFB',0,.08,.92,1.3,coat=.5)]
    seq=[0,0,1,1,2,3,4,5,5,4,3,2,1,1,0,0,0]; n=len(seq)
    P=LineString([(-.78,0),(.78,0)]).buffer(.46,resolution=28)
    for i,s in enumerate(seq):
        t=i/(n-1); x=(t-.5)*11.6; z=1.5*math.sin(math.pi*t)-.35; 
        o=prism(P,.26,M[s],.12,8,-.13)
        from mathutils import Matrix as X
        # stand the baton up, spin it on its own length, lean it along the arc
        o.matrix_world=X.Translation((x,0,z))@X.Rotation(math.radians(-52+104*t),4,'Y')@X.Rotation(math.radians(28+124*t),4,'Z')@X.Rotation(math.radians(18),4,'X')@X.Rotation(math.radians(90),4,'Y')
    area((-4,-6,7),(0,0,0),5,900,'FFFFFF'); area((6,-4,5),(0,0,0),4,600,'BFF3F3'); area((0,5,6),(0,0,.5),8,900,'FFFFFF',2); area((0,-4,-5),(0,0,0),6,220,'63AAAB')
    cam((0,-13,1.0),(0,0,.42),46)
if which=='n1':
    world('000000',0); random.seed(3)
    dark=mat('d','12191A',.85,.33); g=mat('g','4FC484',0,.35,emit=1.15)
    from shapely.geometry import box
    for i in range(-11,12):
        for j in range(-5,8):
            d=math.hypot(i*.9,(j-0)*1.0); h=1.1+1.15*math.exp(-(d/3.4)**2)+.38*math.sin(i*.75+j*.6)
            if (i,j)==(0,0): h=3.9
            if i==0 and j<0: h=.5
            o=prism(box(-.2,-.2,.2,.2),h,g if (i,j)==(0,0) else dark,.03,3); o.location=(i*.78,j*.78,0)
    bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(mat('f','020403',0,.4))
    area((-9,5,7),(0,0,1.5),5,1100,'9FE8C0',1.5); area((9,6,6),(0,0,1.5),5,1000,'2E8A5A',1.5); area((0,10,4),(0,0,2),12,600,'E3EFE5',.6); area((0,-9,10),(0,0,0),6,60,'E3EFE5')
    cam((0,-10.6,5.6),(0,.3,1.55),48,2.2,11.0)
if which=='n4':
    world('EAF7EF',.6); sc.render.film_transparent=True; cy.film_transparent_glass=True; cy.film_transparent_roughness=.3
    from shapely.geometry import box
    M=[mat('a','1A2526',.8,.25,coat=.4),mat('b','162F31',.6,.24,coat=.6),mat('c','2E8A5A',.4,.24,coat=.6),mat('d','73D199',.2,.22,coat=.7),mat('e','B6EBCB',0,.12,.75,1.35,coat=.5),mat('g','EEFBF3',0,.08,.92,1.3,coat=.5)]
    seq=[0,0,0,1,1,2,2,3,4,5,5,4,3,2,1,0]; n=len(seq); B=box(-.26,0,.26,3.3)
    for i,s in enumerate(seq):
        t=i/(n-1); a=90*(1-t)**1.0; e=(1-math.cos(math.pi*t))/2; a=90*(1-e)
        if i==n-1: m=mat('lit','73D199',0,.3,coat=.6,emit=.35)
        else: m=M[s]
        o=prism(B,.5,m,.07,5,-.25); x=(t-.5)*9.7+.1
        o.rotation_euler=(math.radians(90),0,0); o.location=(0,0,0)
        e_=bpy.data.objects.new('e',None); sc.collection.objects.link(e_); o.parent=e_; e_.location=(x,0,-1.55); e_.rotation_euler=(0,-math.radians(a)*-1*-1,math.radians(-24))
    area((-4,-6,7),(0,0,0),5,900,'FFFFFF'); area((6,-4,5),(0,0,0),4,600,'C8F5DA'); area((0,5,6),(0,0,.5),8,900,'FFFFFF',2); area((0,-4,-5),(0,0,0),6,200,'73D199')
    cam((0,-13,1.2),(0,0,.05),44)
sc.render.filepath=f'/home/claude/cs/bb/{which}{"" if W>1500 else "-t"}.png'; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
