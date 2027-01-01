exec(open('sc.py').read().split("if which=='a':")[0])
from mathutils import Matrix
def boxr(w,h,d,loc,m,bev=.1,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=(w,h,d); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=8; [setattr(p,'use_smooth',True) for p in o.data.polygons]; n=o.modifiers.new('n','WEIGHTED_NORMAL')
    o.data.materials.append(m)
    if rot: o.rotation_euler=rot
    return o
def rod(a,b,r,m):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=r,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(m); return o
def camY(loc,tgt,lens):
    f=(Vector(tgt)-Vector(loc)).normalized(); r=f.cross(Vector((0,1,0))).normalized(); u=r.cross(f); c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; o.matrix_world=Matrix.Translation(loc)@Matrix((r,u,-f)).transposed().to_4x4()
if which=='light':
    world('E6FFB8',.36); G=mat('g','A9DF52',rough=.9); FL=mat('fl','A2D84C',rough=.7); fy=-4.75
    plane(70,0,G); bpy.ops.mesh.primitive_plane_add(size=70,location=(0,fy,35),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(FL)
    boxr(60,.5,.12,(0,fy+.25,.06),G,.02)
    d=Vector((-7,5.2,9)); sun(d,3.3,.009,'FFF6DC'); zf=16; F=mat('f','000000'); Sh=Matrix(((1,.0,0,0),(-.17,1,0,0),(0,0,1,0),(0,0,0,1)))
    T=Matrix.Translation(d*(zf/d.z))@Matrix.Translation((-.35,1.35,0))@Sh
    def hide(o,x,y):
        bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        if o.type!='MESH': bpy.ops.object.convert(target='MESH'); o=bpy.context.object
        k=o.scale.copy(); o.data.transform(T@Matrix.Translation((x,y,0))@Matrix.Diagonal((*k,1))); o.matrix_world=Matrix.Identity(4); o.visible_camera=o.visible_diffuse=o.visible_glossy=False
    def bar(x,y,w,h): bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(w,h,1); o.data.materials.append(F); hide(o,x,y)
    A,B=3.75,4.35
    bar(-60-A,0,120,300); bar(60+A,0,120,300); bar(0,75+B,2*A+.4,150); bar(0,-75-B,2*A+.4,150); bar(0,0,.3,2*B); bar(0,0,2*A,.3)
    for ch,x,y in(('2',-A/2-.08,B/2+.08),('0',A/2+.08,B/2+.08),('2',-A/2-.08,-B/2-.08),('7',A/2+.08,-B/2-.08)):
        o=digit(ch,2.55,3.1,0,0,.0001,F,bev=0); bpy.context.view_layer.update(); lx,ly=o.location.x,o.location.y; o.location=(0,0,0); hide(o,x+lx,y+ly)
    # a plain stool, the same green as the room
    sx,sz=3.6,1.5; boxr(1.75,.16,1.75,(sx,fy+2.05,sz),G,.05)
    for a in(-1,1):
        for b in(-1,1): rod((sx+a*.66,fy+2,sz+b*.66),(sx+a*.82,fy,sz+b*.82),.065,G)
    for a in(-1,1): rod((sx+a*.76,fy+.75,sz-.76),(sx+a*.76,fy+.75,sz+.76),.045,G); rod((sx-.74,fy+1.0,sz+a*.74),(sx+.74,fy+1.0,sz+a*.74),.045,G)
    camY((0,.9,36),(0,-.35,0),92)
if which=='switch':
    world('FFFFFF',.42); G=mat('g','AEE556',rough=.85); Wh=mat('w','F4F3EC',rough=.32,coat=.25); K=mat('k','0B0B08',rough=.5); GR=mat('gr','B9B7AC',rough=.6); DK=mat('d','1B1B17',rough=.8)
    plane(70,0,G); y0=1.0; boxr(8.3,8.3,.5,(0,y0,.22),Wh,.2); boxr(4.75,6.55,.1,(0,y0,.45),DK,.04)
    a=math.radians(7.5); r=boxr(4.6,6.4,1.0,(0,y0,.42),Wh,.13,(-a,0,0)) # top out, 27 end in
    R=Matrix.Translation((0,y0,.42))@Matrix.Rotation(-a,4,'X')
    for s,y,m in(('26',1.6,GR),('27',-1.6,K)):
        o=digit(s,2.9,1.55,0,0,.02,m,bev=0); bpy.context.view_layer.update(); l=o.location.copy(); o.location=(0,0,0); o.matrix_world=R@Matrix.Translation((l.x,y+l.y,.505))
    LT=mat('lt','8CF02A',emit=1.6); boxr(.95,.17,.12,(0,y0-3.72,.49),LT,.05)
    sun((-6,7.5,8),2.0,.05); area((8,-3,10),(0,0,0),7,60,'FFFFFF')
    camY((2.6,-7.5,32),(0,-.15,.2),90)
if which=='crane':
    BG=mat('bg','ECEBE6',rough=.9); K=mat('k','0E0E0B',rough=.5); L=mat('l','A8E83E',rough=.42,coat=.25); GY=mat('gy','C9C5B9',rough=.8); DK=mat('dk','1A1A16',rough=.5); ST=mat('st','55554C',rough=.4,metal=.6)
    world('FFFDF5',.55)
    # z is up here: floor, and a back wall far away in the same colour
    me=bpy.data.meshes.new('cy'); bm=bmesh.new(); pr=[(-60,0),(16,0)]+[(16+14*math.sin(t*math.pi/40),14-14*math.cos(t*math.pi/40)) for t in range(1,21)]+[(30,90)]; vs=[[bm.verts.new((x,y,z)) for x in(-120,120)] for y,z in pr]
    for p,q in zip(vs,vs[1:]): bm.faces.new((p[0],p[1],q[1],q[0])).smooth=True
    bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('cy',me); sc.collection.objects.link(o); me.materials.append(BG)
    def stand(ch,w,h,cx,z0,m,yy=0,rot=0):
        o=digit(ch,w,h,0,h/2,1.0,m,bev=.05); bpy.context.view_layer.update(); l=o.location.copy(); o.location=(0,0,0); o.matrix_world=Matrix.Translation((cx,yy+.5,z0))@Matrix.Rotation(rot,4,'Y')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation((l.x,l.y,l.z)); return o
    hh=2.55; ws=2.62
    for ch,x in(('2',-4.2),('0',-1.32),('2',1.5)): stand(ch,ws,hh,x,.06,K)
    boxr(11.3,2.2,.12,(.1,0,.0),GY,.03)
    # marks on the slab where the 7 goes
    for a,b,w,h in((2.95,-.62,.62,.09),(2.95,-.62,.09,.5),(5.2,-.62,.62,.09),(5.42,-.62,.09,.5),(2.95,.62,.62,.09),(2.95,.42,.09,.5),(5.2,.62,.62,.09),(5.42,.42,.09,.5)): boxr(w,h,.02,(a+.05,b,.07),L,0)
    hk=(4.3,0,6.75); stand('7',2.35,hh,4.3,3.35,L,rot=math.radians(-3))
    # crane
    mxx,my,s,top=-2.9,3.4,.42,10.6
    def lattice(a,b,s,ax,n,m,r=.045,tri=False):
        a,b=Vector(a),Vector(b); u=[Vector(v) for v in ax]; cs=[u[0]*i*s+u[1]*j*s for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
        for c in cs: rod(a+c,b+c,r*1.35,m)
        for k in range(n):
            p,q=a.lerp(b,k/n),a.lerp(b,(k+1)/n)
            for e in range(4): c,dv=cs[e],cs[(e+1)%4]; rod(p+c,q+dv,r*.7,m) if k%2 else rod(p+dv,q+c,r*.7,m); rod(q+c,q+dv,r*.7,m)
    lattice((mxx,my,0),(mxx,my,top),s,((1,0,0),(0,1,0)),13,L); boxr(1.9,1.9,.45,(mxx,my,.2),GY,.05)
    dr=Vector((hk[0]-mxx,hk[1]-my,0)); ln=dr.length; dr.normalize(); sd=Vector((-dr.y,dr.x,0)); T0=Vector((mxx,my,top+.35))
    lattice(T0-dr*3.0,T0+dr*(ln+1.9),.3,(sd,(0,0,1)),20,L,.035)
    pk=T0+Vector((0,0,1.9)); [rod(T0+dr*a*.35+sd*b*.3,pk,.05,L) for a in(-1,1) for b in(-1,1)]; rod(pk,T0+dr*(ln*.72)+Vector((0,0,.3)),.022,ST); rod(pk,T0-dr*2.7+Vector((0,0,.3)),.022,ST)
    cw=boxr(1.0,.8,1.15,T0-dr*2.55-Vector((0,0,.65)),DK,.05); cw.rotation_euler[2]=math.atan2(dr.y,dr.x)
    cb=boxr(.8,.75,.95,T0+dr*.55-sd*.72-Vector((0,0,.55)),Wh if 0 else mat('cab','F6F5EF',rough=.3),.08); cb.rotation_euler[2]=math.atan2(dr.y,dr.x)
    tr=T0+dr*ln-Vector((0,0,.42)); tb=boxr(.6,.5,.2,tr,DK,.04); 
    for e in(-.07,.07): rod(tr+Vector((e,0,0)),(hk[0]+e,0,hk[2]+.25),.016,ST)
    boxr(.3,.24,.42,(hk[0],0,hk[2]+.1),DK,.05)
    for e in(-.85,.85): rod((hk[0],0,hk[2]-.05),(hk[0]+e,0,5.86-(.04 if e>0 else -.04)),.018,ST)
    sun((-6,-7,9),1.8,.03,'FFFAF0')
    cam((3.2,-35,8.6),(.35,.4,4.75),76)
sc.render.filepath=f'/home/claude/ny/{which}.png'; bpy.ops.render.render(write_still=True)
