import sys; sys.path.insert(0,'/home/claude/cs/mk')
from comp import *
from PIL import Image,ImageFilter
import os
def lap(b,scr,out):
    im=cv2.imread(b); q,_=quads(im); a=asp(q[0])[0]; s=cv2.imread(scr); h,w=s.shape[:2]
    if w/h>a: nw=int(h*a); x=(w-nw)//2; s=s[:,x:x+nw]
    else: s=s[:int(w/a)]
    r,qs=comp(b,[s],None)
    # take the pink off metal and stone
    m=np.zeros(r.shape[:2],np.uint8); cv2.fillConvexPoly(m,np.int32(qs[0]+(qs[0]-qs[0].mean(0))*.01),1); R=r.astype(np.int16); ex=np.clip(np.minimum(R[...,0],R[...,2])-R[...,1],0,255).astype(np.uint8); ex=cv2.GaussianBlur(ex,(0,0),4).astype(np.int16)*(1-m)
    for c in(0,2): R[...,c]-=ex
    cv2.imwrite(out,R.clip(0,255).astype(np.uint8)); print(out,a,qs[0].tolist()); return qs[0]
lap('m-a.png','hero.png','n-a.png'); lap('m-b.png','hero.png','n-b0.png'); lap('m-c.png','hero.png','n-c.png')
def lift(src,out,key='t14',cx=2500,base=1590,H=1330):
    bg=Image.open(src).convert('RGB'); L=Image.open(f'a/{key}.webp').convert('RGBA'); bb=L.getbbox(); L=L.crop(bb); w=round(L.width*H/L.height); L=L.resize((w,H),Image.LANCZOS)
    A=np.asarray(L).astype(np.float32); A[...,:3]=np.clip(A[...,:3]*np.array([1.0,.965,.90]),0,255); L=Image.fromarray(A.astype('uint8'),'RGBA')
    S=np.asarray(bg).astype(np.float32); W_,H_=bg.size
    sh=Image.new('L',bg.size,0); from PIL import ImageDraw; d=ImageDraw.Draw(sh)
    ry=int(w*.135); d.ellipse((cx-w*.50,base-2*ry+6,cx+w*.50,base+12),fill=235); c1=np.asarray(sh.filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255
    s2=Image.new('L',bg.size,0); d=ImageDraw.Draw(s2); d.polygon([(cx-w*.45,base-ry*1.6),(cx+w*.2,base+4),(cx-w*.9,base+10),(cx-w*1.35,base-ry*1.2)],fill=150); c2=np.asarray(s2.filter(ImageFilter.GaussianBlur(38))).astype(np.float32)/255
    k=(1-.62*c1)*(1-.42*c2); S*=k[...,None]; bg=Image.fromarray(S.clip(0,255).astype('uint8')); bg.paste(L,(cx-w//2,base-H),L); bg.save(out)
lift('n-b0.png','n-b.png')
