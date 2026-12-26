from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch()
    for w,h,m in((1440,1300,0),(390,1300,1)):
        g=b.new_context(viewport={'width':w,'height':h},is_mobile=bool(m),has_touch=bool(m)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('file:///mnt/user-data/outputs/html/SOUL homepage - Who we work with, pick one.html'); g.wait_for_timeout(4500); L=[]
        for k,f in((1,'wb'),(1,'wf'),(2,'wc'),(2,'wf'),(3,'wb'),(3,'wf')):
            g.evaluate(f"document.querySelector('.wsw [data-k=\"{k}\"]').click();document.querySelector('.wsw [data-f={f}]').click()"); g.wait_for_timeout(2500); g.screenshot(path='who/f.png'); L.append(Image.open('who/f.png').convert('RGB'))
        n=1000 if not m else 330; L=[x.resize((n,x.height*n//w)) for x in L]; c=2 if not m else 6
        o=Image.new('RGB',(c*(n+8),(6//c)*(L[0].height+8)))
        for i,x in enumerate(L): o.paste(x,(i%c*(n+8),i//c*(x.height+8)))
        o.save(f'who/fin{m}.jpg',quality=88); print(er)
