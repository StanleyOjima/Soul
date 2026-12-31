import re,base64,json,glob,os,sys
from PIL import Image
R='/home/claude/soul'; MT={'mp4':'video/mp4','webp':'image/webp','png':'image/png','woff2':'font/woff2','jpg':'image/jpeg','svg':'image/svg+xml'}
GIF='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='
def uri(p):
    p=p.split('?')[0]; f=R+p; return f"data:{MT[p.rsplit('.',1)[1]]};base64,"+base64.b64encode(open(f,'rb').read()).decode() if os.path.exists(f) else GIF
os.makedirs('/mnt/user-data/outputs/html',exist_ok=True)
for v,name in(('2','SOUL homepage - Why SOUL white or green'),):
    h=open(R+'/index.html').read()
    i=h.index('<section class="who3'); h=h[:i]+'<!--W-->'+h[i:]
    h=re.sub(r'<script defer src="/_vercel[^>]*></script>','',h); h=re.sub(r'<link rel="(preload|icon|apple-touch-icon|manifest|canonical)"[^>]*>','',h); h=re.sub(r'<meta (property|name)="(og|twitter):[^>]*>','',h); h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    h=re.sub(r'<link rel="stylesheet" href="(/assets/css/[^"?]+)[^"]*">',lambda m:'<style>'+open(R+m[1]).read()+'</style>',h)
    h=re.sub(r'<title>.*?</title>',f'<title>{name}</title><meta name="claude:search" content="Preview of the SOUL agency homepage with the new Flipside Grill card and the new PACTA picture."><meta name="robots" content="noindex">',h,flags=re.S)
    a=h.find('<!--W-->'); b=h.find('</main>'); tail=h[a:b]; tail=re.sub(r' (srcset|data-src-t|data-src-m)="[^"]*"','',tail); tail=re.sub(r'<video.*?</video>','',tail,flags=re.S)
    w=h.find('<section class="work wrap"'); mid=h[w:a]; K=[]; mid=re.sub(r'<video.*?</video>',lambda m:(K.append(m[0]),f'@@V{len(K)-1}@@')[1] if re.search('home-(fs|pa7)',m[0]) else '',mid,flags=re.S)
    mid=re.sub(r'src="[^"]*" srcset="(/assets/img/[^ ]+) 900w[^"]*"',r'src="\1"',mid); mid=re.sub(r' (srcset|data-src-t|data-src-m)="[^"]*"','',mid)
    head=h[:w]; s=head.find('<section class="green wrap"'); sv=re.sub(r' (srcset|data-m)="[^"]*"','',head[s:]); sv=re.sub(r'src="/assets[^"]*"',f'src="{GIF}"',sv); sv=re.sub(r'<video.*?</video>','',sv,flags=re.S); head=head[:s]+sv
    head=re.sub(r'src="(/assets/img/home-8826fd3b73)\.webp[^"]*" srcset="[^"]*"',r'src="\1.webp"',head)
    for n,q in enumerate(K):
        g=re.search(r'home-(fs|pa7)',q)[0]; mm,tt=uri(f'/assets/video/{g}-m.mp4'),uri(f'/assets/video/{g}-t.mp4'); q=re.sub(r'data-src="[^"]*"',f'data-src="{mm}"',q); q=re.sub(r'data-src-m="[^"]*"',f'data-src-m="{mm}"',q); q=re.sub(r'data-src-t="[^"]*"',f'data-src-t="{tt}"',q); mid=mid.replace(f'@@V{n}@@',q)
    h=head+mid+tail+h[b:]
    used='pad-*'; A={os.path.basename(f)[:-5]:uri('/assets/img/'+os.path.basename(f)) for f in ()}
    h=re.sub(r'<script src="(/assets/js/[^"?]+)[^"]*"></script>',lambda m:'<script>'+(f'window.__V="{v}";window.__A={json.dumps(A)};' if 'explore' in m[1] else '')+open(R+m[1]).read().replace('</script','<\\/script')+'</script>',h)
    h=re.sub(r"/assets/(?:img|fonts)/[\w.\-]+\.(?:webp|png|woff2|jpg|svg)(?:\?v=\w+)?",lambda m:uri(m[0]),h)
    h=h.replace('href="/work/flipside"','href="Flipside Grill - case study.html"')
    h=re.sub(r'href="/([^"/][^"]*)?"',lambda m:f'target="_blank" rel="noopener" href="https://www.soulagency.co/{m[1] or ""}"',h)
    h=h.replace('</body>','<div style="position:fixed;left:50%;bottom:14px;translate:-50% 0;z-index:9999;display:flex;gap:4px;padding:5px;border-radius:10px;background:#0B0B0A;font:600 14px/1 Archivo,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.35)" id="pv">'+''.join(f'<a data-w="{n}" href="?why={n}#w" style="padding:12px 16px;border-radius:7px;color:#F6F4EE;text-decoration:none;white-space:nowrap">{t}</a>' for n,t in((1,'1 Sentence'),(2,'2 Centred'),(3,'3 With details')))+'</div><script>(()=>{const v=(/why=([1-4])/.exec(location.search)||[])[1]||"4",a=document.querySelector("#pv [data-w=\\"'+'"+v+"'+'\\"]");a.style.background="#B5EB5B";a.style.color="#0B0B0A";if(location.hash==="#w"){if("scrollRestoration" in history)history.scrollRestoration="manual";addEventListener("load",()=>setTimeout(()=>{const h=document.getElementById("top"),y=h.offsetTop+h.offsetHeight/2.5*1.12;window.__lenis?window.__lenis.scrollTo(y,{duration:1.4,force:true}):scrollTo({top:y,behavior:"smooth"})},500))}})()</script></body>',1)
    h=re.sub(r'(<a data-w="\d"[^>]*>)(\d)( [^<]*)</a>',r'\1\2<span>\3</span></a>',h)
    h=h.replace('</head>','<style>@media(max-width:760px){#pv{left:auto!important;right:14px;translate:none!important}#pv span{display:none}}#pv a span{white-space:pre}</style></head>',1)
    ST='padding:12px 18px;border-radius:7px;color:#F6F4EE;text-decoration:none;white-space:nowrap'
    h=re.sub(r'(<div[^>]*id="pv">)(?:<a data-w.*?</a>)+',lambda m:m[1]+f'<a data-w="4" href="?why=4#w" style="{ST}">Green</a><a data-w="2" href="?why=2#w" style="{ST}">White</a>',h,flags=re.S); assert 'data-w="4"' in h
    f=f'/mnt/user-data/outputs/html/{name}.html'; open(f,'w').write(h); print(f,len(h)//1024,'KB',set(re.findall(r'["\'(](/assets/[^"\')]{4,60})',h)))
