import re,io,base64,subprocess
from PIL import Image
subprocess.run(['python3','/home/claude/cs/solo.py'],check=True,cwd='/home/claude/cs'); 
import glob,os
src='/mnt/user-data/outputs/html/SOUL homepage - round 9.html'; h=open(src).read()
def pv(f,box=None,fx=.5):
    m=Image.open(f).convert('RGB')
    if box: W,H=m.size; m=m.crop((int(W*box[0]),int(H*box[1]),int(W*box[2]),int(H*box[3])))
    m.thumbnail((900,900)); b=io.BytesIO(); m.save(b,'webp',quality=80); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
A='/home/claude/soul/assets/img/'
P=[pv(A+'home-8826fd3b73-1440.webp'),pv(A+'set-1.webp',(.5,.05,1,.95)),pv(A+'home-9c88613798.webp'),pv(A+'set-3.webp',(.5,.05,1,.95)),pv(A+'set-2.webp',(.5,.05,1,.95)),pv(A+'set-4.webp',(.5,.05,1,.95))]
import json
wall=pv(A+'set-1.webp',(.02,.0,.40,.99))
h=re.sub(r'<link[^>]*nav\.css[^>]*>','',h); h=re.sub(r'<script>\(\(\)=>\{if\(/(?:(?!</script>).)*?const nl=(?:(?!</script>).)*</script>','',h,count=1,flags=re.S); assert 'const nl=document' not in h
h=h.replace('</head>','<style>:root{--wall:url('+wall+')}'+open('/home/claude/cs/menu/m.css').read()+'</style></head>',1).replace('</body>','<script>window.__P='+json.dumps(P)+'</script><script>'+open('/home/claude/cs/menu/m.js').read()+'</script></body>',1)
h=re.sub(r'<title>.*?</title>','<title>SOUL homepage final</title>',h,count=1)
os.remove(src); f='/mnt/user-data/outputs/html/SOUL homepage final.html'; open(f,'w').write(h); print(len(h)//1024,'KB')
