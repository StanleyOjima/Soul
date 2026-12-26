import re,io,base64,os
from PIL import Image,ImageOps,ImageDraw
I='/home/claude/soul/assets/img/'; P='/home/claude/cs/tp/ph/'
def crop(f,box,size,out,q=84):
    im=Image.open(f).convert('RGB'); W,H=im.size; im=im.crop([int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)]); ImageOps.fit(im,size,Image.LANCZOS).save(I+out,quality=q,method=6)
# ---- gallery swaps  index -> (source, ratio, client, caption, alt, href)
S={3:('cs-pt-billboard-road',1.5,'Pantech','Pantech Dynamics — Billboard','Pantech billboard: Africa’s data, kept in Africa','/work/pantech'),
7:('cs-rz-hero',1.6,'Rhanamerzy','Rhanamerzy — Website','The Rhanamerzy welcome screen on a laptop','/work/rhanamerzy'),
12:('cs-pt-kit',1.25,'Pantech','Pantech Dynamics — Merchandise','Pantech hoodie, notebook, cap, bottle and pass','/work/pantech'),
15:('cs-xp-hero',1.6,'Xtra Power','Xtra Power — In progress','The new Xtra Power website on a monitor','/work/xtra-power'),
19:('cs-pa-hero',1.6,'PACTA','PACTA — Posters','A wall of PACTA posters','/work/pacta'),
22:('cs-rl-keys',1.6,'Relay Logistics','Relay Logistics — Packaging','A Relay key tag and a Relay parcel','/work/relay'),
25:('cs-aw-hero',1.5,'Atawodi','Atawodi — Portfolio site','The Atawodi portfolio on a monitor','/work/atawodi'),
27:('cs-pt-hoodie',.8,'Pantech','Pantech Dynamics — Merchandise','A black Pantech hoodie','/work/pantech'),
28:('cs-vc-phones',1.6,'Vista Craft','Vista Craft Homes — Website','Vista Craft on three phones','/work/vista-craft'),
37:('cs-pt-hero',1.6,'Pantech','Pantech Dynamics — Brand book','The Pantech brand book on dark stone','/work/pantech')}
h=open('/home/claude/soul/index.html').read(); a=h.index('id="gallery"'); b=h.index('id="testimonials"'); s=h[a:b]
figs=re.findall(r'<figure class="gx-c".*?</figure>',s,flags=re.S); assert len(figs)==37
for n,(src,ar,cl,cap,alt,href) in S.items():
    im=Image.open(I+src+'.webp').convert('RGB'); w=1000 if ar>1 else 760; sz=(w,round(w/ar)); im=ImageOps.fit(im,sz,Image.LANCZOS); o='home-g2-'+src[3:]+'.webp'; im.save(I+o,quality=84,method=6)
    t=im.copy(); t.thumbnail((24,24)); B=io.BytesIO(); t.save(B,'webp',quality=50); L=base64.b64encode(B.getvalue()).decode()
    old=figs[n-1]; hr=re.search(r'href="([^"]+)"',old)[1]; print(n,re.search(r'data-cap="([^"]+)"',old)[1],hr,'->',cap,href, href in h)
    s=s.replace(old,f'<figure class="gx-c" data-ar="{ar}" data-p="{cl}" data-cap="{cap}"><img data-lq data-gsrc="/assets/img/{o}" alt="{alt}" draggable="false" loading="lazy" style="background:url(data:image/webp;base64,{L}) center/cover no-repeat"><a href="{href}" aria-label="{cl}" tabindex="-1"></a></figure>')
# ---- testimonial faces
def face(f,box,bg,out):
    im=Image.open(f).convert('RGBA'); W,H=im.size; im=im.crop([int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)]); g=Image.new('RGBA',im.size,bg); g.alpha_composite(im); g.convert('RGB').resize((192,192),Image.LANCZOS).save(I+out,quality=88,method=6)
face(P+'kb.webp',(.16,.18,.86,.74),'#DAD7CF','tk-khalifah.webp'); face(P+'ma.webp',(.22,.13,.8,.594),'#DAD7CF','tk-mercy.webp')
h=h[:a]+s+h[b:]
for k,n,al in(('KB','khalifah',''),('MA','mercy','')):
    h=h.replace(f'<span class="tk-av" aria-hidden="true">{k}</span>',f'<span class="tk-av"><img src="/assets/img/tk-{n}.webp" width="64" height="64" loading="lazy" decoding="async" alt=""></span>')
h=h.replace('.tk-av{width:46px;height:46px;flex:none;','.tk-av img{width:100%;height:100%;object-fit:cover;border-radius:50%}\n.tk-av{width:64px;height:64px;flex:none;')
open('/home/claude/soul/index.html','w').write(h)
# ---- section pictures
crop(I+'cs-vc-l-prom-poster.webp',(.03,.26,.9,.92),(720,440),'wh-home.webp')
crop(I+'cs-rl-bike.webp',(.15,.12,.87,.93),(720,440),'wh-bike.webp')
crop(I+'cs-pt-post-09_server.webp',(.5,.18,.99,.95),(480,440),'wh-server.webp')
crop(I+'cs-xp-ba-new.webp',(.45,.05,1,.62),(720,440),'wh-solar.webp')
crop(I+'cs-sp-crimson.webp',(.28,.1,1,.95),(720,440),'wh-stay.webp')
for n,f in(('kb','kb'),('ma','ma')):
    im=Image.open(P+f+'.webp').convert('RGBA'); im.save(I+f'wh-{n}.webp',quality=88,method=6)
