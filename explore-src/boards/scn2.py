import sys
src=open('/home/claude/cs/bb/scn.py').read()
exec(src[:src.index("if which=='r1'")])
from mathutils import Matrix as X
from shapely.geometry import box
D='/home/claude/cs/bb/'
def scr(path,strength=1.0):
    m=bpy.data.materials.new('s'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); t.extension='EXTEND'
    b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=.12; b.inputs['Emission Strength'].default_value=strength; nt.links.new(t.outputs['Color'],b.inputs['Emission Color']); return m
def plane(w,h,mt,rad=0):   # xy plane, centred, uv 0..1
    p=box(-w/2+rad,-h/2+rad,w/2-rad,h/2-rad); p=p.buffer(rad,resolution=16) if rad else p
    me=bpy.data.meshes.new('q'); bm=bmesh.new(); uv=bm.loops.layers.uv.new(); f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in list(p.exterior.coords)[:-1]]); bm.normal_update()
    if f.normal.z<0: f.normal_flip()
    for l in f.loops: l[uv].uv=(l.vert.co.x/w+.5,l.vert.co.y/h+.5)
    bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('q',me); sc.collection.objects.link(o); o.data.materials.append(mt); return o
def rbox(w,h,r): return box(-w/2+r,-h/2+r,w/2-r,h/2-r).buffer(r,resolution=16)
def empty(kids,M):
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); e.matrix_world=M
    for k in kids: k.parent=e
    return e
def floor(mt,z=0): bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,z)); bpy.context.object.data.materials.append(mt)
std=lambda: setattr(sc.view_settings,'view_transform','Standard') or setattr(sc.view_settings,'look','None')
if which=='r3':   # the symbol: three batons, giant, teal on teal
    world('BFE9E9',.38); floor(mat('f','5FA9AA',0,.55))
    M=[mat('a','024443',.15,.2,coat=.8),mat('b','024443',.15,.2,coat=.8),mat('c','EAFAFA',0,.2,coat=.6)]
    for i,(x,y) in enumerate(((0,0),(9.229,16.15),(18.458,32.3))):
        s=.17; a=LineString([((x-18.8)*s,(y-20.4)*s),((x+19.184-18.8)*s,(y+8.541-20.4)*s)]).buffer(6.5*s,resolution=40)
        o=prism(a,.95,M[i],.42,14); o.location=(0,0,.05+i*.62)
    area((-7,6,9),(0,0,0),3,760,'FFFFFF'); area((8,-3,6),(0,0,0),6,260,'DAF3F3'); area((0,-9,7),(0,0,0),6,190,'FFFFFF')
    std(); cam((2.5,-9.8,20.4),(2.5,-.2,.6),46)
if which=='r4':   # parcels going round the track, seen from above
    world('F3FFFF',.42); floor(mat('f','B9E0E0',0,.6))
    T=mat('tr','C4E6E6',0,.4); L,R=3.55,2.35; ln=stad(L,R,90); TL=ln.length
    from shapely.geometry import Polygon
    PG=Polygon(ln.coords); prism(PG.buffer(.62,resolution=48),.10,mat('rail','63AAAB',0,.35,coat=.3),.04,4); prism(PG.buffer(-.62,resolution=48),.19,mat('in','D8F1F1',0,.5),.05,5)
    M=[mat('a','FFFFFF',0,.35,coat=.3),mat('b','63AAAB',0,.3,coat=.4),mat('c','023E3D',0,.3,coat=.5),mat('d','A9DADA',0,.3,coat=.4)]; tape=[mat('t1','63AAAB',0,.35),mat('t2','DAF3F3',0,.35),mat('t3','8FE0E0',0,.35),mat('t4','023433',0,.35)]
    N=24; random.seed(8); pat=[0,1,2,0,3,1,0,2]
    for i in range(N):
        s=(i+.5)/N*TL; p=ln.interpolate(s); q=ln.interpolate((s+.02)%TL); a=math.atan2(q.y-p.y,q.x-p.x); k=pat[i%8]; w=[.76,.62,.8,.56][(i*3)%4]; l=[.62,.68,.56][(i*2)%3]; h=[.42,.58,.34,.5][(i*5)%4]
        b=prism(rbox(l,w,.05),h,M[k],.045,4,.0); t=prism(box(-.055,-w/2-.004,.055,w/2+.004),h+.008,tape[k],.012,2); 
        empty([b,t],X.Translation((p.x,p.y,.10))@X.Rotation(a,4,'Z'))
    area((-6,5,9),(0,0,0),2.4,760,'FFFFFF'); area((6,-6,8),(0,0,0),7,170,'E8FFFF')
    std(); cam((0,-7.6,15.2),(0,-.1,0),42)
