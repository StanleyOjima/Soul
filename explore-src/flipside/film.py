import cv2,numpy as np,subprocess as sp,json,math,sys,os
from playwright.sync_api import sync_playwright as PW
L=json.load(open('logo.json')); FPS=24; TAN=math.tan(math.radians(11.6))
C,LI,M,K=[tuple(int(h[i:i+2],16) for i in(4,2,0)) for h in('18352C','C4F68C','EEF4E4','0D1713')]
if not os.path.exists('mk/T.png'):
    os.makedirs('mk',exist_ok=True)
    with PW() as p:
        g=p.chromium.launch().new_page(viewport={'width':1980,'height':600},device_scale_factor=1)
        for k,d in(('T',L['T']),('B',L['B'])):
            g.set_content(f'<body style="margin:0;background:#000"><svg width="1980" height="600" viewBox="150 172 660 200"><path fill="#fff" d="{d}"/></svg>'); g.screenshot(path=f'mk/{k}.png')
        for k,i in(('S1',3),('S2',4)):
            g.set_viewport_size({'width':1000,'height':1000}); g.set_content(f'<body style="margin:0;background:#000"><svg width="1000" height="1000" viewBox="731.6 147.5 200 200"><path fill="#fff" d="{L["S"][i]}"/></svg>'); g.screenshot(path=f'mk/{k}.png')
