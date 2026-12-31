from playwright.sync_api import sync_playwright as P
import base64,json
L=json.load(open('logo.json')); b=lambda f,m:f'data:{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
lg=lambda c1,c2,w,st:f'<svg style="position:absolute;width:{w}px;{st}" viewBox="190 198 580 146"><path fill="{c1}" d="{L["T"]}"/><path fill="{c2}" d="{L["B"]}"/></svg>'
F='<style>@font-face{font-family:M;src:url('+b('bl/mona.ttf','font/ttf')+')}*{margin:0}body{font-family:M;position:relative;overflow:hidden}</style>'
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':2600,'height':1340})
    g.set_content(F+f'<body style="width:2600px;height:1340px;background:#C4F68C"><div style="position:absolute;left:110px;top:36px;font-size:610px;letter-spacing:-.055em;line-height:1;color:#18352C">Wings.</div>'); g.wait_for_timeout(600); g.screenshot(path='tex/bbt.png')
    g.set_content(F+f'<body style="width:2600px;height:1340px;background:#0D1713"><img src="{b("im/f-043.jpg","image/jpeg")}" style="position:absolute;left:0;top:-60px;width:2600px">'+lg('#EEF4E4','#EEF4E4',430,'right:120px;bottom:90px')); g.wait_for_timeout(600); g.screenshot(path='tex/bbb.png')
