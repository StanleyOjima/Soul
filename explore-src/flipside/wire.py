import re,base64,io
from PIL import Image
R='/home/claude/soul/'
def lq(p):
    im=Image.open(R+'assets/img/'+p).convert('RGB').resize((24,16)); b=io.BytesIO(); im.save(b,'webp',quality=40); return f'style="background:url(data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}) center/cover no-repeat"'
FS,PA=lq('work-fs-box-900.webp'),lq('work-pa-sphere-900.webp')
paalt='The PACTA mark built from solid black blocks on orange, with one block lit'
fsalt='An open Flipside box with the logo inside the lid and grilled wings in the box, on bright lime'
def swap(b,name,l,alt):
    b=re.sub(r'work-pa-mock2-(\d+)\.webp(\?v=\w+)?',lambda m:f'{name}-{m[1]}.webp',b); b=re.sub(r'alt="PACTA: [^"]*"',f'alt="{alt}"',b); return re.sub(r'(<img[^>]*?)style="background:url\([^)]*\)[^"]*"',lambda m:m[1]+l,b,1)
# home
s=open(R+'index.html').read(); i=s.index('<article class="proj" style="--i:7;'); j=s.index('</article>',i)+10; pa=s[i:j]
p2=swap(pa,'work-pa-sphere',PA,paalt); p2=re.sub(r'home-pa4(-[mt])?\.mp4(\?v=\w+)?',lambda m:f'home-pa5{m[1] or ""}.mp4',p2).replace('--i:7','--i:8').replace('p-idx">08','p-idx">09')
f=swap(pa,'work-fs-box',FS,fsalt); f=re.sub(r'home-pa4(-[mt])?\.mp4(\?v=\w+)?',lambda m:f'home-fs{m[1] or ""}.mp4',f)
for a,b in(('#E8602E','#18352C'),('/work/pacta','/work/flipside'),('Read the PACTA case study','Read the Flipside Grill case study'),('Technology alliance · Pan-African','Food and drink · Nigeria'),('PACTA</h3>','Flipside Grill</h3>'),('One mark for Africa’s technology alliance','Good on both sides'),('A complete identity, from the cell-sphere mark to forty pages of guidelines and the applications.','A name cut once and flipped, like the food. We built the logo, packaging, signs, voice and a 43-page brand book.'),('Cybersecurity, AI','Food and drink'),('Brand identity</dd>','Brand, packaging</dd>'),('<li>Guidelines</li><li>Campaign</li>','<li>Packaging</li><li>Guidelines</li>')):
    assert a in f,a; f=f.replace(a,b)
s=s[:i]+f+'\n    <div class="p-gap" aria-hidden="true"></div>\n    '+p2+s[j:]; s=s.replace('<span>/ 08</span>','<span>/ 09</span>'); open(R+'index.html','w').write(s)
# work
w=open(R+'work.html').read(); i=w.index('<article id="pacta"'); j=w.index('</article>',i)+10; pa=w[i:j]
p2=swap(pa,'work-pa-sphere',PA,paalt).replace('wk-idx">08','wk-idx">09'); f=swap(pa,'work-fs-box',FS,fsalt)
for a,b in(('id="pacta"','id="flipside"'),('#E8602E','#18352C'),('/work/pacta','/work/flipside'),('case study — PACTA','case study — Flipside Grill'),('Technology alliance · Pan-African','Food and drink · Nigeria'),('PACTA</h2>','Flipside Grill</h2>'),('One mark for Africa’s technology alliance','Good on both sides'),('A complete identity, from the cell-sphere mark to forty pages of guidelines and the applications.','A name cut once and flipped, like the food. We built the logo, packaging, signs, voice and a 43-page brand book.'),('Cybersecurity, AI','Food and drink'),('Brand identity</dd>','Brand, packaging</dd>')):
    assert a in f,a; f=f.replace(a,b)
rest=w[j:]
rest=re.sub(r'wk-idx">(\d\d)<',lambda m:f'wk-idx">{int(m[1])+1:02d}<',rest)
k=rest.index('<li><a href="#pacta">'); e=rest.index('</ol>',k); t=re.sub(r'<span>(\d\d)</span>',lambda m:f'<span>{int(m[1])+1:02d}</span>',rest[k:e]); rest=rest[:k]+'<li><a href="#flipside"><span>08</span><b>Flipside Grill</b><em>Brand identity</em></a></li>\n      '+t+rest[e:]
w=w[:i]+f+'\n  '+p2+rest; open(R+'work.html','w').write(w); print(re.findall(r'wk-idx">(\d\d)',w))
# xtra power -> flipside -> pacta
x=open(R+'case-xtra-power.html').read(); i=x.index('<a class="v-card" href="/work/pacta"'); j=x.index('</a>',i)+4; c=x[i:j]; print(c[-700:])
c=swap(c,'work-fs-box',FS,fsalt).replace('/work/pacta','/work/flipside').replace('One mark for Africa’s technology alliance','A grill brand, good on both sides').replace('<p>PACTA</p>','<p>Flipside Grill</p>'); c=re.sub(r'<ul>.*?</ul>','<ul><li>Branding</li><li>Logo</li><li>Packaging</li></ul>',c); x=x[:i]+c+x[j:]; open(R+'case-xtra-power.html','w').write(x)
m=open(R+'sitemap.xml').read(); l='  <url><loc>https://www.soulagency.co/work/pacta</loc>'; m=m.replace(l,'  <url><loc>https://www.soulagency.co/work/flipside</loc><lastmod>2026-12-31</lastmod><priority>0.8</priority></url>\n'+l); open(R+'sitemap.xml','w').write(m)
o=Image.open('/home/claude/fs/hi/p-01.png').convert('RGB').crop((40,140,2250,1300)); o.resize((1200,630),Image.LANCZOS).save(R+'assets/img/cs-fs-og.jpg',quality=88)
