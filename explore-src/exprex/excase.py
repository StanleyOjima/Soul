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
main=f'''<main class="cs v5 sp cx xpx exx" id="top">
  <section class="v-hero wrap"><div class="in">
    <span class="v-tag"><i></i>ExpreX</span>
    <div class="v-hh"><h1 data-reveal>Step inside before <br class="v-br">it is built</h1>
      <div class="wip" data-reveal><b>In progress</b><i aria-hidden="true"><u></u><u></u><u></u><u></u></i><span>Now: homepage design and build</span></div></div>
    <figure class="sp-hero" style="--r:2400/1350;--rm:1200/1756">{pic('cs-ex-hero','The new ExpreX website on a screen standing inside a wide timber and marble lift',W[0],W[1],'(max-width:900px) 100vw, 96vw','cs-ex-hero-m',1200,1756,1)}</figure>
  </div></section>

  <section class="v-intro wrap i4"><div class="in i4-g">
    <div class="i4-l" data-reveal><span class="i4-lab">Introduction</span><p class="i4-big">ExpreX installs, modernises and maintains elevators in Nigeria. We’re rebuilding their website so a buyer can step into the lift long before one is installed.</p></div>
    <dl class="i4-t" data-reveal><div><dt>Industry</dt><dd>Elevators</dd></div><div><dt>Location</dt><dd>Abuja, Nigeria</dd></div><div><dt>Scope</dt><dd>Website design, 3D, Development</dd></div><div><dt>Year</dt><dd>2026</dd></div><div><dt>Status</dt><dd>In progress</dd></div></dl>
  </div></section>

  <section class="v-sec wrap" id="before"><div class="in">
    {head('01','Before and after','Same company. A stronger first floor.','Drag to compare. The logo stays. The headline is now easy to read, and a quote is one tap away.')}
    <div class="v-grid"><div class="ba v-full" data-reveal style="--p:52%"><div class="ba-in"><div class="ba-n">{pic('cs-ex-ba-new','The new ExpreX homepage: Elevators that move Africa, over a tall glass lift shaft',2200,1375,'(max-width:900px) 100vw, 80vw','cs-ex-ba-new-m',780,1748)}</div><div class="ba-o">{pic('cs-ex-ba-old','The current ExpreX homepage: Africa’s Top Elevators, over a photo of a lift control panel',2200,1375,'(max-width:900px) 100vw, 80vw','cs-ex-ba-old-m',780,1748)}</div><span class="ba-t l">Before</span><span class="ba-t r">After</span>{handle}</div><input type="range" min="0" max="100" step="0.1" value="52" aria-label="Compare the current and new ExpreX homepage"></div></div>
  </div></section>

  <section class="v-sec wrap" id="ride"><div class="in">
    {head('02','The opening','Scroll, and you’re in the lift.','The view pulls back from the shaft, past the timber and the buttons, until the whole lift is standing in front of you.')}
  </div></section>
  <div class="bnd">{lv('ride','The homepage opening: the view moves out of a glass shaft, through the lift, until the whole lift is visible','1440/900','od')}{lv('mride','The homepage opening on a phone','4/5.6','om')}</div>

  <section class="v-sec wrap" id="parts"><div class="in">
    {head('03','Inside the lift','Nothing hidden behind the panels.','The same lift comes apart in three stops: what moves it, what you see, and what keeps you safe.')}
    <div class="v-grid">{full('parts','The lift taken apart in three stops: systems, interiors and safety')}</div>
  </div></section>

  <section class="v-sec wrap" id="products"><div class="in">
    {head('04','Products','Six products, easy to compare.','People, load and speed sit under every elevator, so a buyer can tell which one fits before they call.')}
    <div class="v-grid"><div class="sbs v-full" data-reveal><figure><div class="sb-w o"><img data-lq src="/assets/img/cs-ex-pr-old.webp" width="1440" height="900" alt="The products page on the current site, showing one product at a time" loading="lazy" decoding="async" {lq('cs-ex-pr-old.webp')}></div><figcaption><b>Before</b><span>One at a time, with no numbers.</span></figcaption></figure><figure><div class="sb-w">{lv('prod','The new products section: elevators side by side with people, load and speed under each')}</div><figcaption><b>After</b><span>Side by side, with the numbers underneath.</span></figcaption></figure></div></div>
  </div></section>

  <section class="v-sec wrap" id="plan"><div class="in">
    {head('05','How they work','From site plan to moving lift.','Four steps under one building. The lift inside it keeps running while you read.')}
    <div class="v-grid">{full('plan','The Planned with precision section: a model building at night with a lift moving inside it')}</div>
  </div></section>

  <section class="v-sec wrap" id="phone"><div class="in">
    {head('06','On the phone','The same ride, made for a thumb.','Most buyers will open it on a phone, so the lift, the parts and the doors each have their own phone version.')}
    <div class="v-grid"><div class="v-full cps ex3" data-reveal>{ph('mride','The opening on a phone','The opening')}{ph('mparts','The lift taken apart on a phone','Inside the lift')}{ph('mdoors','The lift doors opening on a phone','The way in')}</div></div>
  </div></section>

  <section class="v-sec wrap" id="doors"><div class="in">
    {head('07','The last stop','The doors open on a conversation.','The page ends in front of a closed lift. Keep scrolling, and it opens on two buttons: get a quote, or call.')}
  </div></section>
  <div class="bnd">{lv('doors','Timber lift doors in a marble wall open on the words Let’s talk about your building','1440/900','od')}{lv('mdoors','The lift doors opening on a phone','4/5.6','om')}</div>

  <section class="v-sec wrap" id="status"><div class="in">
    {head('08','Where it stands','Still going up.','This page will grow with the project.')}
    <ol class="xp-st" data-reveal><li class="now"><em>Happening now</em><b>Homepage</b><span>Desktop and phone, designed and built together.</span></li><li><b>Client review</b><span>ExpreX checks every word, photo and number.</span></li><li><b>Inner pages</b><span>About, Products, Services and Contact.</span></li><li><b>Launch</b><span>Tested, live and ready for enquiries.</span></li></ol>
    <p class="xp-note">This is work in progress and may change before launch. Some photos are placeholders until ExpreX’s own are ready.</p>
    <div class="s-end" data-reveal>
      <h2>Hard to show? Let people step inside.</h2>
      <div><p>If buyers only see how good you are after they meet you, start here.</p>
      {btn}</div>
    </div>
  </div></section>
'''
i=h.index('<main class="cs'); j=h.index('<section class="v-next wrap">'); nx=re.search(r'<a class="v-card" .*?</a>',open(R+'case-relay.html').read() if 0 else open(R+'case-newco.html').read(),re.S)
# next: Vista Craft. reuse whichever page already links to it
import glob
card=None
for f in glob.glob(R+'case-*.html'):
    m=re.search(r'<a class="v-card" href="/work/vista-craft".*?</a>',open(f).read(),re.S)
    if m: card=m[0]