MK={k:cv2.imread(f'mk/{k}.png',0) for k in('T','B','S1','S2')}
hi=lambda n:cv2.imread(f'hi/p-{n:02d}.png'); ex=lambda t:1-(1-min(1,max(0,t)))**4; io=lambda t:(lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2)(min(1,max(0,t)))
bd=cv2.imread('/mnt/user-data/uploads/a253a111-image.jpg'); k=2576/3320
def board(i): x,y=(40+(i%2)*1640)*k,(40+(i//2)*940)*k; return bd[round(y)+1:round(y+900*k)-1,round(x)+1:round(x+1600*k)-1]
cov=hi(1)[130:1300]
def pad(a,n,sg): r=cv2.GaussianBlur(a.mean(0,keepdims=True).astype(np.float32),(0,0),sigmaX=sg,sigmaY=.1); return np.repeat(r,n,0)
_t=pad(cov[:4],230,90); _b=pad(cov[-4:],230,90); _w=np.linspace(0,1,40)[:,None,None]; cf_=cov.astype(np.float32); cf_[:40]=cf_[:40]*_w+_t[:40]*(1-_w); cf_[-40:]=cf_[-40:]*_w[::-1]+_b[:40]*(1-_w[::-1]); cov=np.vstack([_t,cf_,_b]).clip(0,255).astype(np.uint8)
def fit(im,W,H,z=1.,cx=.5,cy=.5,win=None):   # win: visible width in source px at z=1
    h,w=im.shape[:2]; s=max(W/w,H/h) if win is None else W/win; s*=z; x=min(max(cx*w,W/2/s),w-W/2/s); y=min(max(cy*h,H/2/s),h-H/2/s)
    src=im
    if s<.6: src=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); s*=2; x/=2; y/=2
    return cv2.warpAffine(src,np.float32([[s,0,W/2-x*s],[0,s,H/2-y*s]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def tint(f,m,col,M_,W,H):
    a=cv2.warpAffine(m,M_,(W,H),flags=cv2.INTER_AREA)[...,None]/255.; return (f*(1-a)+np.float32(col)*a)
def solid(c,W,H): f=np.empty((H,W,3),np.float32); f[:]=c; return f
def poster(t,d,W,H): return fit(cov,W,H,1+.05*t/d,1081/2560,.5,1702)
def logo(t,d,W,H):
    f=solid(C,W,H); s=W*.92/1980*(1+.02*t/d); e=io((t-.75)/.55); X=lambda dx,dy:np.float32([[s,0,W/2-990*s+dx*s],[0,s,H/2-295*s+dy*s]])
    f=tint(f,MK['T'],M,X(0,0),W,H); col=np.float32(M)*(1-e)+np.float32(LI)*e; f=tint(f,MK['B'],col,X(-40.8*(1-e),-10.8*(1-e)),W,H); f=f.clip(0,255).astype(np.uint8)
    a=ex((t-.2)/.5); 
    if a>0 and e<.6: x0,x1=W*.04,W*.96; xe=x0+(x1-x0)*a; y=lambda x:H/2-8*s-(x-W/2)*TAN; g=f.copy(); cv2.line(g,(int(x0*8),int(y(x0)*8)),(int(xe*8),int(y(xe)*8)),(53,122,244),max(2,W//400),cv2.LINE_AA,3); f=cv2.addWeighted(g,1-e/.6,f,e/.6,0)
    return f
I={}
def still(key,im,z0=1.,z1=1.05,cx=.5,cy=.5,tw=None):
    def g(t,d,W,H):
        z=z0+(z1-z0)*t/d; tall=W/H<1.2; return fit(im,W,H,z,*( (tw if tall and tw else (cx,cy)) ))
    return g
menu=hi(22)
def menus(t,d,W,H):
    f=np.zeros((H,W,3),np.uint8); h,w=menu.shape[:2]; tall=W/H<1.2; n=4; cols=[menu[:,int(i*w/4):int((i+1)*w/4)] for i in range(4)]
    use=cols[:3] if tall else cols; cw=W/len(use)
    for i,c in enumerate(use):
        x0,x1=round(i*cw),round((i+1)*cw); s=(x1-x0)/c.shape[1]; hh=max(H,int(c.shape[0]*s)); cc=cv2.resize(c,(x1-x0,int(c.shape[0]*s)),interpolation=cv2.INTER_AREA)
        if cc.shape[0]<H: cc=cv2.copyMakeBorder(cc,(H-cc.shape[0])//2,H-cc.shape[0]-(H-cc.shape[0])//2,0,0,cv2.BORDER_REPLICATE)
        o=(cc.shape[0]-H)//2; cc=cc[o:o+H]; e=ex((t-.07*i)/.6); dy=int((1-e)*H)*(1 if i%2 else -1); bg=cc[2,2]; f[:,x0:x1]=bg
        if dy>=0: f[dy:,x0:x1]=cc[:H-dy]
        else: f[:H+dy,x0:x1]=cc[-dy:]
    return f
def halves(a,b):
    def g(t,d,W,H):
        z=1+.05*t/d; m=W//2; f=np.empty((H,W,3),np.uint8); f[:,:m]=fit(a,m,H,z); f[:,m:]=fit(b,W-m,H,z); return f
    return g
def symb(t,d,W,H):
    f=solid(LI,W,H); s=min(W,H)*.86/1000*(1+.03*t/d); e=io((t-.15)/.6); X=lambda dx,dy:np.float32([[s,0,W/2-500*s+dx*s],[0,s,H/2-492*s+dy*s]]); f=tint(f,MK['S1'],C,X(0,0),W,H); f=tint(f,MK['S2'],C,X(-97*(1-e),20*(1-e)),W,H); return f.clip(0,255).astype(np.uint8)
hh=lambda n,l:hi(n)[:, :1278] if l else hi(n)[:,1282:]
SEQ=[(2.3,poster),(2.5,logo),(1.9,still('sp',cv2.imread('im/f-008.jpg'),1.46,1.52,.455,.58,(.5,.58))),(2.0,still('g',board(0),1.24,1.18,.52,.62,(.53,.62))),(1.9,still('fl',hi(31),1.02,1.08,.45,.5,(.42,.5))),(1.6,halves(hh(33,1),hh(33,0))),(2.1,menus),(1.9,still('to',cv2.imread('im/f-016.jpg'),1.,1.05,.55,.5,(.62,.5))),(1.6,symb),(1.8,still('bu',hi(24),1.04,1.0,.4,.5,(.38,.5))),(1.6,still('bo',hi(39),1.02,1.08,.6,.5,(.63,.5))),(2.0,still('tr',hi(41),1.,1.05,.52,.5,(.573,.5)))]
TR=.5
def wipe(a,b,e,W,H):
    # the new picture arrives cut along the brand angle: top from the right, bottom from the left
    yy=np.arange(H)[:,None]; xx=np.arange(W)[None]; top=(yy<H/2-(xx-W/2)*TAN); d=int((1-e)*W*1.02); dy=int(d*TAN)
    def sh(im,dx,dy_): return cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,dy_]]),(W,H),borderMode=cv2.BORDER_CONSTANT)
    ones=np.full((H,W),255,np.uint8); f=a.copy(); mt=(top*255).astype(np.uint8); mb=255-mt
    for m,s in((mt,1),(mb,-1)):
        g=sh(b,s*d,-s*dy); mm=sh(m,s*d,-s*dy)[...,None]/255.; f=(f*(1-mm)+g*mm).astype(np.uint8)
    return f
starts=[0]
for d,_ in SEQ: starts.append(starts[-1]+d)
TOT=starts[-1]
def frame(t,W,H):
    i=max(j for j in range(len(SEQ)) if starts[j]<=t+1e-6); lt=t-starts[i]; d=SEQ[i][0]; f=SEQ[i][1](lt,d+TR,W,H)
    if i and lt<TR: p=SEQ[i-1]; f=wipe(p[1](p[0]+lt,p[0]+TR,W,H),f,ex(lt/TR),W,H)
    if t>TOT-TR: f=wipe(f,poster(0,2.8,W,H),ex((t-TOT+TR)/TR),W,H)
    return f
if __name__=='__main__':
    if sys.argv[1]=='test':
        W,H=[(1440,990),(1320,1240)][int(sys.argv[2])]; o=[]
        for i,(d,_) in enumerate(SEQ): o.append(cv2.resize(frame(starts[i]+(.17 if i%3==2 else min(d-.1,1.3)),W,H),(480,480*H//W)))
        while len(o)%4: o.append(o[0]*0)
        cv2.imwrite('/tmp/t.jpg',np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]))
    else:
        for v,(W,H,br) in {'home-fs':(1440,990,'850k'),'home-fs-m':(960,660,'450k'),'home-fs-t':(1320,1240,'800k')}.items():
            n=round(TOT*FPS); e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','29','-maxrate',str(int(br[:-1])*2)+'k','-bufsize',str(int(br[:-1])*4)+'k','-profile:v','high','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','/home/claude/soul/assets/video/'+v+'.mp4'],stdin=sp.PIPE)
            for i in range(n): e.stdin.write(frame(i/FPS,W,H).tobytes())
            e.stdin.close(); e.wait(); print(v,n,flush=True)
        P=fit(cov,2160,2029,1,1081/2560,.5,1702)
        for w in(900,1440): cv2.imwrite('/tmp/p.png',cv2.resize(P,(w,round(w*2029/2160)),interpolation=cv2.INTER_AREA)); __import__('PIL.Image').Image.open('/tmp/p.png').save(f'/home/claude/soul/assets/img/work-fs-box-{w}.webp',quality=86,method=6)