if which=='r5':   # two phones, customer and rider
    world('000000',0); floor(mat('f','0B2C2C',.0,.42)); I='/home/claude/soul/assets/img/cs-rl-'
    for i,(im,x,y,rz,z) in enumerate(((D+'s-cust.png',-1.5,.0,-14,.0),(D+'s-rider.png',1.5,-.12,-14,.0))):
        W_,H_=2.02,4.32; r=.33; body=prism(rbox(W_,H_,r),.23,mat('ti','8A9494',1,.28),.055,6); gl=prism(rbox(W_-.05,H_-.05,r-.02),.02,mat('gl','020404',0,.06),.008,2,.222); sn=plane(W_-.15,H_-.15,scr(im,1.0),r-.07); sn.location=(0,0,.2445); isl=prism(rbox(.52,.15,.074),.002,mat('is','000000',0,.2),.0005,1,.2455); isl.location=(0,H_/2-.23,0)
        b1=prism(box(-.02,-.3,.02,.3),.09,mat('bt','8A9494',1,.3),.015,3,.07); b1.location=(W_/2+.004,.75,0)
        empty([body,gl,sn,isl,b1],X.Translation((x,y,.62+i*.0))@X.Rotation(math.radians(rz),4,'Z')@X.Rotation(math.radians(-7),4,'Y')@X.Rotation(math.radians(6),4,'X'))
    area((-7,5,5),(0,0,.4),3,900,'8FD8D8',1.2); area((7,4,4),(0,0,.4),3,700,'DAF3F3',1.0); area((-2,-8,6),(0,0,0),3,160,'63AAAB')
    std(); cam((-.1,-5.0,13.2),(-.1,-.05,.4),57)
if which=='n3':   # the sign on a sunlit wall
    world('9FC9B8',.16)
    wl=mat('w','27494A',0,.85); nt=wl.node_tree; n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=5; n1.inputs['Detail'].default_value=12; n1.inputs['Roughness'].default_value=.72; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.32; bp.inputs['Distance'].default_value=.05
    tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n1.inputs['Vector']); nt.links.new(n1.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
    floor(wl)
    gr=mat('g','73D199',0,.3,coat=.5,emit=.12); dk=mat('d','0E2224',.4,.34,coat=.4); pp=mat('p','F4F3EE',0,.35,coat=.2)
    q=2.5; cx=-3.55; m1=prism(box(-q/2,-q/2,q/2,q/2),.34,dk,.025,4); m1.location=(cx,0,.06); m2=prism(box(-.125*q/2.5*1.0,-q/2+.32*q,.125,q/2+.001),.12,gr,.015,3); m2.location=(cx,0,.40)
    f=bpy.data.fonts.load(D+'g500.ttf')
    for k,tx in enumerate(('NewCo','Solutions')):
        c=bpy.data.curves.new('t','FONT'); c.body=tx; c.font=f; c.size=1.68; c.extrude=.10; c.bevel_depth=.008; c.bevel_resolution=2; c.space_character=.95; o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); o.location=(cx+q/2+.55,.17-k*1.36,.20); c.materials.append(pp)
    for i in [int(k) for k in (sys.argv[5] if len(sys.argv)>5 else '03')]:   # slats that throw the light
        o=prism(box(-16,-.95,16,.95),.03,mat('sl','000000',0,.9),.002,1); o.location=(-9.5,1.0+i*3.7,7.5); o.rotation_euler=(0,0,math.radians(-24)); o.visible_camera=False
    l=bpy.data.lights.new('sun','SUN'); l.energy=5.2; l.color=hx('FFF3DC')[:3]; l.angle=math.radians(.55); o=bpy.data.objects.new('sun',l); o.rotation_euler=(Vector((0,0,0))-Vector((-9.5,7,7.5))).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    std(); cam((-.5,-2.4,13.9),(-.5,-.08,0),44)
if which=='n5':   # laptop, dark studio
    world('000000',0); floor(mat('f','0D2022',0,.34)); al=mat('al','6E7C7C',1,.30); kb=mat('kb','0A0D0D',0,.45); W_,Dp=6.4,4.35
    base=prism(rbox(W_,Dp,.2),.16,al,.04,5); well=prism(rbox(5.6,1.9,.06),.004,mat('wl','121818',.6,.5),.001,1,.158); well.location=(0,.72,0); K=[base,well]
    rows=[(14,.27)]+[(14,.33),(14,.33),(13,.33),(12,.33)]; y=1.56
    for n,h in rows:
        cw=5.5/n
        for i in range(n): k=prism(rbox(cw-.055,h-.045,.03),.028,kb,.008,2,.162); k.location=(-2.75+cw*(i+.5),y-h/2,0); K.append(k)
        y-=h
    xs=-2.75
    for w in(.4,.4,.4,.5,2.05,.5,.4,.42,.43): k=prism(rbox(w-.055,.285,.03),.028,kb,.008,2,.162); k.location=(xs+w/2,y-.165,0); K.append(k); xs+=w
    tp=prism(rbox(2.5,1.45,.07),.003,mat('tp','7C8989',1,.24),.001,1,.1595); tp.location=(0,-1.25,0); K.append(tp)
    empty(K,X.Identity(4))
    Lh=4.2; lid=prism(rbox(W_,Lh,.2),.09,al,.03,5); bz=prism(rbox(W_-.06,Lh-.06,.18),.012,mat('bz','020303',0,.12),.004,2,.084); sn=plane(W_-.3,(W_-.3)*.625,scr(D+'nc-home.png',1.0),.05); sn.location=(0,.04,.0975)
    empty([lid,bz,sn],X.Translation((0,Dp/2-.03,.15))@X.Rotation(math.radians(70),4,'X')@X.Translation((0,Lh/2,-.05)))
    area((-8,2,5),(0,0,1),3,900,'9FE8C0',1.5); area((9,4,5),(0,1,2),3,120,'73D199',1.2); area((0,8,6),(0,1,2),6,300,'E3EFE5',1); area((-3,-7,6),(0,-1,0),3,330,'BFE9CF')
    std(); cam((-4.6,-13.2,5.6),(-.3,.7,1.72),48)
sc.render.filepath=f'{D}v2-{which}{"" if W>1500 else "-t"}.png'; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
