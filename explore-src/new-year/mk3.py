import re,sys
from playwright.sync_api import sync_playwright as P
lk=open('lockup.svg').read(); lg=lambda c,x='':f'<div class="lg" style="color:{c};{x}">{lk}</div>'
F='/home/claude/soul/assets/fonts/'
css=f'''@font-face{{font-family:Sy;src:url(file://{F}8vIH7w4qzmVxm2BL9G78HEY.woff2);font-weight:400 800}}@font-face{{font-family:Ar;src:url(file://{F}k3kQo8UDI-1M0wlSfdnoLmvDIaI.woff2);font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Sy;font-weight:600;letter-spacing:-.045em;color:#0B0B08}}.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}.lg{{position:absolute;right:72px;bottom:72px;width:168px}}.lg svg{{display:block;width:100%;overflow:visible}}.t{{position:absolute;left:72px;bottom:60px;font-size:50px;line-height:1.08}}'''
sel=lambda x:x+''.join(f'<i style="{a}:-11px;{b}:-11px"></i>' for a in('left','right') for b in('top','bottom'))
cur='<svg class="cu" viewBox="0 0 24 24"><path d="M4 2l6.2 18 2.6-7.4L20 10z" fill="#0B0B08" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>'
T=lambda c,x="Happy<br>New Year.":f'<div class="t" style="color:{c}">{x}</div>'
pg={'tower':'<img class="bg" src="towerg.png">'+T("#fff")+lg("#fff"),'field':'<img class="bg" src="fieldg.png">'+T("#0B0B08")+lg("#0B0B08")}
S=float(sys.argv[1]) if len(sys.argv)>1 else 1
with P() as p:
    b=p.chromium.launch()
    for k,v in pg.items():
        open(f'{k}.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{v}'); g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=S); g.goto(f'file:///home/claude/ny/{k}.html'); g.wait_for_timeout(500); g.screenshot(path=f'o-{k}.png')
from PIL import Image
from PIL import Image
O='/mnt/user-data/outputs/Happy New Year/New set/'
for k,n in {'tower':'3 - Lights on','field':'4 - New ground'}.items(): Image.open(f'o-{k}.png').convert('RGB').save(O+n+'.png',optimize=True)
I=[Image.open(f'o-{k}.png').convert('RGB') for k in('fw','crane','tower','field')]
q=Image.new('RGB',(2*1080+180,2*1350+180),'#D9D6CE')
for a,i in enumerate(I): q.paste(i.resize((1080,1350),Image.LANCZOS),(60+a%2*1140,60+a//2*1410))
q.save(O+'All four.png'); I[0].save(O+'1 - Our logo is the firework.png'); I[1].save(O+'2 - Building 2027.png'); q.resize((1404,1728)).save('/tmp/n.jpg',quality=92)
c=Image.new('RGB',(1640,800)); c.paste(I[2].crop((1200,1900,2000,2700)),(0,0)); c.paste(I[3].crop((1300,1300,2100,2100)),(840,0)); c.save('/tmp/z.jpg',quality=92)
