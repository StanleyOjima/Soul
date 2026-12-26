exec(open('boards2.py').read())
from playwright.sync_api import sync_playwright as P
import os
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1600,'height':1900},device_scale_factor=1.5); g.goto('file://'+os.path.abspath('b2.html')); g.wait_for_timeout(1200)
    for k in('pic','map'): g.locator('#'+k+' .b').screenshot(path=f'out/r2-{k}.png')
