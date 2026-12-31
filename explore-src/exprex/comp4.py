import sys; sys.path.insert(0,'/home/claude/cs/mk')
from comp import *
from PIL import Image,ImageFilter,ImageDraw
from playwright.sync_api import sync_playwright as P
import json,time
F='file:///home/claude/cs/ex/site.html'
def shots(jobs):   # (out,w,h,dsf,scroll id or None,frac)
    with P() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for o,w,h,d,sec,fr in jobs:
            m=w<700; c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,is_mobile=m,has_touch=m); g=c.new_page(); g.goto(F); g.wait_for_timeout(4500)
            if sec:
                y=g.evaluate(f'(()=>{{const e=document.getElementById("{sec}");return e.getBoundingClientRect().top+scrollY+{fr}*(e.offsetHeight-innerHeight)}})()')
                for k in range(1,16): g.evaluate(f'scrollTo({{top:{y*k/15},behavior:"instant"}})'); g.wait_for_timeout(130)
                g.wait_for_timeout(3500)
            g.screenshot(path=o); c.close()
def clean(r,qs,band=None):
    m=np.zeros(r.shape[:2],np.uint8); [cv2.fillConvexPoly(m,np.int32(q+(q-q.mean(0))*.012),1) for q in qs]
    R=r.astype(np.float32); ex=np.clip(np.minimum(R[...,0],R[...,2])-R[...,1],0,255); ex=cv2.GaussianBlur(ex,(0,0),4)*(1-m)
    for c in(0,2): R[...,c]-=ex
    # keys: the removed pink leaves a blue cast, so bring cool dark pixels back to neutral
    g=R.mean(2,keepdims=True); cool=((R[...,0]-R[...,2])>4)&(m==0)&(g[...,0]<120); cool=cv2.GaussianBlur(cool.astype(np.float32),(0,0),2)[...,None]; R=R*(1-cool*.85)+g*cool*.85
    # stone that mirrored the pink screen: rebuild green and blue from the red channel at the stone's own ratio
    lo=int(max(q[:,1].max() for q in qs)); st=R[lo:]; b_,g_,r_=st[...,0],st[...,1],st[...,2]; ok=(r_>120)&(r_-b_>28)&(r_-b_<95)&((r_-g_)<34)
    if ok.sum()>5000:
        rg=np.median(g_[ok]/r_[ok]); rb=np.median(b_[ok]/r_[ok]); pk=np.clip((r_*rg-g_)/(r_*.05+1)-.15,0,1)*(r_>105)*np.clip((b_/np.maximum(r_,1)-rb+.02)/.05,0,1); pk=cv2.GaussianBlur(pk.astype(np.float32),(0,0),7); r2=r_*(1-.10*pk); st[...,2]=r2; st[...,1]=g_*(1-pk)+r2*rg*pk; st[...,0]=b_*(1-pk)+r2*rb*pk
        for q in (qs if band else []):
            x0,x1=int(q[:,0].min())-30,int(q[:,0].max())+30; x0=max(0,x0); ya,y1=int(band[0]*R.shape[0]),int(band[1]*R.shape[0]); w_=np.zeros(R.shape[:2],np.float32); w_[ya:y1,x0:x1]=1; w_=cv2.GaussianBlur(w_,(0,0),12)*(R[...,2]>125)*(1-m); w_=cv2.GaussianBlur(w_,(0,0),1.5)[...,None]
            nb=R[ya:y1,x1+30:x1+190]; k_=(nb[...,2]>140)&(nb[...,2]-nb[...,0]>14); r3,g3=(np.median(nb[...,0][k_]/nb[...,2][k_]),np.median(nb[...,1][k_]/nb[...,2][k_])) if k_.sum()>400 else (rb,rg); f_=np.stack([R[...,2]*r3,R[...,2]*g3,R[...,2]],-1); metal=(np.abs(R[...,2]-R[...,0])<20)&(R[...,1]>=R[...,0]-3); w_*=(~metal)[...,None]; R=R*(1-w_)+f_*w_
    return R.clip(0,255).astype(np.uint8)
def put(b,scr,out,band=None): r,qs=comp(b,scr,None,S=2); cv2.imwrite(out,clean(r,qs,band)); return qs
def lift(src,out,cx,base,H,key='t14'):
    bg=Image.open(src).convert('RGB'); L=Image.open(f'a/{key}.webp').convert('RGBA'); L=L.crop(L.getbbox()); w=round(L.width*H/L.height); L=L.resize((w,H),Image.LANCZOS)
    A=np.asarray(L).astype(np.float32); A[...,:3]=np.clip(A[...,:3]*np.array([1.0,.968,.91]),0,255); L=Image.fromarray(A.astype('uint8'),'RGBA'); S=np.asarray(bg).astype(np.float32); ry=int(w*.135)
    def soft(fn,bl): i=Image.new('L',bg.size,0); fn(ImageDraw.Draw(i)); return np.asarray(i.filter(ImageFilter.GaussianBlur(bl))).astype(np.float32)/255
    c1=soft(lambda d:d.ellipse((cx-w*.50,base-2*ry+8,cx+w*.49,base+10),fill=240),H*.010); c2=soft(lambda d:d.polygon([(cx-w*.3,base-ry*1.9),(cx-w*.1,base+2),(cx-w*.62,base-2),(cx-w*1.12,base-ry*1.0),(cx-w*.98,base-ry*1.75)],fill=205),H*.017)
    S*=((1-.66*c1)*(1-.44*c2))[...,None]; bg=Image.fromarray(S.clip(0,255).astype('uint8')); bg.paste(L,(cx-w//2,base-H),L); bg.save(out)
if __name__=='__main__':
    A={k:[float(asp(q)[0]) for q in quads(cv2.imread(f'm-{k}.png'))[0]] for k in 'bdef'}; print(A)
    shots([('s-b.png',1600,round(1600/A['b'][0]),2,None,0),('s-d.png',1440,round(1440/A['d'][0]),2,None,0),('s-e.png',390,round(390/A['e'][0]),3,None,0),('s-f1.png',390,round(390/A['f'][0]),3,'products',.35),('s-f2.png',390,round(390/A['f'][1]),3,'hero',.44),('s-f3.png',390,round(390/A['f'][2]),3,'facilities',.31)])
    Q={'b':put('m-b.png',['s-b.png'],'n-b0.png'),'d':put('m-d.png',['s-d.png'],'n-d0.png',(.668,.708)),'e':put('m-e.png',['s-e.png'],'n-e0.png',(.654,.688)),'f':put('m-f.png',['s-f1.png','s-f2.png','s-f3.png'],'n-f.png')}
    json.dump({k:[q.tolist() for q in v] for k,v in Q.items()},open('quads.json','w'))
    lift('n-b0.png','n-b.png',2470,1585,1330); lift('n-d0.png','n-d.png',1660,1375,930); lift('n-e0.png','n-e.png',1430,2040,1330)
