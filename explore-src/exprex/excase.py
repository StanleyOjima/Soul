import re,base64,io
from PIL import Image
R='/home/claude/soul/'; h=open(R+'case-xtra-power.html').read()
def lq(n): im=Image.open(R+'assets/img/'+n).convert('RGB'); r=im.height/im.width; b=io.BytesIO(); im.resize((24,max(6,round(24*r)))).save(b,'webp',quality=40); return 'style="background:url(data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+') center/cover no-repeat"'
def pic(n,alt,w,hh,sizes,m=None,mw=0,mh=0,eager=0):
    s=f'<source media="(max-width:760px)" srcset="/assets/img/{m}.webp" width="{mw}" height="{mh}">' if m else ''
    return f'<picture>{s}<img data-lq src="/assets/img/{n}.webp" srcset="/assets/img/{n}-1200.webp 1200w, /assets/img/{n}.webp {w}w" sizes="{sizes}" width="{w}" height="{hh}" alt="{alt}" '+('fetchpriority="high"' if eager else 'loading="lazy"')+f' decoding="async" {lq(n+".webp")}></picture>'
def lv(k,alt,r='16/10',c='',bg='var(--cb)'): return f'<div class="lv {c}" style="--bg:{bg};--r:{r};--rm:{r}" role="img" aria-label="{alt}"><img data-lq class="lv-po" src="/assets/img/cs-ex-l-{k}-poster.webp" alt="" loading="lazy" decoding="async" {lq(f"cs-ex-l-{k}-poster.webp")}><video muted loop playsinline preload="none" data-src="/assets/video/cs-ex-l-{k}.mp4" data-src-m="/assets/video/cs-ex-l-{k}.mp4"></video></div>'
def head(n,k,t,p): return f'<header class="v-sh2" data-reveal><div class="v2-l"><span class="v2-k"><b>{n}</b>{k}</span><h2>{t}</h2></div><div class="v2-r"><p>{p}</p></div></header>'
def ph(k,alt,cap): return f'<figure class="cp"><div class="pf"><div class="pf-s">{lv(k,alt,"640/1444")}</div><img data-lq class="pf-f" src="/assets/img/phone-frame.webp" width="760" height="1622" alt="" loading="lazy" decoding="async"></div><figcaption>{cap}</figcaption></figure>'
full=lambda k,alt:f'<figure class="cw v-full dk" data-reveal>{lv(k,alt)}</figure>'
handle=re.search(r'<span class="ba-h".*?</span>',h,re.S)[0]; btn=re.search(r'<a class="btn v-btn".*?</a>',h,re.S)[0]
W=Image.open(R+'assets/img/cs-ex-hero.webp').size
band=lambda k,alt,mk=None,malt='':f'<div class="bnd">{lv(k,alt,"1440/900","od" if mk else "")}'+(lv(mk,malt,"4/5.6","om") if mk else '')+'</div>'
mt=lambda n,t,c,x='':f'<figure class="{x}"><img src="/assets/img/cs-ex-mt-{n}.webp" alt="" loading="lazy" decoding="async"><figcaption><b>{t}</b><span>{c}</span></figcaption></figure>'
sec=lambda i,n,k,t,p,b='':f'<section class="v-sec wrap" id="{i}"><div class="in">{head(n,k,t,p)}{b}</div></section>'
nn=lambda d,m:f'<span class="od">{d}</span><span class="om">{m}</span>'
main=f'''<main class="cs v5 sp cx xpx exx" id="top">
  <section class="v-hero wrap"><div class="in">
    <span class="v-tag"><i></i>ExpreX</span>
    <div class="v-hh"><h1 data-reveal>Elevators, shown <br class="v-br">inside and out</h1>
      <div class="wip" data-reveal><b>In progress</b><i aria-hidden="true"><u></u><u></u><u></u><u></u></i><span>Now: homepage, ready for review</span></div></div>
    <figure class="sp-hero" style="--r:2400/1350;--rm:1200/1159">{pic('cs-ex-hero','The new ExpreX website on a laptop, beside the round glass lift that visitors ride through on the page',W[0],W[1],'(max-width:900px) 100vw, 96vw','cs-ex-hero-m',1200,1159,1)}</figure>
  </div></section>

  <section class="v-intro wrap i4"><div class="in i4-g">
    <div class="i4-l" data-reveal><span class="i4-lab">Introduction</span><p class="i4-big">ExpreX installs, modernises and maintains elevators in Nigeria. We’re building them a new website that shows buyers the whole elevator, inside and out.</p></div>
    <dl class="i4-t" data-reveal><div><dt>Industry</dt><dd>Elevators</dd></div><div><dt>Location</dt><dd>Abuja, Nigeria</dd></div><div><dt>Scope</dt><dd>Website design, 3D, Development</dd></div><div><dt>Year</dt><dd>2026</dd></div><div><dt>Status</dt><dd>In progress</dd></div></dl>
  </div></section>

  {sec('ride','01','The opening','It opens inside the elevator.','As you scroll, the view moves back through the doors and past the timber walls and buttons, until you see the whole elevator.')}
  {band('ride','The homepage opening: the view moves out of a glass shaft, through the lift, until the whole lift is visible','mride','The homepage opening on a phone')}

  {sec('before','02','Before and after','Same company. A much stronger first look.','Drag to compare. The logo stays. The headline is easy to read, and a quote is one tap away.',f'''<div class="v-grid"><div class="ba v-full" data-reveal style="--p:52%"><div class="ba-in"><div class="ba-n">{pic('cs-ex-ba-new','The new ExpreX homepage: Elevators that move Africa, over a tall glass lift shaft',2200,1375,'(max-width:900px) 100vw, 80vw','cs-ex-ba-new-m',780,1748)}</div><div class="ba-o">{pic('cs-ex-ba-old','The current ExpreX homepage: Africa’s Top Elevators, over a photo of a lift control panel',2200,1375,'(max-width:900px) 100vw, 80vw','cs-ex-ba-old-m',780,1748)}</div><span class="ba-t l">Before</span><span class="ba-t r">After</span>{handle}<input type="range" min="0" max="100" step="0.1" value="52" aria-label="Compare the current and new ExpreX homepage"></div></div></div>''')}

  <div class="om">{sec('web','03','On a laptop','More room on the big screen.','The shaft fills the view, the products sit in a row and the building stands on its own.',f'''<div class="v-grid"><figure class="cw v-full" data-reveal>{lv('ride','The opening on a laptop')}</figure><figure class="cw v-full" data-reveal>{lv('prod','The products row on a laptop')}</figure><figure class="cw v-full" data-reveal>{lv('plan','The building section on a laptop')}</figure></div>''')}</div>

  {sec('parts',nn('03','04'),'The elevator','See every part of it.','The elevator comes apart as you scroll: the system that moves it, the interior, then the safety parts.')}
  {band('parts','The lift taken apart in three stops: systems, interiors and safety','mparts','The lift taken apart on a phone')}

  {sec('look',nn('04','05'),'The look','Colours from the elevator itself.','Steel, walnut and dark marble set the colours of the whole site, with one clean typeface.',f'''<div class="v-grid"><div class="v-full exm" data-reveal>{mt('cab','The elevator','All the materials together','big')}{mt('steel','Brushed steel','Doors and frame')}{mt('walnut','Walnut','Walls and doors')}{mt('marble','Dark marble','The lobby')}<figure class="ty"><strong aria-hidden="true">Aa</strong><figcaption><b>Switzer</b><span>Elevators that move Africa.</span></figcaption></figure></div></div>''')}

  {sec('products',nn('05','06'),'Products','Six products, easy to compare.','People, load and speed sit under every elevator, so a buyer can see which one fits before they call.',f'''<div class="v-grid"><figure class="cw v-full od" data-reveal>{lv('prod','The products row sliding past: passenger, villa, sightseeing and hospital elevators with their numbers')}</figure><div class="v-full cps om" data-reveal>{ph('mprod','The products row on a phone','Products on the phone')}</div></div>''')}

  {sec('trust',nn('06','07'),'Trust','Clients first, then the numbers.','Each quote sits beside the client’s photo. Under them, the figures are drawn as simple blocks.',f'''<div class="v-grid"><figure class="cw v-full od" data-reveal>{lv('trust','The trust section: two client quotes with portraits, site photos, and three drawn figures')}</figure><div class="v-full cps om" data-reveal>{ph('mtrust','The trust section on a phone','Trust on the phone')}</div></div>''')}

  {sec('plan',nn('07','08'),'How they work','Four steps, one building.','The building rises from its floor plan, the lights come on and the elevator starts moving. ExpreX’s four steps sit underneath.')}
  {band('plan','A building growing from a line drawing into a finished model at night, with a lift moving inside it','mplan','The building section on a phone')}

  {sec('services',nn('08','09'),'Services','Three services, three clear choices.','Installation, modernisation and maintenance each get a photo, one line and their own way to get in touch.',f'''<div class="v-grid"><figure class="cw v-full od" data-reveal>{lv('serv','The services section: three photo cards for installation, modernization and maintenance')}</figure><div class="v-full cps om" data-reveal>{ph('mserv','The services section on a phone','Services on the phone')}</div></div>''')}

  <div class="od">{sec('phone','09','On the phone','Designed again for the phone.','Most buyers will open it on a phone, so every section has its own phone layout.',f'''<div class="v-grid"><figure class="v-p sp-f v-full exph" style="--r:16/9;--rm:4/3.4" data-reveal>{pic('cs-ex-phones','Three phones on stone blocks showing the products, the glass lift and the lift taken apart',2400,1350,'(max-width:900px) 100vw, 96vw')}</figure><div class="v-full cps ex3" data-reveal>{ph('mride','The opening on a phone','The opening')}{ph('mparts','The elevator taken apart on a phone','Every part')}{ph('mdoors','The lift doors opening on a phone','The doors')}</div></div>''')}</div>

  {sec('doors','10','The last stop','It ends with the doors opening.','The page finishes in front of a closed elevator. It opens to show two buttons: get a quote, or call.')}
  {band('doors','Timber lift doors in a marble wall open on the words Let’s talk about your building','mdoors','The lift doors opening on a phone')}

  <section class="v-sec wrap" id="status"><div class="in">
    {head('11','Where it stands','The homepage is ready.','This page will grow with the project.')}
    <ol class="xp-st" data-reveal><li class="now"><em>Happening now</em><b>Homepage</b><span>Desktop and phone, ready for review.</span></li><li><b>Client review</b><span>ExpreX checks every word, photo and number.</span></li><li><b>Inner pages</b><span>About, Products, Services and Contact.</span></li><li><b>Launch</b><span>Tested, live and ready for enquiries.</span></li></ol>
    <p class="xp-note">This is work in progress and may change before launch. Some photos are placeholders, and ExpreX is still confirming the figures.</p>
    <div class="s-end" data-reveal>
      <h2>Good product? Show it properly.</h2>
      <div><p>If your website doesn’t show how good your work is, start here.</p>
      {btn}</div>
    </div>
  </div></section>
'''
i=h.index('<main class="cs'); j=h.index('<section class="v-next wrap">'); nx=re.search(r'<a class="v-card" .*?</a>',open(R+'case-relay.html').read() if 0 else open(R+'case-newco.html').read(),re.S)
# next: Vista Craft. reuse whichever page already links to it
import glob
import shutil,glob as _g; shutil.copy('/home/claude/cs/ex/a/'+[f for f in('sw.woff2',)][0],R+'assets/fonts/ex-switzer.woff2')
card=None
for f in glob.glob(R+'case-*.html'):
    m=re.search(r'<a class="v-card" href="/work/vista-craft".*?</a>',open(f).read(),re.S)
    if m: card=m[0]
