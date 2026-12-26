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
def caps(a,b,r1,r2,mt,sy=1.0):
    bm=bmesh.new()
    for c,r in((a,r1),(b,r2)):
        t=bmesh.new(); bmesh.ops.create_uvsphere(t,u_segments=24,v_segments=14,radius=r)
        for v in t.verts: bm.verts.new((c[0]+v.co.x,c[1]+v.co.y*sy,c[2]+v.co.z))
        t.free()
    r=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    for f in bm.faces: f.smooth=True
    me=bpy.data.meshes.new('k'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('k',me); sc.collection.objects.link(o); o.data.materials.append(mt); return o
def torus(c,R,r,mt):
    bpy.ops.mesh.primitive_torus_add(location=c,rotation=(math.pi/2,0,0),major_radius=R,minor_radius=r,major_segments=48,minor_segments=16); o=bpy.context.object; o.data.materials.append(mt); bpy.ops.object.shade_smooth(); return o
def cube(c,sz,mt,bev=.02):
    o=prism(box(-sz[0]/2,-sz[1]/2,sz[0]/2,sz[1]/2),sz[2],mt,bev,4); o.location=(c[0],c[1],c[2]-sz[2]/2); return o
def bike(M):   # stylised electric delivery bike and rider, facing +x
    J=mat('jk','1F8586',0,.5); D_=mat('dk','0B2526',.2,.35,coat=.4); T_=mat('ty','060B0B',0,.6); IC=mat('ic','F0FCFC',0,.35,coat=.4,emit=.12); BD=mat('bd','63C7C7',.1,.25,coat=.8); VS=mat('vs','02090A',.3,.06,coat=1); HL=mat('hl','F4FFFF',0,.2,emit=9); TL=mat('tl','FF5A3C',0,.3,emit=3); MT=mat('mt','9FB4B4',1,.3); PN=mat('pn','0F3536',0,.6)
    K=[]; a=K.append
    for x in(-.36,.38): a(torus((x,0,.17),.128,.042,T_)); a(torus((x,0,.17),.085,.012,MT)); a(caps((x,-.03,.17),(x,.03,.17),.035,.035,MT))
    for y in(-.05,.05): a(caps((.38,y,.17),(.25,y,.50),.018,.02,MT)); a(caps((-.36,y,.17),(-.08,y,.24),.022,.026,D_))
    a(caps((-.12,0,.27),(.10,0,.27),.085,.09,D_)); a(caps((-.02,0,.40),(.20,0,.43),.075,.085,BD)); a(caps((.20,0,.43),(.28,0,.40),.075,.05,BD)); a(caps((.33,0,.33),(.43,0,.31),.05,.03,BD)); a(caps((-.34,0,.42),(-.04,0,.41),.05,.065,T_)); a(caps((-.44,0,.40),(-.30,0,.37),.03,.055,BD))
    a(caps((.24,-.17,.54),(.24,.17,.54),.018,.018,D_)); a(caps((.315,0,.46),(.335,0,.46),.05,.047,HL)); a(caps((-.47,-.03,.41),(-.47,.03,.41),.016,.016,TL))
    for y in(-.17,.17): a(caps((.23,y,.55),(.22,y*1.12,.65),.008,.008,D_)); a(caps((.22,y*1.2,.66),(.225,y*1.02,.66),.026,.026,D_))
    a(cube((-.36,0,.64),(.32,.36,.34),IC,.035)); a(cube((-.36,0,.655),(.326,.366,.085),BD,.006)); a(cube((-.36,0,.462),(.24,.2,.03),D_,.006))
    a(caps((-.10,0,.50),(-.05,0,.60),.105,.108,J)); a(caps((-.05,0,.60),(.01,0,.78),.108,.115,J,1.18)); from shapely import affinity; from shapely.geometry import Point as PT; q_=prism(affinity.scale(PT(0,0).buffer(1,resolution=24),.118,.139),.04,IC,.008,2); q_.location=(-.028,0,.655); q_.rotation_euler=(0,math.radians(18),0); a(q_)
    for y in(-1,1):
        a(caps((.0,y*.135,.79),(.09,y*.19,.64),.056,.048,J)); a(caps((.09,y*.19,.64),(.225,y*.15,.56),.046,.036,J)); a(caps((.047,y*.163,.713),(.054,y*.167,.702),.056,.056,IC)); a(caps((.215,y*.15,.565),(.25,y*.145,.55),.042,.036,T_))
        a(caps((-.08,y*.075,.47),(.13,y*.125,.43),.075,.062,PN)); a(caps((.13,y*.125,.43),(.05,y*.125,.20),.058,.042,PN)); a(caps((.03,y*.125,.165),(.12,y*.125,.155),.04,.032,T_))
    a(caps((.03,0,.90),(.03,0,.92),.06,.06,D_)); a(caps((.04,0,1.0),(.065,0,.965),.128,.105,BD)); a(caps((.10,0,1.0),(.115,0,.985),.094,.085,VS,1.12)); a(caps((.036,0,1.004),(.044,0,1.004),.1315,.1315,IC,.2))
    return empty(K,M)
if which=='r2':   # night city, one lit route, the baton a few streets from the door
    world('0E3A3B',.30); random.seed(int(sys.argv[5]) if len(sys.argv)>5 else 4); floor(mat('f','0C3334',0,.38))
    A=mat('a','0F4142',.1,.42,coat=.25); B=mat('b','14504F',.1,.42,coat=.25); C=mat('c','0A3536',.2,.36,coat=.3); win=mat('w','F2C98A',0,.4,emit=1.5); wi2=mat('w2','BFF0F0',0,.4,emit=.9)
    P=2.3; st=.56
    pts=[(-11.5,6.9),(-4.6,6.9),(-4.6,2.3),(0,2.3),(0,0),(4.6,0),(4.6,-2.3),(6.0,-2.3)]   # along the street centres (multiples of P)
    line=LineString(pts); rl=line.buffer(.30,join_style=1).buffer(-.30,join_style=1)
    ln=line; dest=(6.9-P/2,-2.3+P/2)
    from shapely.geometry import Point
    for i in range(-9,9):
        for j in range(-5,9):
            x0,y0=i*P+st/2,j*P+st/2; w=P-st
            prism(box(x0,y0,x0+w,y0+w).buffer(-.08).buffer(.08),.035,C,.01,1)
            cut=random.choice((.42,.5,.58)); two=random.random()<.75; near=LineString(pts).distance(Point(x0+w/2,y0+w))<.75 or False
            cells=[(0,0,cut,cut),(cut,0,1,cut),(0,cut,cut,1),(cut,cut,1,1)] if two else [(0,0,1,cut),(0,cut,1,1)]
            for a,b,c,d in cells:
                if random.random()<.08: continue
                h=random.choice((.25,.35,.5,.7,.95,1.3))
                # keep the street in front of the route open
                q=box(x0+a*w,y0+b*w,x0+c*w,y0+d*w); 
                near=line.distance(q)
                if near<.7: h=min(h,.30 if line.distance(q.centroid)<.75 else .42)
                if near<.5 and line.distance(Point(q.centroid.x,q.bounds[3]))<line.distance(Point(q.centroid.x,q.bounds[1])): h=random.choice((.12,.16,.2))
                if x0+a*w>2.2 and x0<8 and -5.2<y0<-2.2: h=min(h,random.choice((.14,.2,.26)))
                if y0>9: h*=1.6
                g=.045; bx=box(x0+a*w+g,y0+b*w+g,x0+c*w-g,y0+d*w-g)
                if bx.distance(Point(5.85,-1.35))<.1: continue
                o=prism(bx,h,random.choice((A,A,B,C)),.025,3,.03)
                # a few lit windows on the street side
                X0,Y0,X1,Y1=bx.bounds
                if h>.3:
                    for r in range(int(h/.2)):
                        for k in range(int((X1-X0)/.17)):
                            if random.random()<.17:
                                cxw=X0+.11+k*.17; zz=.14+r*.2
                                if cxw<X1-.06 and zz<h-.06: 
                                    v=prism(box(cxw-.035,Y0-.006,cxw+.035,Y0+.02),.075,win if random.random()<.7 else wi2,.002,1,zz)
    # the route: travelled part bright, what is left as dots
    T=line.length; at=T-3.55; smooth=line.buffer(.7,join_style=1)
    def rnd(l):   # round the corners
        out=[]; c=list(l.coords)
        out.append(c[0])
        for a,b,d in zip(c,c[1:],c[2:]):
            va=Vector((a[0]-b[0],a[1]-b[1])).normalized()*.42; vd=Vector((d[0]-b[0],d[1]-b[1])).normalized()*.42
            for t in range(13):
                t/=12; p=(1-t)**2*(Vector(b)+va)+2*t*(1-t)*Vector(b)+t*t*(Vector(b)+vd); out.append((p.x,p.y))
        out.append(c[-1]); return LineString(out)
    R=rnd(line); T=R.length; at=T-5.0
    prism(substring(R,0,at).buffer(.062,resolution=8),.05,mat('ro','5FD6D6',0,.3,emit=2.6),.01,2,.05)
    s=at+1.3
    while s<T-.1: p=R.interpolate(s); prism(p.buffer(.05,resolution=12),.04,mat('dt','BFF0F0',0,.3,emit=1.2),.01,2,.05); s+=.24
    p=R.interpolate(at); BS=1.85; bike(X.Translation((p.x,p.y,.05))@X.Scale(BS,4))
    l=bpy.data.lights.new('hl','SPOT'); l.energy=95; l.color=hx('CFFFFF')[:3]; l.spot_size=math.radians(62); l.spot_blend=.8; l.shadow_soft_size=.05; o=bpy.data.objects.new('hl',l); o.location=(p.x+.46*BS,p.y,.05+.46*BS); o.rotation_euler=Vector((1,0,-.42)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    area((p.x+1.4,p.y-3,3.2),(p.x,p.y,.9),1.2,120,'E8FFFF'); area((p.x-1.6,p.y+1.2,3),(p.x,p.y,1),.8,75,'8FF0F0')
    # the door: one warm lit house
    hs=prism(box(5.35,-1.95,6.35,-.95),.62,mat('hs','DAF3F3',0,.35,coat=.3),.05,4,.03); prism(box(5.86,-1.97,6.14,-1.93),.40,mat('dr','FFC879',0,.4,emit=6),.004,1,.06); area((6.0,-2.35,.55),(6,-2.6,0),.4,16,'FFC879'); 
    area((-9,10,10),(0,0,0),6,900,'63AAAB'); area((10,4,8),(3,0,0),5,520,'3FA0A2'); area((3,-8,9),(3,-1,0),6,260,'BFEFF0')
    std(); [setattr(o,'visible_glossy',False) for o in sc.objects if o.type=='LIGHT']; cam((2.6,-11.0,10.2),(1.55,-.05,.1),48,3.6,14.4)
if which=='r6':   # one long baton, six lengths, seen flat from above
    world('0B2C2C',.5); floor(mat('f','063030',0,.95)); sc.objects[-1].data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.05; C6=['0C4243','115556','1E7374','3F9293','7CC4C5','E2F8F8']; w0,w1=2.62,14.7; h=3.7; x0=-7.35; y0=-1.15
    for i in range(6):
        w=h+(w1-h)*i/5 if False else 3.95+(w1-3.95)*i/5; r=h/2
        prism(LineString([(x0+r,y0),(x0+w-r,y0)]).buffer(r,resolution=64),.30,mat(f'c{i}',C6[i],.0,.34,coat=.45),.09,8,(5-i)*.30)
    area((9,5,7),(0,-1,0),4,1000,'FFFFFF'); area((-9,7,8),(-3,-1,0),5,480,'BFEFF0'); area((2,-9,6),(0,-1,0),6,160,'DAF3F3')
    std(); cam((0,0,20),(0,0,0),50); sc.camera.data.type='ORTHO'; sc.camera.data.ortho_scale=16; sc.camera.rotation_euler=(0,0,0)
if which=='rm':   # a folded paper map on a table, the route as a cord between pins
    import json
    rj=json.load(open(D+'route.json')); PW,PH=12.0,9.0; k=PW/rj['W']
    world('BFD8D8',.32); floor(mat('f','0A3A3A',0,.9),-.02); sc.objects[-1].data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.08
    def tri(t): t=t%2; return t if t<1 else 2-t
    def zz(x,y): return .05+.30*tri((x+PW/2)/3.0)**1.15+.16*tri((y+PH/2)/3.0+1)**1.15
    m=bpy.data.materials.new('pap'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'map.png'); nt.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.78; b.inputs['Specular IOR Level'].default_value=.25
    n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=2.2; n1.inputs['Detail'].default_value=8; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.12; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n1.inputs['Vector']); nt.links.new(n1.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    me=bpy.data.meshes.new('map'); bm=bmesh.new(); uv=bm.loops.layers.uv.new(); nx_,ny_=192,144; V=[[bm.verts.new((-PW/2+9*i/nx_,-1.5+6*j/ny_,zz(-PW/2+9*i/nx_,-1.5+6*j/ny_))) for i in range(nx_+1)] for j in range(ny_+1)]
    for j in range(ny_):
        for i in range(nx_):
            f=bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i])); f.smooth=True
            for l in f.loops: l[uv].uv=(l.vert.co.x/PW+.5,l.vert.co.y/PH+.5)
    bm.to_mesh(me); bm.free(); mp=bpy.data.objects.new('map',me); sc.collection.objects.link(mp); me.materials.append(m); so=mp.modifiers.new('s','SOLIDIFY'); so.thickness=.012
    R=LineString([((x-rj['W']/2)*k,-(y-rj['H']/2)*k) for x,y in rj['route']]).simplify(.02); T=R.length; at=T-1.55
    def cord(a,b,r,mt,lift):
        c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; n=max(8,int((b-a)/.05)); sp=c.splines.new('POLY'); sp.points.add(n)
        P_=[R.interpolate(a+(b-a)*i/n) for i in range(n+1)]
        for i in range(n+1):
            w=P_[max(0,i-2):i+3]; x=sum(p.x for p in w)/len(w) if 0<i<n else P_[i].x; y=sum(p.y for p in w)/len(w) if 0<i<n else P_[i].y; sp.points[i].co=(x,y,zz(x,y)+lift,1)
        o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); c.materials.append(mt); return o
    def pin(s,mt,h,r):
        p=R.interpolate(s); z=zz(p.x,p.y); return [caps((p.x,p.y,z-.02),(p.x+.10*h,p.y+.04*h,z+h),.016,.018,mat('st','C9D2D2',1,.2)),caps((p.x+.10*h,p.y+.04*h,z+h),(p.x+.102*h,p.y+.041*h,z+h+.01),r,r,mt)]
    TC=mat('tc','0E8583',0,.45,coat=.2); K=[mp,cord(0,at,.052,TC,.055),cord(at,T,.022,mat('wc','0B3B3B',0,.6),.03)]
    K+=pin(0,mat('p0','0A2A2B',0,.18,coat=1),.62,.15)+pin(at,mat('p1','2FC4BF',0,.16,coat=1),.95,.25)+pin(T,mat('p2','F4A64A',0,.18,coat=1),.62,.17)
    empty(K,X.Translation((2.05,-.35,0))@X.Rotation(math.radians(-11),4,'Z'))
    l=bpy.data.lights.new('sun','SUN'); l.energy=4.6; l.color=hx('FFF0D6')[:3]; l.angle=math.radians(1.6); o=bpy.data.objects.new('sun',l); o.rotation_euler=(Vector((0,0,0))-Vector((-7,5,6))).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    std(); fp=empty([],X.Identity(4)); p=X.Translation((2.05,-.35,0))@X.Rotation(math.radians(-11),4,'Z')@Vector((R.interpolate(at).x,R.interpolate(at).y,.7)); cl=Vector((.6,-9.8,8.2)); cam(cl,(.45,.25,.3),44,2.0,(p-cl).length*.985)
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
    for i,(im,x,y,rz,z) in enumerate(((D+(sys.argv[6] if len(sys.argv)>6 else 's-first')+'.png',-2.72,.06,-12,.0),(D+'s-two.png',0.0,.0,-12,.0),(D+(sys.argv[5] if len(sys.argv)>5 else 's-batt')+'.png',2.72,-.10,-12,.0))):
        W_,H_=2.02,4.32; r=.33; body=prism(rbox(W_,H_,r),.23,mat('ti','8A9494',1,.28),.055,6); gl=prism(rbox(W_-.05,H_-.05,r-.02),.02,mat('gl','020404',0,.06),.008,2,.222); sn=plane(W_-.15,H_-.15,scr(im,1.0),r-.07); sn.location=(0,0,.2445); isl=prism(rbox(.52,.15,.074),.002,mat('is','000000',0,.2),.0005,1,.2455); isl.location=(0,H_/2-.23,0)
        b1=prism(box(-.02,-.3,.02,.3),.09,mat('bt','8A9494',1,.3),.015,3,.07); b1.location=(W_/2+.004,.75,0)
        empty([body,gl,sn,isl,b1],X.Translation((x,y,.62+i*.0))@X.Rotation(math.radians(rz),4,'Z')@X.Rotation(math.radians(-7),4,'Y')@X.Rotation(math.radians(6),4,'X'))
    area((-7,5,5),(0,0,.4),3,900,'8FD8D8',1.2); area((7,4,4),(0,0,.4),3,700,'DAF3F3',1.0); area((-2,-8,6),(0,0,0),3,160,'63AAAB')
    std(); cam((-.05,-5.0,13.2),(-.05,-.02,.4),56)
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
    Lh=4.2; lid=prism(rbox(W_,Lh,.2),.09,al,.03,5); bz=prism(rbox(W_-.06,Lh-.06,.18),.012,mat('bz','020303',0,.12),.004,2,.084); sn=plane(W_-.3,(W_-.3)*.625,scr(D+'nc-supply.png',.92),.05); sn.location=(0,.04,.0975)
    empty([lid,bz,sn],X.Translation((0,Dp/2-.03,.15))@X.Rotation(math.radians(70),4,'X')@X.Translation((0,Lh/2,-.05)))
    area((-8,2,5),(0,0,1),3,900,'9FE8C0',1.5); area((9,4,5),(0,1,2),3,120,'73D199',1.2); area((0,8,6),(0,1,2),6,300,'E3EFE5',1); area((-3,-7,6),(0,-1,0),3,330,'BFE9CF')
    std(); cam((-4.6,-13.2,5.6),(-.3,.7,1.72),48)
sc.render.filepath=f'{D}v2-{which}{"" if W>1500 else "-t"}.png'; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
