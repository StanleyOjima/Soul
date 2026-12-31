import re,sys
exec(open('packh.py').read().split("os.makedirs(")[0])
h=open(R+'/case-flipside.html').read(); name='Flipside Grill - case study'
h=re.sub(r'<script defer src="/_vercel[^>]*></script>','',h); h=re.sub(r'<link rel="(preload|icon|apple-touch-icon|manifest|canonical)"[^>]*>','',h); h=re.sub(r'<meta (property|name)="(og|twitter):[^>]*>','',h); h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
h=re.sub(r'<link rel="stylesheet" href="(/assets/css/[^"?]+)[^"]*">',lambda m:'<style>'+open(R+m[1]).read()+'</style>',h)
i=h.index('<main'); j=h.index('</main>'); b=re.sub(r' srcset="/assets[^"]*1200w[^"]*" sizes="[^"]*"','',h[i:j]); h=h[:i]+b+h[j:]
h=re.sub(r'<script (?:defer )?src="(/assets/js/[^"?]+)[^"]*"></script>',lambda m:'<!--S-->' if 0 else '<script>'+open(R+m[1]).read().replace('</script','<\\/script')+'</script>',h)
h=re.sub(r"/assets/(?:img|fonts)/[\w.\-]+\.(?:webp|png|woff2|jpg|svg)(?:\?v=\w+)?",lambda m:uri(m[0]),h)
h=re.sub(r'href="/([^"/][^"]*)?"',lambda m:f'target="_blank" rel="noopener" href="https://www.soulagency.co/{m[1] or ""}"',h)
f=f'/mnt/user-data/outputs/html/{name}.html'; open(f,'w').write(h); print(f,len(h)//1024,'KB',set(re.findall(r'["\'(](/assets/[^"\')]{4,60})',h)))
