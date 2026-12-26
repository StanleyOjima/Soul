import numpy as np,cv2,sys
from PIL import Image
from rembg import remove,new_session
I='/home/claude/soul/assets/img/'
P=['home-9c88613798','home-bo3','home-9b6535e85b','home-3f7634ec03']
S=None
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47
hx=lambda s:np.array([[int(x[i:i+2],16) for i in(0,2,4)] for x in s.split()],float)
RAMP=hx('0B0B0A 1D3A1B 33612A 5F8E2A 93B83C B5EB5B DDEBB4 F1EFE8'); POS=np.array([0,.17,.34,.5,.64,.79,.92,1])
def lum(a): 
    l=(a@[.299,.587,.114])/255; lo,hi=np.percentile(l,1),np.percentile(l,99); return np.clip((l-lo)/(hi-lo),0,1)
def dith(l,w,px):   # tone ramp -> ordered dither between neighbouring colours
    h,W=l.shape; sw=w//px; sh=round(h*sw/W); s=cv2.resize(l.astype('float32'),(sw,sh),interpolation=cv2.INTER_AREA)
    t=np.interp(s,POS,np.arange(8)); t=t+np.tile(B,(sh//4+1,sw//4+1))[:sh,:sw]; k=np.clip(np.rint(t),0,7).astype(int)
    return cv2.resize(RAMP[k].astype('uint8'),(W,h),interpolation=cv2.INTER_NEAREST)
def bw(l): 
    c=l; c=c*c*(3-2*c)*.55+c*.45; ink,pap=np.array([11,11,10.]),np.array([241,239,232.]); return ink+(pap-ink)*c[...,None]
out=[]
for i,p in enumerate(P,1):
    im=Image.open(I+p+'.webp').convert('RGB'); im=im.resize((1440,960),Image.LANCZOS); a=np.array(im,float); l=lum(a)
    f=f'/home/claude/cs/who/mask{i}.png'
    try: m=np.array(Image.open(f),float)/255
    except Exception:
        S=S or new_session('isnet-general-use'); m0=remove(im,session=S,only_mask=True); m0.save(f); m=np.array(m0,float)/255
    m=np.clip((m-.35)/.4,0,1)[...,None]
    bgl=l**1.45*.86
    A=dith(bgl,1440,4)*(1-m)+bw(l)*m; Bz=dith(l**1.15,1440,4); C=bw(l)
    out.append([A,Bz,C])
    for k,x in zip('abc',(A,Bz,C)): Image.fromarray(x.clip(0,255).astype('uint8')).save(f'/home/claude/cs/who/fx{i}{k}.png')
o=np.vstack([np.hstack([cv2.resize(out[i][k].clip(0,255).astype('uint8'),(720,480),interpolation=cv2.INTER_AREA) for k in range(3)]) for i in range(4)])
Image.fromarray(o).save('/home/claude/cs/who/fx.jpg',quality=90)
