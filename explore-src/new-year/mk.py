import re,sys
from playwright.sync_api import sync_playwright as P
lk=open('lockup.svg').read(); lg=lambda c,x='':f'<div class="lg" style="color:{c};{x}">{lk}</div>'
F='/home/claude/soul/assets/fonts/'
css=f'''@font-face{{font-family:Sy;src:url(file://{F}8vIH7w4qzmVxm2BL9G78HEY.woff2);font-weight:400 800}}@font-face{{font-family:Ar;src:url(file://{F}k3kQo8UDI-1M0wlSfdnoLmvDIaI.woff2);font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Sy;font-weight:600;letter-spacing:-.045em;color:#0B0B08}}.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}.lg{{position:absolute;right:72px;bottom:72px;width:168px}}.lg svg{{display:block;width:100%;overflow:visible}}.t{{position:absolute;left:72px;bottom:60px;font-size:50px;line-height:1.08}}'''
sel=lambda x:x+''.join(f'<i style="{a}:-11px;{b}:-11px"></i>' for a in('left','right') for b in('top','bottom'))
cur='<svg class="cu" viewBox="0 0 24 24"><path d="M4 2l6.2 18 2.6-7.4L20 10z" fill="#0B0B08" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>'
pg={
'a':f'<img class="bg" src="a.png"><div class="t">Happy<br>New Year.</div>{lg("#0B0B08")}',
'b':f'<img class="bg" src="b.png"><div class="t" style="color:#fff">Happy<br>New Year.</div>{lg("#fff")}',
'c':'<style>body{background:#EDEBE5}</style>'+open('c.svg').read()+'<div class="t">Happy<br>New Year.</div>'+lg('#0B0B08'),
'd':f'''<style>.h{{position:absolute;left:0;right:0;top:430px;text-align:center;font-size:138px;line-height:1.1;letter-spacing:-.055em}}.h span{{display:inline-block;background:#0B0B08;color:#B5EB5B;padding:0 .16em .08em;margin-top:.06em}}</style><img class="bg" src="/home/claude/soul/assets/img/home-light-m.webp"><div class="h">New year.<br>Build a<br><span>better one.</span></div><div class="t" style="font-size:34px;bottom:70px">Happy New Year.</div>{lg("#0B0B08")}'''}
S=float(sys.argv[1]) if len(sys.argv)>1 else 1
with P() as p:
    b=p.chromium.launch()
    for k,v in pg.items():
        open(f'{k}.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{v}'); g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=S); g.goto(f'file:///home/claude/ny/{k}.html'); g.wait_for_timeout(500); g.screenshot(path=f'o-{k}.png')
from PIL import Image
c=Image.new('RGB',(4*500,625),'#777')
for i,k in enumerate('abcd'): c.paste(Image.open(f'o-{k}.png').convert('RGB').resize((490,612)),(i*500,6))
c.save('/tmp/n.jpg',quality=92)
