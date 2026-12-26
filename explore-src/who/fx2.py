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
    if i==2:   # logo stickers on the laptop lid
        g=(bw(l)).clip(0,255).astype('uint8'); k=np.zeros(l.shape,'uint8')
        for x,y,rx,ry in((437,687,66,62),(425,795,56,52),(648,626,76,36),(642,742,40,40),(543,719,30,32)): cv2.ellipse(k,(x,y),(rx,ry),0,0,360,255,-1)
        g=cv2.inpaint(g,k,5,cv2.INPAINT_TELEA); b=cv2.GaussianBlur(g,(0,0),7); w=cv2.GaussianBlur(k,(0,0),3)[...,None]/255.; person=g*(1-w)+b*w
    else: person=bw(l**(.74 if i>2 else .95))
    bgl=l**1.75*.84
    for n,px,q in(('',4,86),('s',8,86)):
        A=dith(bgl,1440,px)*(1-m)+person*m; Image.fromarray(A.clip(0,255).astype('uint8')).save(I+f'wf-{i}{n}.webp',quality=q,method=6)
    out.append(A)
