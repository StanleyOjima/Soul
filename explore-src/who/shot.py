from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    o=Image.new('RGB',(1010,1860),'#888'); M=Image.new('RGB',(1960,860),'#888')
    for w,h,m in((1440,860,0),(390,844,1)):
        g=b.new_context(viewport={'width':w,'height':h},is_mobile=bool(m),has_touch=bool(m)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('file:///mnt/user-data/outputs/html/SOUL homepage - Who we work with, three ideas.html'); g.wait_for_timeout(4500)
        for k in(1,2,3):
            g.evaluate(f"document.querySelector('.wsw [data-k=\"{k}\"]').click()"); g.wait_for_timeout(2600)
            if k==2: g.evaluate("document.querySelectorAll('.wb-r')[1].click()"); g.wait_for_timeout(3300)
            H=g.evaluate(f"document.getElementById('who{k}').offsetHeight"); print(w,k,H,g.evaluate('document.documentElement.scrollWidth'))
            g.screenshot(path=f'who/s{k}{"m" if m else "d"}.png'); im=Image.open(f'who/s{k}{"m" if m else "d"}.png').convert('RGB')
            if m: M.paste(im,((k-1)*400,0))
            else: o.paste(im.resize((1010,603)),(0,(k-1)*620))
        g.evaluate("document.querySelector('.wsw [data-k=\"1\"]').click()"); g.wait_for_timeout(800)
        g.evaluate("()=>{const y=document.getElementById('testimonials').getBoundingClientRect().top+scrollY;window.__lenis?window.__lenis.scrollTo(y,{immediate:true,force:true}):scrollTo(0,y)}"); g.wait_for_timeout(2000); g.screenshot(path='who/f.png'); im=Image.open('who/f.png').convert('RGB')
        if m: M.paste(im,(1200,0))
        else: im.save('who/td.png')
        print(er)
    o.save('who/d.jpg',quality=90); M.save('who/m.jpg',quality=90)
