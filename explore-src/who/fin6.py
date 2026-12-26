from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch()
    for w,h,m in((1440,860,0),(390,1240,1)):
        g=b.new_context(viewport={'width':w,'height':h},is_mobile=bool(m),has_touch=bool(m)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('file:///mnt/user-data/outputs/html/SOUL homepage - Who we work with, new photos.html'); g.wait_for_timeout(4500)
        g.evaluate("()=>{const y=document.getElementById('wp').getBoundingClientRect().top+scrollY-120;window.__lenis?window.__lenis.scrollTo(y,{immediate:true,force:true}):scrollTo(0,y)}"); g.wait_for_timeout(1500); L=[]
        for s,f in(('n','c'),('n','b'),('m','c')):
            g.evaluate(f"document.querySelector('.wsw [data-s={s}]').click();document.querySelector('.wsw [data-f={f}]').click()")
            for i in range(4):
                g.evaluate(f"document.querySelectorAll('.wp-p')[{i}].click()"); g.wait_for_timeout(2300); g.screenshot(path='who/f.png'); im=Image.open('who/f.png').convert('RGB'); L.append(im.crop((0,100,w,h-(130 if not m else 0))))
        n=1000 if not m else 240; L=[x.resize((n,x.height*n//w)) for x in L]
        o=Image.new('RGB',((4 if m else 2)*(n+8),(3 if m else 6)*(L[0].height+8)))
        for i,x in enumerate(L): o.paste(x,(i%(4 if m else 2)*(n+8),i//(4 if m else 2)*(x.height+8)))
        o.save(f'who/p{m}.jpg',quality=90); print(er,g.evaluate('document.documentElement.scrollWidth'))
