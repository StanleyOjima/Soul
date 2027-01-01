import sys,json,math,random
src=open('/home/claude/cs/bb/scn.py').read(); src=src[:src.index("def cam(")]+src[src.index("def cam("):].split("\n\n")[0].split("\nif ")[0]
exec(src.replace("from shapely.geometry import LineString",""))
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
M=[tuple(c) for c in json.load(open('mark.json'))]; mx=min(c for c,r in M); Mx=max(c for c,r in M)+1; MY=max(r for c,r in M)+1
def world(col,s):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=hx(col); b.inputs[1].default_value=s
def sun(rot,e,ang,col='FFF6E0'):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=ang; l.color=hx(col)[:3]; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(Vector((0,0,0))-Vector(rot)).to_track_quat('-Z','Y').to_euler()
def plane(s,z,m):
    bpy.ops.mesh.primitive_plane_add(size=s,location=(0,0,z)); o=bpy.context.object; o.data.materials.append(m); return o
def boxes(cells,s,h,m,bev=0,z0=0):   # cells: (x,y,height)
    me=bpy.data.meshes.new('b'); bm=bmesh.new()
    for x,y,hh in cells:
        r=bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(s,s,hh),verts=r['verts']); bmesh.ops.translate(bm,vec=(x,y,z0+hh/2),verts=r['verts'])
    bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); me.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def digit(ch,w,h,cx,cy,d,m,f='syne700.ttf',bev=.05):
    c=bpy.data.curves.new('t','FONT'); c.body=ch; c.font=bpy.data.fonts.load(f'/home/claude/ny/{f}'); c.size=10; c.resolution_u=24
    o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); bpy.context.view_layer.update(); bb=[Vector(v) for v in o.bound_box]; x0,x1=min(v.x for v in bb),max(v.x for v in bb); y0,y1=min(v.y for v in bb),max(v.y for v in bb)
    k=min(w/(x1-x0),h/(y1-y0)); c.size=10*k; c.extrude=d/2; c.bevel_depth=bev; c.bevel_resolution=4; c.offset=-bev; o.location=(cx-(x0+x1)/2*k,cy-(y0+y1)/2*k,d/2+.001); c.materials.append(m); return o
if which=='a':
    world('F2FFDC',.42); G=mat('g','ABE255',rough=.85); K=mat('k','0B0B08',rough=.55); L=mat('l','F1F1E8',rough=.6)
    plane(60,0,G); D=1.0
    for ch,x,y in(('2',-2.35,3.55),('2',-2.35,-1.15),('7',2.35,-1.15)): digit(ch,4.15,4.1,x,y,D,K)
    k=4.1/22; boxes([(2.35+(c-(mx+Mx)/2+.5)*k,3.55-(r-MY/2+.5)*k,D+.25) for c,r in M],k*1.002,0,L)
    # window: sun through a frame that sits off camera
    d=Vector((-6.5,7.5,10.5)); sun(d,2.75,.02); F=mat('f','000000'); zf=12; off=d*(zf/d.z); u=1
    def bar(x,y,w,h,rot=0):
        bpy.ops.mesh.primitive_plane_add(size=1,location=(off.x+x,off.y+y,zf)); o=bpy.context.object; o.scale=(w,h,1); o.rotation_euler=(0,0,rot); o.data.materials.append(F); o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False
    import mathutils
    R=math.radians(-24)
    def rb(x,y,w,h): p=mathutils.Matrix.Rotation(R,2)@Vector((x,y)); bar(p.x+.3,p.y+.9,w,h,R)
    rb(-25-4.9,0,50,80); rb(25+4.9,0,50,80); rb(0,40+7.6,80,80); rb(0,-40-7.6,80,80)
    for x in(-1.63,1.63): rb(x,0,.22,20)
    for y in(-2.6,2.6): rb(0,y,12,.22)
    cam((0,-.35,34),(0,-.35,0),88); 
if which=='b':
    from PIL import Image,ImageDraw,ImageFont
    world('0A0D08',.4); K=mat('k','14160F',rough=.5); K2=mat('k2','E9EADF',rough=.5); L=mat('l','B5EB5B',rough=.45); L.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hx('B5EB5B'); L.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.16
    N=2; W_,H_=46,58; im=Image.new('L',(W_*8,H_*8),0); dr=ImageDraw.Draw(im); lab=im.copy()
    def put(ch,x,y,w,h):
        f=ImageFont.truetype('syne800.ttf' if 0 else 'syne700.ttf',400); b=f.getbbox(ch); t=Image.new('L',(b[2]-b[0],b[3]-b[1]),0); ImageDraw.Draw(t).text((-b[0],-b[1]),ch,font=f,fill=255); t=t.resize((w*8,h*8)); a=Image.new('L',im.size,0); a.paste(t,(x*8,y*8)); return a.resize((W_,H_),Image.BOX)
    P={}
    for i,(ch,x,y) in enumerate((('2',7,9),('0',24,9),('2',7,31),('7',24,31))):
        a=put(ch,x,y,15,16)
        for r in range(H_):
            for c in range(W_):
                if a.getpixel((c,r))>127: P[(c,r)]=i
    s=.3; random.seed(27); A,B,C=[],[],[]
    for r in range(-14,H_+16):
        for c in range(-14,W_+14):
            x,y=(c-W_/2+.5)*s,-(r-H_/2+.5)*s; k=P.get((c,r))
            if k is None: A.append((x,y,.35+random.random()*.12))
            elif k<3: B.append((x,y,1.0+random.random()*.05))
            else: C.append((x,y,2.1+random.random()*.05))
    boxes(A,s*.93,0,K,.02); boxes(B,s*.93,0,K2,.02); boxes(C,s*.93,0,L,.02); plane(80,0,K)
    area((-9,8,9),(0,0,0),8,1300,'F6FFE8'); area((9,5,5),(2,-1,1),4,500,'FFFFFF'); area((2,-14,7),(1,-2,1),6,260,'B5EB5B')
    cam((2.9,-13.5,28),(-.15,-.35,.4),66)
sc.render.filepath=f'/home/claude/ny/{which}.png'; bpy.ops.render.render(write_still=True)
