import subprocess as sp,os
from PIL import Image
I='/home/claude/soul/assets/img/'; V='/home/claude/soul/assets/video/'; X='/home/claude/cs/ex/'
def sv(im,n,w,q=84): im=im.convert('RGB'); im.resize((w,round(w*im.height/im.width)),Image.LANCZOS).save(I+n+'.webp',quality=q,method=6)
def crop(im,r): w,h=im.size; nh=round(w/r); return im.crop((0,(h-nh)//2,w,(h-nh)//2+nh)) if nh<=h else im.crop(((w-round(h*r))//2,0,(w+round(h*r))//2,h))
c=Image.open(X+'lift-card.png'); sv(c,'work-ex-lift-1440',1440); sv(c,'work-ex-lift-900',900,82)
if os.path.exists(X+'wide.ok'): w=Image.open(X+'lift-wide.png')
else: w=c.crop((0,1030-608,2160,1030+607))
sv(w,'cs-ex-hero',2400 if w.width>=2400 else 2160,86); sv(w,'cs-ex-hero-1200',1200,82)
t=Image.open(X+'lift-tall.png') if os.path.exists(X+'tall.ok') else c.crop((387,0,1773,2029)); sv(t,'cs-ex-hero-m',1200,84)
o=w.convert('RGB'); o=crop(o,1200/630).resize((1200,630),Image.LANCZOS); o.save(I+'cs-ex-og.jpg',quality=88)
for n,f in(('new','new-d'),('old','old-d')): im=Image.open(X+f+'.png'); sv(im,f'cs-ex-ba-{n}',2200); sv(im,f'cs-ex-ba-{n}-1200',1200,80)
for n,f in(('new','new-m'),('old','old-m')): im=crop(Image.open(X+f+'.png'),390/874); sv(im,f'cs-ex-ba-{n}-m',780,82)
sv(Image.open(X+'old-prod1.png'),'cs-ex-pr-old',1440)
def clip(src,out,w,a,b,pt,crf=26,vf=''):
    sp.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i',X+f'fr/{src}.mp4','-vf',f'{vf}scale={w}:-2:flags=lanczos','-an','-c:v','libx264','-preset','slow','-crf',str(crf),'-profile:v','high','-pix_fmt','yuv420p','-movflags','+faststart',V+f'cs-ex-l-{out}.mp4'],check=True)
    sp.run(['ffmpeg','-v','error','-y','-ss',str(pt),'-i',X+f'fr/{src}.mp4','-frames:v','1','-vf',vf.rstrip(',') or 'null','/tmp/po.png'],check=True); im=Image.open('/tmp/po.png'); sv(im,f'cs-ex-l-{out}-poster',min(im.width,1440),84); print(out,os.path.getsize(V+f'cs-ex-l-{out}.mp4')//1024,'KB',im.size)
clip('C-hero','ride',1440,0,7.2,2.4); clip('C-fac','parts',1440,0,6,3.1,25); clip('C-prod','prod',1440,0,2.6,1.6); clip('C-proc','plan',1440,0,5.58,4,25); clip('C-quote','doors',1440,0,5.4,2.6,25)
clip('M-hero','mride',640,0,7.2,3,27); clip('M-fac','mparts',640,0,6,3.1,27); clip('M-quote','mdoors',640,0,5.4,3,27)
