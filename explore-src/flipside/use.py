import re,base64,io,glob
from PIL import Image
R='/home/claude/soul/'; I=R+'assets/img/'
h=Image.open('n-w3.png').convert('RGB')
for w,q in((1440,84),(900,82)): h.resize((w,round(w*2029/2160)),Image.LANCZOS).save(I+f'work-pa-tiles-{w}.webp',quality=q,method=6)
b=io.BytesIO(); h.resize((24,23)).save(b,'webp',quality=40); lq='background:url(data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+') center/cover no-repeat'
alt='PACTA’s fifteen focus areas as solid black tiles, with Cybersecurity lit in orange'
for f in glob.glob(R+'*.html'):
    s=open(f).read(); o=s
    s=re.sub(r'<img[^>]*work-pa-sphere[^>]*>',lambda m:re.sub(r'alt="[^"]*"',f'alt="{alt}"',re.sub(r'background:url\([^)]*\) center/cover no-repeat',lq,re.sub(r'work-pa-sphere-(\d+)\.webp(\?v=\w+)?',r'work-pa-tiles-\1.webp',m[0]))),s)
    s=re.sub(r'home-pa5(-[mt])?\.mp4(\?v=\w+)?',lambda m:f'home-pa6{m[1] or ""}.mp4',s)
    if s!=o: open(f,'w').write(s); print(f,len(re.findall('work-pa-tiles',s)))
