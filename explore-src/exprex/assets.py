import subprocess as sp,os,json
from PIL import Image
I='/home/claude/soul/assets/img/'; V='/home/claude/soul/assets/video/'; X='/home/claude/cs/ex/'
def sv(im,n,w,q=84): im=im.convert('RGB'); im.resize((w,round(w*im.height/im.width)),Image.LANCZOS).save(I+n+'.webp',quality=q,method=6)
def crop(im,r,cy=.5): w,h=im.size; nh=round(w/r); y=round((h-nh)*cy); return im.crop((0,y,w,y+nh)) if nh<=h else im.crop(((w-round(h*r))//2,0,(w+round(h*r))//2,h))
d=Image.open(X+'n-d.png'); d=crop(d,1320/1240,.4); sv(d,'work-ex-lift-1440',1440,86); sv(d,'work-ex-lift-900',900,84)
b=Image.open(X+'n-b.png'); h=crop(b,16/9,.42); sv(h,'cs-ex-hero',2400,86); sv(h,'cs-ex-hero-1200',1200,84); crop(b,1200/630,.45).convert('RGB').resize((1200,630),Image.LANCZOS).save(I+'cs-ex-og.jpg',quality=88)
wb=crop(b,16/11,.45); sv(wb,'cs-ex-web',2400,84); sv(wb,'cs-ex-web-1200',1200,83)
e=Image.open(X+'n-e.png'); sv(crop(e,1200/1756,.3),'cs-ex-hero-m',1200,85)
f=Image.open(X+'n-f.png'); sv(f,'cs-ex-phones',2400,85); sv(f,'cs-ex-phones-1200',1200,83)
for n,g in(('new','new-d'),('old','old-d')): im=Image.open(X+g+'.png'); sv(im,f'cs-ex-ba-{n}',2200); sv(im,f'cs-ex-ba-{n}-1200',1200,80)
for n,g in(('new','new-m'),('old','old-m')): im=crop(Image.open(X+g+'.png'),390/874,0); sv(im,f'cs-ex-ba-{n}-m',780,82)
# materials, cut from the site's own pictures
sv(Image.open(X+'a/d_leaf.webp').crop((0,0,796,1000)),'cs-ex-mt-walnut',796); sl=Image.open(X+'a/slab.webp'); sv(sl.crop((500,120,1380,1225)),'cs-ex-mt-marble',880)
st=Image.open(X+'a/leaf.webp').convert('RGB'); sv(st.crop((14,60,366,500)),'cs-ex-mt-steel',704)
sv(Image.open(X+'a/d_cab.webp').crop((0,60,1100,1400)),'cs-ex-mt-cab',900)
def clip(src,out,w,a,b_,pt,crf=26):
    if not os.path.exists(X+f'fr/{src}.mp4'): print('skip',src); return
    sp.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b_),'-i',X+f'fr/{src}.mp4','-vf',f'scale={w}:-2:flags=lanczos','-an','-c:v','libx264','-preset','slow','-crf',str(crf),'-profile:v','high','-pix_fmt','yuv420p','-movflags','+faststart',V+f'cs-ex-l-{out}.mp4'],check=True,stderr=sp.DEVNULL)
    sp.run(['ffmpeg','-v','error','-y','-ss',str(pt),'-i',X+f'fr/{src}.mp4','-frames:v','1','/tmp/po.png'],check=True); im=Image.open('/tmp/po.png'); sv(im,f'cs-ex-l-{out}-poster',min(im.width,1440),84); print(out,os.path.getsize(V+f'cs-ex-l-{out}.mp4')//1024,'KB',im.size)
clip('C-hero','ride',1440,0,7.2,2.7); clip('C-fac','parts',1440,0,6,3.1,25); clip('C-prod','prod',1440,.2,5.4,.4); clip('C-trust','trust',1440,.6,5.4,1.0); clip('C-proc','plan',1440,.9,6.5,5.8,25); clip('C-quote','doors',1440,0,5.4,2.6,25)
clip('M-hero','mride',640,0,7.2,3,27); clip('M-fac','mparts',640,0,6,3.1,27); clip('M-quote','mdoors',640,0,5.4,3,27); clip('C-serv','serv',1440,0,4.8,1.8); clip('M-prod','mprod',640,.2,5.4,.4,27); clip('M-proc','mplan',640,.9,6.5,5.8,26); clip('M-trust','mtrust',640,.3,5.4,1.2,27); clip('M-serv','mserv',640,0,4.8,1.6,27)
# phone opening: the laptop with the elevator standing in front of it (comp4.lift on n-b0.png, saved as n-bm.png)
Image.open(X+'n-bm.png').convert('RGB').crop((150,0,2270,2048)).resize((1200,1159),Image.LANCZOS).save(I+'cs-ex-hero-m.webp',quality=86,method=6)
