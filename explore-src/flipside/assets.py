from PIL import Image
S='/home/claude/soul/assets/img/'; hi=lambda n:Image.open(f'hi/p-{n:02d}.png').convert('RGB')
def sv(im,name,w=None,small=1200,q=84):
    if w and im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(S+f'cs-fs-{name}.webp',quality=q,method=6); r=[im.size]
    if small and im.width>small*1.15: s=im.resize((small,round(im.height*small/im.width)),Image.LANCZOS); s.save(S+f'cs-fs-{name}-1200.webp',quality=q-2,method=6)
    print(name,im.size)
b=Image.open('/mnt/user-data/uploads/a253a111-image.jpg').convert('RGB'); k=2576/3320
for i in range(6):
    x,y=(40+(i%2)*1640)*k,(40+(i//2)*940)*k; sv(b.crop((round(x)+1,round(y)+1,round(x+1600*k)-1,round(y+900*k)-1)),f'b{i+1}',q=88)
c=hi(1); sv(c.crop((0,140,2560,1300)),'hero'); sv(c.crop((190,140,1910,1300)),'hero-m',small=0,w=1300)
pass
sv(hi(23),'toast'); sv(hi(23).crop((420,0,2320,1440)),'toast-m',small=0,w=1200)
sv(hi(22),'menu'); sv(hi(31),'flat'); sv(hi(31).crop((80,0,1980,1440)),'flat-m',small=0,w=1200); sv(hi(32),'close'); sv(hi(24),'bus'); sv(hi(24).crop((400,0,1840,1440)),'bus-m',small=0,w=1200)
sv(hi(19),'wall'); sv(hi(38),'sign'); sv(hi(39),'board'); sv(hi(40),'flag'); sv(hi(41),'truck'); sv(hi(41).crop((0,0,1980,1440)),'truck-m',small=0,w=1200)
def half(n,l,name,cut):  sv(hi(n).crop((0,0,cut,1440) if l else (cut,0,2560,1440)),name,small=0)
from PIL import ImageStat
import numpy as np
for n,a,bn in((33,'bag','cup'),(37,'cap','apron'),(21,'posters','tote'),(12,'hang','round'),(9,'x','pin')):
    im=np.asarray(hi(n)).astype(int); d=np.abs(im[:,1000:1500]-im[:,999:1499]).sum(2).mean(0); cut=1000+int(d.argmax()); print(n,'cut',cut)
    if a!='x': half(n,1,a,cut-1)
    half(n,0,bn,cut+2)
sv(hi(14).crop((960,60,2560,1440)),'bottles'); sv(hi(35).crop((0,110,2560,1440)),'order'); sv(hi(35).crop((1000,110,2500,1440)),'order-m',small=0,w=1200)
Image.open('im/f-004.jpg').convert('RGB').resize((900,600),Image.LANCZOS).save(S+'cs-fs-coal.webp',quality=80)
import glob
for i,f in enumerate(sorted(glob.glob('pg/*.jpg'))): pass
