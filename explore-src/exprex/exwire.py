import re,json,sys
sys.path.insert(0,'/home/claude/cs/ex'); R='/home/claude/soul/'
import base64,io
from PIL import Image
im=Image.open(R+'assets/img/work-ex-lift-900.webp').convert('RGB'); b=io.BytesIO(); im.resize((24,23)).save(b,'webp',quality=40); LQ='background:url(data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+') center/cover no-repeat'
ALT='The new ExpreX website on a screen standing inside a wide timber lift, its doors open in a dark marble wall'; LINE='Step inside before it is built'; TXT='A new website for a Nigerian elevator company. Scroll, and the lift opens around you. The homepage is being finished now.'
def conv(a):
    a=re.sub(r'work-xp-mock2-(\d+)\.webp(\?v=\w+)?',r'work-ex-lift-\1.webp',a); a=re.sub(r'alt="Xtra Power:[^"]*"',f'alt="{ALT}"',a); a=re.sub(r'(<img[^>]*?style=")[^"]*"',lambda m:m[1]+LQ+'"',a,1); a=re.sub(r'home-xp3(-[mt])?\.mp4(\?v=\w+)?',lambda m:f'home-ex{m[1] or ""}.mp4',a)
    for x,y in(('id="p-xtra"','id="p-exprex"'),('id="xtra-power"','id="exprex"'),('/work/xtra-power','/work/exprex'),('#1D5199','#5B3820'),('Solar and storage · China, Nigeria','Elevators · Nigeria'),('Solar, direct from the source',LINE),('A new website for a solar and battery supplier with offices in Foshan and Lagos. We’re designing it now, so this page will grow.',TXT),('Solar energy','Elevators'),('Website redesign','Website, 3D'),('<li>Web design</li><li>Motion</li>','<li>Web design</li><li>3D</li><li>Motion</li>'),('Xtra Power','ExpreX')): a=a.replace(x,y)
    assert 'xtra' not in a.lower().replace('extra',''),re.findall('.{30}xtra.{20}',a.lower()); return a
# homepage
s=open(R+'index.html').read(); G='\n\n    <div class="p-gap" aria-hidden="true"></div>\n    '
P=re.compile(r'<article class="proj.*?</article>',re.S); L=[m[0] for m in P.finditer(s) if '/work/exprex' not in m[0]]; a=next(P.finditer(s)).start(); e=[m.end() for m in P.finditer(s)][-1]
x=next(q for q in L if '/work/xtra-power' in q); L.insert(1,conv(x)); N=len(L)
L=[re.sub(r'--i:\d+',f'--i:{i}',re.sub(r'p-idx">\d+ <span>/ \d+',f'p-idx">{i+1:02d} <span>/ {N:02d}',q),1) for i,q in enumerate(L)]
s=s[:a]+G.join(L)+s[e:]; open(R+'index.html','w').write(s)
# work page
w=open(R+'work.html').read(); Q=re.compile(r'<article id="[^"]*" class="wk-e.*?</article>',re.S); M=list(Q.finditer(w)); E=[m[0] for m in M if 'id="exprex"' not in m[0]]; st,en=M[0].start(),None
seps=[w[M[i].end():M[i+1].start()] for i in range(len(M)-1)]; print('seps',[len(q) for q in seps])
x=next(q for q in E if 'id="xtra-power"' in q); 
if 'id="exprex"' not in w:
    c=conv(x); w=w.replace(E[0],E[0]+'\n  '+c,1)
else: w=re.sub(r'<article id="exprex".*?</article>',lambda m:conv(x),w,1,re.S)
k=[0]
def num(m): k[0]+=1; return f'wk-idx">{k[0]:02d}<'
w=re.sub(r'wk-idx">\d\d<',num,w)
i=w.index('<li><a href="#quickfleet">'); j=w.index('</ol>',i); O=[q for q in re.findall(r'<li><a href="#[^"]*">.*?</li>',w[i:j],re.S) if '#exprex' not in q]; O.insert(1,'<li><a href="#exprex"><span>02</span><b>ExpreX</b><em>In progress</em></a></li>'); O=[re.sub(r'<span>\d\d',f'<span>{n+1:02d}',q,1) for n,q in enumerate(O)]
w=w[:i]+'\n      '.join(O)+'\n    '+w[j:]; open(R+'work.html','w').write(w); print(re.findall(r'<article id="([^"]*)".*?wk-idx">(\d\d)',w,re.S))
# next project: relay -> exprex -> vista craft
for f in('case-quickfleet.html','case-relay.html'):
    try: c=open(R+f).read()
    except FileNotFoundError: continue
    m=re.search(r'<a class="v-card".*?</a>',c,re.S); t=open(R+'case-spaces.html').read()
    xt=re.search(r'<a class="v-card" href="/work/xtra-power".*?</a>',open(R+'case-flipside.html').read(),re.S)[0]
    n=re.sub(r'work-xp-[\w-]+\.webp(\?v=\w+)?','work-ex-lift-1440.webp',xt).replace('/work/xtra-power','/work/exprex'); n=re.sub(r'alt="[^"]*"',f'alt="{ALT}"',n); n=re.sub(r'<h3>.*?</h3><p>.*?</p>',f'<h3>{LINE}</h3><p>ExpreX · In progress</p>',n); n=re.sub(r'<ul>.*?</ul>','<ul><li>Website</li><li>3D</li><li>Motion</li></ul>',n)
    print(f,re.search('href="([^"]*)',m[0])[1],'->',re.search('href="([^"]*)',n)[1]); open(R+f,'w').write(c.replace(m[0],n))
v=json.load(open(R+'vercel.json')); 
for key,o in(('redirects',{'source':'/case-exprex','destination':'/work/exprex'}),('rewrites',{'source':'/work/exprex','destination':'/case-exprex'})):
    ref=next(q for q in v[key] if 'xtra-power' in q['source'] or 'xtra-power' in q['destination']); y={**ref,**o}
    if not any(q['source']==o['source'] for q in v[key]): v[key].insert(v[key].index(ref),y)
open(R+'vercel.json','w').write(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
m=open(R+'sitemap.xml').read()
if '/work/exprex' not in m: l=next(q for q in m.split('\n') if '/work/xtra-power' in q); m=m.replace(l,re.sub(r'<lastmod>[^<]*','<lastmod>2026-12-31',l.replace('xtra-power','exprex'))+'\n'+l); open(R+'sitemap.xml','w').write(m)
