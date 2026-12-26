from playwright.sync_api import sync_playwright as P
import subprocess,time
p0=subprocess.Popen(['python3','-m','http.server','8822','-d','/home/claude/newco'],stdout=-3,stderr=-3); time.sleep(1)
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1.6); g.goto('http://localhost:8822/'); g.wait_for_timeout(7000); g.screenshot(path='nc-home.png')
p0.kill()
