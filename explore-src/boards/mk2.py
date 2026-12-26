import os,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
exec(open('boards2.py').read())
for s in('v2-r6','v2-r3','v2-r4','v2-r5','v2-n3','v2-n5'):
    if not os.path.exists(s+'.png'): Image.open(s+'-t.png').save(s+'.png'); print('temp',s)
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1600,'height':900},device_scale_factor=1.5); g.goto('file:///home/claude/cs/bb/b.html'); g.wait_for_timeout(1800); os.makedirs('out',exist_ok=True)
    for k in 'rn':
        for i in range(1,7): g.locator(f'#{k}{i}').screenshot(path=f'out/{k}{i}.png')
for k,n in(('r','Relay'),('n','NewCo')):
    w,h,q=1600,900,40; o=Image.new('RGB',(2*w+3*q,3*h+4*q),'#000')
    for i in range(6): o.paste(Image.open(f'out/{k}{i+1}.png').convert('RGB').resize((w,h),Image.LANCZOS),(q+i%2*(w+q),q+i//2*(h+q)))
    o.save(f'out/{n} brand boards.jpg',quality=92); o.resize((1100,round(1100*o.height/o.width))).save(f'v-{k}.jpg',quality=90)