assert card
t=h[j:]; t=re.sub(r'<a class="v-card".*?</a>',lambda m:card,t,1,re.S); hd=h[:i]
D='A look at work in progress: how SOUL is redesigning the website for ExpreX, a Nigerian elevator company, so buyers can see the whole elevator, inside and out.'
hd=re.sub(r'<title>.*?</title>','<title>ExpreX case study · Website redesign, in progress · SOUL</title>',hd); hd=re.sub(r'((?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+D,hd); hd=hd.replace('Xtra Power: solar, direct from the source','ExpreX: elevators, shown inside and out').replace('/work/xtra-power','/work/exprex'); hd=re.sub(r'cs-xp-og\.jpg(\?v=\w+)?','cs-ex-og.jpg',hd)
hd=hd.replace('.xpx{--ct:#E8EEF7;--cb:#050C28;--cd:#060D2A;--ca:#1D5199;--ce:#1D5199}','.xpx{--ct:#EFE8DF;--cb:#120C08;--cd:#1B120C;--ca:#014E99;--ce:#014E99}').replace('rgba(29,81,153,.16)','rgba(90,56,32,.18)')
hd=hd.replace('</head>','''<style>
.exm{display:grid;grid-template-columns:1.25fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:8px;aspect-ratio:16/8.6}.exm figure{position:relative;margin:0;overflow:hidden;border-radius:8px;background:#1b120c;color:#fff;min-height:0}.exm .big{grid-row:1/3}.exm img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.exm figcaption{position:absolute;left:clamp(16px,1.8vw,28px);right:16px;bottom:clamp(14px,1.6vw,24px);display:grid;gap:2px;font-size:15px;line-height:1.4;z-index:1}.exm b{font-weight:500;font-size:clamp(18px,1.5vw,23px)}.exm span{color:rgba(255,255,255,.8)}.exm figure:not(.ty)::after{content:"";position:absolute;inset:45% 0 0;background:linear-gradient(transparent,rgba(12,8,5,.72))}.exm .ty{background:#EFE8DF;color:var(--ink)}.exm .ty span{color:var(--ink-2)}@font-face{font-family:ExSw;src:url(/assets/fonts/ex-switzer.woff2) format('woff2');font-display:swap}.exm .ty strong{position:absolute;left:clamp(14px,1.6vw,26px);top:clamp(6px,.8vw,14px);font:400 clamp(90px,10.5vw,190px)/1 ExSw,sans-serif;letter-spacing:-.05em}.exm .ty b,.exm .ty span{font-family:ExSw,sans-serif}
.exph{margin:0}@media(max-width:760px){.exm{grid-template-columns:1fr 1fr;grid-template-rows:auto;aspect-ratio:auto;gap:8px}.exm figure{aspect-ratio:1/1.15}.exm .big{grid-row:auto;grid-column:1/-1;aspect-ratio:1/1.1}.exm .ty strong{font-size:27vw}.exm figcaption{font-size:14px}}
.exx .bnd{--x:0}.exx .bnd .lv.od{aspect-ratio:1440/900!important;height:auto!important;max-height:none!important}.exx .bnd .lv.om{aspect-ratio:4/5.6!important;height:auto!important;max-height:none!important}.exx .bnd .lv video,.exx .bnd .lv .lv-po{object-fit:cover;object-position:50% 50%}</style></head>''',1); assert '#014E99' in hd; rest=re.findall(r'xtra[- ]power|Xtra',hd,re.I); print('left over',rest[:5])
s=hd+main+t; open(R+'case-exprex.html','w').write(s); print(len(s),re.findall(r'Xtra|cs-xp',s)[:5])
