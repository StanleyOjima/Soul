from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for w,h,m in((1440,860,0),(390,844,1)):
        g=b.new_context(viewport={'width':w,'height':h},is_mobile=bool(m),has_touch=bool(m)).new_page(); g.goto('file:///mnt/user-data/outputs/html/SOUL homepage - Who we work with, four cards.html'); g.wait_for_timeout(4500)
        for k in(1,2,3,1):
            g.evaluate(f"document.querySelector('.wsw [data-k=\"{k}\"]').click()"); g.wait_for_timeout(2600)
            print(w,k,g.evaluate("()=>{const e=document.querySelector('#who h2'),c=getComputedStyle(e);return [document.querySelector('#who').className,c.display,c.position,c.opacity,c.visibility,c.color,e.offsetHeight,e.outerHTML.slice(0,420)]}"))
