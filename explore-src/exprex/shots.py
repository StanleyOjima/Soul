from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for n,w,h,d in (('hero',1600,1000,2),('new-d',1440,900,2),('new-m',390,874,2)):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=d); g.goto('file:///home/claude/cs/ex/site.html'); g.wait_for_timeout(6000); g.screenshot(path=f'{n}.png'); g.close()
