# window light on SOUL green, painted once: python3 light.py
import numpy as np,cv2
from PIL import Image
I='/home/claude/soul/assets/img/'; rng=np.random.default_rng(4)
def make(W,H,name,org,ux,uy,cols,rows,bar,q):
    S=2; m=np.zeros((H*S,W*S),np.float32); ux=np.float32(ux); uy=np.float32(uy); o=np.float32(org)
    for r in range(rows):
        for c in range(cols):
            a=o+ux*(c+bar*(c>0)*0)+uy*r; p=np.float32([a+ux*bar+uy*bar*.7,a+ux+uy*bar*.7,a+ux+uy,a+ux*bar+uy]); cv2.fillConvexPoly(m,np.int32(p*S*[W,H]),1.)
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); y,x=np.mgrid[0:H,0:W].astype(np.float32); y/=H; x/=W
    soft=[cv2.GaussianBlur(m,(0,0),s*max(W,H)/1600) for s in(5,16,34)]; t=np.clip(y*1.15,0,1); L=np.where(t<.5,soft[0]*(1-t*2)+soft[1]*t*2,soft[1]*(2-t*2)+soft[2]*(t*2-1)); L*=1-.35*t
    vig=1-.10*((x-.5)**2*2+(y-.45)**2*1.6)
    lime=np.float32([181,235,91]); lit=np.float32([199,246,112]); shade=np.float32([164,219,75])
    im=(shade+(lit-shade)*L[...,None])*vig[...,None]; im=im+rng.normal(0,2.0,(H,W,1)); Image.fromarray(im.clip(0,255).astype('uint8')).save(I+name,quality=q,method=6)
    import os; print(name,os.path.getsize(I+name)//1024,'KB')
make(1800,1125,'home-light.webp',(.36,-.30),(.135,.045),(.115,.40),4,4,.13,93)
make(900,1700,'home-light-m.webp',(.02,-.16),(.30,.05),(.16,.235),3,4,.12,93)
