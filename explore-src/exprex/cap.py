import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
w,h,N,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('file:///home/claude/cs/ex/site.html'); g.wait_for_timeout(5000); H=g.evaluate('document.documentElement.scrollHeight')
    print(H,er,g.evaluate('[...document.querySelectorAll("section,footer,main>div")].map(e=>[e.id||e.className,Math.round(e.getBoundingClientRect().top+scrollY),e.offsetHeight])')); ims=[]
    for i in range(N):
        t=(H-h)*i/(N-1); c=g.evaluate('scrollY')
        for k in range(1,6): g.evaluate(f'window.scrollTo({{top:{c+(t-c)*k/5},behavior:"instant"}})'); g.wait_for_timeout(150)
        g.wait_for_timeout(1100); g.screenshot(path='/tmp/q.png'); ims.append((round(t),Image.open('/tmp/q.png').convert('RGB')))
    c=5 if w>1000 else 10; W=460 if w>1000 else 230; hh=round(h*W/w); s=Image.new('RGB',(c*(W+6),-(-N//c)*(hh+6)),'red')
    for i,(t,im) in enumerate(ims): s.paste(im.resize((W,hh)),(i%c*(W+6),i//c*(hh+6)))
    s.save(out); print([t for t,_ in ims])