assert card
t=h[j:]; t=re.sub(r'<a class="v-card".*?</a>',lambda m:card,t,1,re.S); hd=h[:i]
D='A look at work in progress: how SOUL is redesigning the website for ExpreX, a Nigerian elevator company, so buyers can step inside the lift before it is built.'
hd=re.sub(r'<title>.*?</title>','<title>ExpreX case study · Website redesign, in progress · SOUL</title>',hd); hd=re.sub(r'((?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+D,hd); hd=hd.replace('Xtra Power: solar, direct from the source','ExpreX: step inside before it is built').replace('/work/xtra-power','/work/exprex'); hd=re.sub(r'cs-xp-og\.jpg(\?v=\w+)?','cs-ex-og.jpg',hd)
hd=hd.replace('.xpx{--ct:#E8EEF7;--cb:#050C28;--cd:#060D2A;--ca:#1D5199;--ce:#1D5199}','.xpx{--ct:#EFE8DF;--cb:#120C08;--cd:#1B120C;--ca:#014E99;--ce:#014E99}').replace('rgba(29,81,153,.16)','rgba(90,56,32,.18)')
hd=hd.replace('</head>','<style>.exx+*,.exx .bnd{--x:0}.exx .bnd .lv.od{aspect-ratio:1440/900!important;height:auto!important;max-height:none!important}.exx .bnd .lv.om{aspect-ratio:4/5.6!important;height:auto!important;max-height:none!important}.exx .bnd .lv video,.exx .bnd .lv .lv-po{object-fit:cover;object-position:50% 50%}</style></head>',1); assert '#014E99' in hd; rest=re.findall(r'xtra[- ]power|Xtra',hd,re.I); print('left over',rest[:5])
s=hd+main+t; open(R+'case-exprex.html','w').write(s); print(len(s),re.findall(r'Xtra|cs-xp',s)[:5])
