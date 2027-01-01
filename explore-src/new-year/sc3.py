exec(open('sc2.py').read().split("def camY(")[0])
import numpy as np
from PIL import Image,ImageDraw,ImageFont
def mesh(name,vs,fs,m,col=True):
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.materials.append(m); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def multi(bs,m,bev=0):   # many boxes in one mesh: (cx,cy,cz,w,d,h)
    v,f=[],[]
    for x,y,z,w,d,h in bs:
        n=len(v); v+=[(x+a*w/2,y+b*d/2,z+c*h/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; f+=[tuple(n+i for i in q) for q in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    o=mesh('m',v,f,m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
if which=='tower':
    rng=random.Random(4)
    G={'2':'.###.|#...#|....#|...#.|..#..|.#...|#####','0':'.###.|#...#|#...#|#...#|#...#|#...#|.###.','7':'#####|....#|...#.|...#.|..#..|..#..|..#..'}
    nc,nr=19,30; cw,ch=1.0,1.12; lit=set()
    for t,c0,r0 in(('2',4,5),('0',10,5),('2',4,13),('7',10,13)):
        for r,l in enumerate(G[t].split('|')):
            for c,x in enumerate(l):
                if x=='#': lit.add((c0+c,r0+r))
    world('4A6A66',.34); wn=sc.world.node_tree; tc=wn.nodes.new('ShaderNodeTexCoord'); sp=wn.nodes.new('ShaderNodeSeparateXYZ'); rp=wn.nodes.new('ShaderNodeValToRGB'); wn.links.new(tc.outputs['Generated'],sp.inputs[0]); wn.links.new(sp.outputs[2],rp.inputs[0]); e_=rp.color_ramp.elements; e_[0].position=0; e_[0].color=hx('B98A5A'); e_[1].position=.75; e_[1].color=hx('24443F'); z_=rp.color_ramp.elements.new(.16); z_.color=hx('8FA79A'); z2=rp.color_ramp.elements.new(.36); z2.color=hx('4B706A'); wn.links.new(rp.outputs[0],wn.nodes['Background'].inputs[0]); wn.nodes['Background'].inputs[1].default_value=.42; WALL=mat('w','6E7A70',rough=.92); SL=mat('sl','87928A',rough=.85); FR=mat('fr','15170F',rough=.4); IN=mat('in','E6F8C2',rough=.9); GLS=mat('gls','18231F',rough=.04,coat=1); CE=mat('ce','C6F277',emit=3.9); CU=mat('cu','DDF3B4',rough=.9); AC=mat('ac','C9CEC6',rough=.6); PE=mat('pe','10140C',rough=.9); RAIL=mat('ra','22271F',rough=.5); PL=mat('pl','2F5A1E',rough=.8)
    ow,oh,dp=.70,.74,.26; W=lambda c:(c-(nc-1)/2)*cw; Z=lambda r:-(r)*ch
    wall,slab,fr,room,ceil,cur,ac,rail,pl,gl,pe,curtd=[[] for _ in range(12)]
    for c in range(-1,nc+2): wall.append((W(c)-cw/2,.15,Z(nr/2),cw-ow,.5,(nr+4)*ch))
    for r in range(-1,nr+2): wall.append((0,.16,Z(r)+ch/2,(nc+2)*cw,.46,ch-oh)); slab.append((0,-.13,Z(r)+ch/2-.17,(nc+2)*cw,.16,.055))
    for r in range(nr):
        for c in range(nc):
            x,z=W(c),Z(r); y=.36
            fr+=[(x,y,z+oh/2-.015,ow,.05,.03),(x,y,z-oh/2+.015,ow,.05,.03),(x-ow/2+.015,y,z,.03,.05,oh),(x+ow/2-.015,y,z,.03,.05,oh),(x+(0 if rng.random()<.6 else .11),y,z,.022,.04,oh)]
            if (c,r) in lit:
                D=1.5; room+=[(x,y+D,z,cw,.04,ch),(x,y+D/2,z-ch/2+.03,cw,D,.05),(x-cw/2,y+D/2,z,.04,D,ch),(x+cw/2,y+D/2,z,.04,D,ch),(x,y+D/2,z+ch/2,cw,D,.05)]; ceil.append((x,y+.75,z+ch/2-.05,.62,.9,.03))
                k=rng.random()
                if k<.42: cur.append((x-ow/2+.08,y+.1,z,.17,.02,oh)); 
                if k<.2 or .42<k<.62: cur.append((x+ow/2-.08,y+.1,z,.17,.02,oh))
                if False: pl.append((x+rng.uniform(-.2,.2),y+.25,z-oh/2+.12))
            else:
                gl.append((x,y+.03,z,ow,.02,oh)); tilt=1
                if rng.random()<.45: curtd.append((x+rng.choice((-1,1))*.16,y+.0,z+rng.choice((0,.1)),rng.uniform(.25,.5),.012,oh*rng.uniform(.6,1)))
            if rng.random()<.17: ac.append((x+rng.choice((-1,1))*.18,-.26,z-oh/2-.16,.30,.24,.21))
            if rng.random()<.16:
                rail.append((x,-.32,z-oh/2+.24,ow+.1,.02,.025)); rail.append((x,-.32,z-oh/2+.0,ow+.1,.02,.02)); slab.append((x,-.18,z-oh/2-.04,ow+.14,.36,.05)); rail+=[(x+i*.09-.36,-.32,z-oh/2+.11,.012,.012,.26) for i in range(9)]
    for (x_,y_,z_,a_,b_,c_) in gl: q=boxr(a_,.012,c_,(x_,y_,z_),GLS,0,(rng.uniform(-.035,.05),0,rng.uniform(-.05,.05)))
    gl=[(0,9,0,.01,.01,.01)]
    for a,m,b in((wall,WALL,.008),(slab,SL,.01),(fr,FR,0),(room,IN,0),(ceil,CE,0),(cur,CU,0),(gl,GLS,0),(curtd,mat('cd','39443C',rough=.95),0),(ac,AC,.02),(rail,RAIL,0)): multi(a,m,b)
    for x,y,z,*_ in ac: 
        bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.078,depth=.02,location=(x-.04,y-.125,z),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(RAIL)
    for x,y,z in pl:
        for k in range(7): a=k*.9; rod((x,y,z-.1),(x+.13*math.cos(a),y+.08*math.sin(a),z+.12+.05*(k%3)),.014,PL)
        multi([(x,y,z-.1,.12,.12,.1)],PE)
    # two people at the lit windows
    def person(c,r,dx,up):
        x,z=W(c)+dx,Z(r); y=.62; bpy.ops.mesh.primitive_uv_sphere_add(radius=.075,location=(x,y,z+.08)); bpy.context.object.data.materials.append(PE)
        o=boxr(.24,.14,.5,(x,y,z-.26),PE,.06); rod((x-.1,y,z-.06),(x-.14,y,z-.32),.032,PE)
        if up: rod((x+.1,y,z-.06),(x+.2,y-.02,z+.02),.03,PE); rod((x+.2,y-.02,z+.02),(x+.17,y-.03,z+.2),.027,PE)
        else: rod((x+.1,y,z-.06),(x+.14,y,z-.32),.032,PE)
    person(12,19,.02,1); person(5,5,.0,0)
    area((-11,-13,2),(0,0,-9),9,1250,'BFE0DA'); area((6,-9,-26),(0,0,-14),7,40,'FFD9A0')
    cz=Z(12.4); c=bpy.data.cameras.new('c'); c.lens=51; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; L=Vector((2.0,-30,cz-5.0)); o.location=L; o.rotation_euler=(Vector((0,0,cz-1.15))-L).to_track_quat('-Z','Y').to_euler(); c.shift_y=0
if which=='field':
    from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
    X,Y,px=15.0,19.0,110; w,h=int(X*px),int(Y*px); M=Image.new('L',(w,h),0); BX={}
    f=ImageFont.truetype('syne700.ttf',900)
    for ch,cx,cy in(('2',-2.4,3.35),('0',2.4,3.35),('2',-2.4,-1.25),('7',2.4,-1.25)):
        b=f.getbbox(ch); t=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(t).text((-b[0],-b[1]),ch,font=f,fill=255); W_,H_=int(4.05*px),int(3.95*px); M.paste(t.resize((W_,H_)),(int((cx+X/2)*px-W_/2),int((Y/2-cy)*px-H_/2)))
    m=np.array(M)>127; yy,xx=np.mgrid[0:h,0:w]; wx,wy=xx/px-X/2,Y/2-yy/px
    # the machine is still finishing the foot of the 7
    seven=m&(wx>.1)&(wy<1); rows=np.where(seven)[0]; ybot=wy[rows.max(),0]; ystop=ybot+.62; cut=m&~(seven&(wy<ystop)); r=int((Y/2-ystop)*px); xs=np.where(seven[r])[0]; hxx=(wx[0,xs.min()]+wx[0,xs.max()])/2; r2=r-int(1.2*px); xs2=np.where(seven[r2])[0]; hx2=(wx[0,xs2.min()]+wx[0,xs2.max()])/2
    D=edt(cut)/px; rs=np.random.default_rng(3); nz=gf(rs.random((h,w)),2); nz=(nz-nz.mean())/nz.std(); nb=gf(rs.random((h//8+1,w//8+1)),9); nb=np.kron((nb-nb.mean())/nb.std(),np.ones((8,8)))[:h,:w]
    ln=.5+.5*np.sin(D/.125*2*np.pi); base=np.array([240,234,212.])[None,None]*(0.80+.20*ln[...,None]+.045*nz[...,None]+.02*nb[...,None]); soil=np.array([150,190,80.])[None,None]*(1+.06*nz[...,None]); tx=np.where(cut[...,None],base,soil).clip(0,255).astype(np.uint8); Image.fromarray(tx).save('gr.png')
    GM=bpy.data.materials.new('g'); GM.use_nodes=True; n=GM.node_tree; bs=n.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.95; ti=n.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load('/home/claude/ny/gr.png'); n.links.new(ti.outputs[0],bs.inputs[0])
    o=mesh('p',[(-X/2,-Y/2,0),(X/2,-Y/2,0),(X/2,Y/2,0),(-X/2,Y/2,0)],[(0,1,2,3)],GM); uv=o.data.uv_layers.new(); 
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=u
    # crop
    st=.034 if W>700 else .042; gx,gy=np.meshgrid(np.arange(-X/2,X/2,st),np.arange(-Y/2,Y/2,st)); P=np.stack([gx.ravel(),gy.ravel()],1); P+=rs.uniform(-.013,.013,P.shape); ii=((Y/2-P[:,1])*px).astype(int).clip(0,h-1); jj=((P[:,0]+X/2)*px).astype(int).clip(0,w-1); keep=(~cut[ii,jj])&((np.abs(((P[:,0]*math.cos(.32)+P[:,1]*math.sin(.32))/.105)%1-.5)>.09)|(rs.random(len(P))<.35))
    s_=(P[:,0]*math.cos(.32)+P[:,1]*math.sin(.32)); tl=np.abs((s_+1.55)%3.1-1.55); keep&=~((np.abs(tl-.085)<.026)); P=P[keep]; big=nb[ii,jj][keep]
    kk=rs.integers(0,3,len(P)); cols=['D3EE9C','E2F7B6','C3E483']; kk=np.where(big+rs.normal(0,.7,len(P))>.8,1,np.where(big+rs.normal(0,.7,len(P))<-.8,2,0))
    for k in range(3):
        for vv in range(3):
            q=P[(kk==k)&(rs.integers(0,3,len(P))==vv)] if 0 else P[kk==k][vv::3]; tv,tf=[],[]; r3=random.Random(k*7+vv)
            for b in range(9):
                a=r3.uniform(0,6.28); x,y=r3.uniform(-.022,.022),r3.uniform(-.022,.022); hh=r3.uniform(.20,.30); wd=.0085; lx,ly=.055*math.cos(a)*r3.random(),.055*math.sin(a)*r3.random()-.02; i0=len(tv); px_,py_=-math.sin(a)*wd,math.cos(a)*wd; tv+=[(x-px_,y-py_,0),(x+px_,y+py_,0),(x+lx*.5+px_,y+ly*.5+py_,hh*.65),(x+lx*.5-px_,y+ly*.5-py_,hh*.65),(x+lx,y+ly,hh)]; tf+=[(i0,i0+1,i0+2,i0+3),(i0+3,i0+2,i0+4)]
            tm=mat('c',cols[k],rough=.7); tb_=tm.node_tree.nodes['Principled BSDF']; tb_.inputs['Emission Color'].default_value=hx('B9E368'); tb_.inputs['Emission Strength'].default_value=.07; tu=mesh('t',tv,tf,tm); pm=bpy.data.meshes.new('pts'); pm.from_pydata([(x,y,0) for x,y in q],[],[]); po=bpy.data.objects.new('pts',pm); sc.collection.objects.link(po); tu.parent=po; po.instance_type='VERTS'
    print('crop',len(P),flush=True)
    # harvester
    hd=math.atan2(-1.2,hxx-hx2); Wt=mat('wt','F4F3EC',rough=.35,coat=.3); K=mat('k','14140F',rough=.5); GL=mat('gl','1B2A2A',rough=.08); RD=mat('rd','E9E6DC',rough=.5); em=bpy.data.objects.new('e',None); sc.collection.objects.link(em); pr=[]
    def b_(x,y,z,l,w_,h_,m_,bv=.02): o=boxr(l,w_,h_,(x,y,z),m_,bv); pr.append(o)
    b_(-.36,0,.30,.78,.40,.30,Wt,.04); b_(-.46,0,.47,.40,.33,.08,K,.02); b_(.13,0,.42,.24,.34,.30,GL,.03); b_(.12,0,.585,.28,.37,.035,Wt,.015); b_(.40,0,.16,.12,.92,.13,Wt,.03); b_(.49,0,.13,.1,.90,.07,K,.02); b_(.30,0,.2,.2,.16,.12,K,.02); b_(-.70,0,.2,.12,.30,.16,K,.02)
    for i in range(15): b_(.52,-.42+i*.06,.17,.07,.010,.05,Wt,0)
    L2=mat('l2','B5EB5B',rough=.35,coat=.3); b_(-.36,0,.455,.6,.06,.012,L2,0); b_(-.36,.203,.32,.62,.012,.10,L2,0); b_(-.36,-.203,.32,.62,.012,.10,L2,0); b_(-.62,0,.47,.12,.26,.05,K,.01); b_(-.18,-.13,.47,.10,.05,.10,K,.01)
    for sd in(-1,1): b_(.02,sd*.21,.5,.05,.09,.03,K,.01); b_(.26,sd*.13,.5,.02,.05,.03,mat('hl','FFF6D0',emit=2),0)
    for i in range(4): b_(-.68-i*.05,0,.30,.02,.34,.10,K,0)
    for sx_,rr,ww in((.08,.17,.11),(-.55,.12,.08)):
        for sd in(-1,1): bpy.ops.mesh.primitive_cylinder_add(vertices=28,radius=rr,depth=ww,location=(sx_,sd*.27,rr),rotation=(math.pi/2,0,0)); q=bpy.context.object; q.data.materials.append(K); pr.append(q)
    o=rod((-.25,.2,.45),(-.1,.72,.55),.045,Wt); pr.append(o)
    for q in pr: q.parent=em
    d=Vector((math.cos(hd),math.sin(hd),0)); em.location=Vector((hxx,ystop,0))-d*.34; em.rotation_euler=(0,0,hd); em.scale=(1.12,)*3
    world('EEFBD8',.62); sun((-7,6.5,7.6),3.2,.012,'FFF1CF')
    L=Vector((0,-6.5,30)); tg=Vector((0,-.55,0)); c=bpy.data.cameras.new('c'); c.lens=88; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; f_=(tg-L).normalized(); r_=f_.cross(Vector((0,1,0))).normalized(); u_=r_.cross(f_); o.matrix_world=Matrix.Translation(L)@Matrix((r_,u_,-f_)).transposed().to_4x4()
sc.render.filepath=f'/home/claude/ny/{which}.png'; bpy.ops.render.render(write_still=True)
