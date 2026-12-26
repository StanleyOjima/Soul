from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch()
    g=b.new_context(viewport={'width':1440,'height':860}).new_page(); g.goto('file:///mnt/user-data/outputs/html/SOUL homepage - Who we work with, pick one.html'); g.wait_for_timeout(4000)
    g.evaluate("document.querySelector('.wsw [data-k=\"1\"]').click()")
    for i in range(4):
        g.wait_for_timeout(1500); print(g.evaluate("()=>[...document.querySelectorAll('.wp-p')].map(e=>[getComputedStyle(e).flexGrow,e.offsetWidth,e.className]).concat([[document.querySelector('.wp').offsetWidth,document.querySelector('.wp').getAnimations({subtree:true}).length]])"))
