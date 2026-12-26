import re,base64,json,glob,os,sys
from PIL import Image
R='/home/claude/soul'; MT={'webp':'image/webp','png':'image/png','woff2':'font/woff2','jpg':'image/jpeg','svg':'image/svg+xml'}
GIF='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='
def uri(p):
    p=p.split('?')[0]; f=R+p; return f"data:{MT[p.rsplit('.',1)[1]]};base64,"+base64.b64encode(open(f,'rb').read()).decode() if os.path.exists(f) else GIF
os.makedirs('/mnt/user-data/outputs/html',exist_ok=True)
for v,name in(('2','SOUL homepage - Who we work with, four cards v2'),):
    h=open(R+'/index.html').read()
    S=open('/home/claude/cs/who/sec3.html').read(); i=h.index('<section class="who3'); j=h.index('</section>',i)+10; h=h[:i]+'<!--W-->'+S+h[j:]
    h=re.sub(r'<script defer src="/_vercel[^>]*></script>','',h); h=re.sub(r'<link rel="(preload|icon|apple-touch-icon|manifest|canonical)"[^>]*>','',h); h=re.sub(r'<meta (property|name)="(og|twitter):[^>]*>','',h); h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    h=re.sub(r'<link rel="stylesheet" href="(/assets/css/[^"?]+)[^"]*">',lambda m:'<style>'+open(R+m[1]).read()+'</style>',h)
    h=re.sub(r'<title>.*?</title>',f'<title>{name}</title><meta name="claude:search" content="Preview of the SOUL agency homepage with two card designs for the Who we work with section, new gallery pictures and client photos in the testimonials."><meta name="robots" content="noindex">',h,flags=re.S)
    a=h.find('<!--W-->'); b=h.find('</main>'); tail=h[a:b]; tail=re.sub(r' (srcset|data-src-t|data-src-m)="[^"]*"','',tail); tail=re.sub(r'<video.*?</video>','',tail,flags=re.S)
    w=h.find('<section class="work wrap"'); mid=h[w:a]; mid=re.sub(r'<video.*?</video>','',mid,flags=re.S)
    mid=re.sub(r'src="[^"]*" srcset="(/assets/img/[^ ]+) 900w[^"]*"',r'src="\1"',mid); mid=re.sub(r' (srcset|data-src-t|data-src-m)="[^"]*"','',mid)
    head=h[:w]; s=head.find('<section class="green wrap"'); sv=re.sub(r' (srcset|data-m)="[^"]*"','',head[s:]); sv=re.sub(r'src="/assets[^"]*"',f'src="{GIF}"',sv); sv=re.sub(r'<video.*?</video>','',sv,flags=re.S); head=head[:s]+sv
    head=re.sub(r'src="(/assets/img/home-8826fd3b73)\.webp[^"]*" srcset="[^"]*"',r'src="\1.webp"',head)
    h=head+mid+tail+h[b:]
    used='pad-*'; A={os.path.basename(f)[:-5]:uri('/assets/img/'+os.path.basename(f)) for f in (glob.glob(f'{R}/assets/img/set-*.webp') if v=='2' else [f'{R}/assets/img/set-wall.webp'])}
    h=re.sub(r'<script src="(/assets/js/[^"?]+)[^"]*"></script>',lambda m:'<script>'+(f'window.__V="{v}";window.__A={json.dumps(A)};' if 'explore' in m[1] else '')+open(R+m[1]).read().replace('</script','<\\/script')+'</script>',h)
    h=re.sub(r"/assets/(?:img|fonts)/[\w.\-]+\.(?:webp|png|woff2|jpg|svg)(?:\?v=\w+)?",lambda m:uri(m[0]),h)
    h=re.sub(r'href="/([^"/][^"]*)?"',lambda m:f'target="_blank" rel="noopener" href="https://www.soulagency.co/{m[1] or ""}"',h)
    h=h.replace('</head>','</head>',1)
    f=f'/mnt/user-data/outputs/html/{name}.html'; open(f,'w').write(h); print(f,len(h)//1024,'KB',set(re.findall(r'["\'(](/assets/[^"\')]{4,60})',h)))
