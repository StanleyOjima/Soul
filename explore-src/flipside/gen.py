import json,re,html
from PIL import Image
R='/home/claude/soul/'; I=R+'assets/img/'; L=json.load(open('/home/claude/fs/logo.json'))
src=open(R+'case-pacta.html').read()
A='<path d="M2 8h11M9 3.5 13.5 8 9 12.5"/>'
btn=re.search(r'<a class="btn v-btn"[^>]*>.*?(<svg.*?</svg>)</a>',src,re.S)[1]; arr=re.search(r'<div class="vc-f">.*?<i>(<svg.*?</svg>)</i>',src,re.S)[1]
def sz(n): return Image.open(I+n).size
def img(n,alt,m=None,cls='',sizes='100vw',load='lazy',ss=True):
    w,h=sz(f'cs-fs-{n}.webp'); import os
    s=f' srcset="/assets/img/cs-fs-{n}-1200.webp 1200w, /assets/img/cs-fs-{n}.webp {w}w" sizes="{sizes}"' if ss and os.path.exists(I+f'cs-fs-{n}-1200.webp') else ''
    t=f'<img src="/assets/img/cs-fs-{n}.webp"{s} width="{w}" height="{h}" alt="{html.escape(alt)}" loading="{load}" decoding="async"'+(' fetchpriority="high"' if load=='eager' else '')+'>'
    if m: mw,mh=sz(f'cs-fs-{m}.webp'); return f'<picture><source media="(max-width:760px)" srcset="/assets/img/cs-fs-{m}.webp" width="{mw}" height="{mh}">{t}</picture>'
    return t
def bleed(n,alt,m=None,r='16/9',rm='1/1'): return f'<figure class="v-full fs-bleed" style="--r:{r};--rm:{rm}" data-reveal>{img(n,alt,m)}</figure>'
def fr(n,alt,m=None,r='16/9',rm=None,sizes='96vw',c=''): return f'<figure class="v-full fs-f {c}" style="--r:{r};--rm:{rm or r}" data-reveal>{img(n,alt,m,sizes=sizes)}</figure>'
def cell(n,alt,c=''): return f'<figure class="fs-cv {c}">{img(n,alt,sizes="(max-width:760px) 100vw, 50vw")}</figure>'
def head(k,t,h,p): return f'<header class="v-sh2" data-reveal><div class="v2-l"><span class="v2-k"><b>{k}</b>{t}</span><h2>{h}</h2></div><div class="v2-r"><p>{p}</p></div></header>'
LG=lambda a,b,g=None:f'<svg class="fs-lg" viewBox="190 198 580 {150 if g else 146}" aria-hidden="true"><path fill="{a}" d="{L["T"]}"/><path fill="{b}" d="{L["B"]}"/>'+(f'<path fill="{g}" d="{L["G"]}"/>' if g else '')+'</svg>'
C,Li,M,K,E='#18352C','#C4F68C','#EEF4E4','#0D1713','#F47A35'
sym=lambda a,b:f'<svg viewBox="738 164 188 168" aria-hidden="true"><path fill="{a}" d="{L["S"][3]}"/><path class="lo" fill="{b}" d="{L["S"][4]}"/></svg>'
boards=['The Flipside symbol in three dimensions over hot coals','Worth the smoke: chicken on a charcoal grill at dusk','The Flipside logo as a sunlit sign','The symbol turning over in five colours. Good on both sides.','Flipside boxes, a box of wings and a cup','4 steps, one flip: you order, on the grill, flipped, at your door']
pages=''.join(f'<li><img src="/assets/img/cs-fs-g-{i:02d}.webp" width="640" height="360" alt="" loading="lazy" decoding="async"></li>' for i in range(1,23)); pages2=''.join(f'<li><img src="/assets/img/cs-fs-g-{i:02d}.webp" width="640" height="360" alt="" loading="lazy" decoding="async"></li>' for i in range(23,44))
mq=lambda p,c:f'<div class="fs-mq {c}"><ul>{p}</ul><ul aria-hidden="true">{p}</ul></div>'
main=f'''<main class="cs v5 fs" id="top">
  <section class="v-hero wrap"><div class="in">
    <span class="v-tag"><i></i>Flipside Grill</span>
    <div class="v-hh"><h1 data-reveal>A grill brand, good <br class="v-br">on both&nbsp;sides</h1></div>
    <figure class="fs-hero">{img('hero','An open dark green Flipside box of grilled wings on bright lime, with a box of loaded fries beside it','hero-m',load='eager')}</figure>
  </div></section>

  <section class="v-intro wrap i4"><div class="in i4-g">
    <div class="i4-l" data-reveal><span class="i4-lab">Introduction</span><p class="i4-big">We built the identity for Flipside Grill, a grill serving wings, shawarma, jerk chicken and loaded fries.</p></div>
    <dl class="i4-t" data-reveal><div><dt>Industry</dt><dd>Food and drink</dd></div><div><dt>Location</dt><dd>Nigeria</dd></div><div><dt>Scope</dt><dd>Logo, Identity system, Packaging, Brand book</dd></div><div><dt>Year</dt><dd>2026</dd></div></dl>
  </div></section>

  <section class="wrap fs-boards-s"><div class="in"><div class="fs-boards">{''.join(f'<figure data-reveal>{img(f"b{i+1}",a,sizes="(max-width:760px) 100vw, 50vw",ss=False)}</figure>' for i,a in enumerate(boards))}</div></div></section>

  <section class="v-sec wrap fs-mist" id="idea"><div class="in">
    {head('01','The idea','Cut once, then flipped.','Good grilling is all in the flip. So we cut the name once, at the lean of a grill bar, and slid the lower half across.')}
    <div class="v-grid">
      <div class="v-full fs-cut" data-cut>
        <svg viewBox="150 176 660 196" role="img" aria-label="The word flipside, cut once on a slant, with its lower half sliding across"><path class="hi" d="{L['T']}"/><path class="lo" d="{L['B']}"/><line x1="170" y1="352" x2="800" y2="222.7"/></svg>
        <button type="button" class="fs-again">Flip it again</button>
      </div>
      {fr('cut','Two long boxes, one dark green and one lime, meeting along the cut so the word flipside runs across both','',r='16/9')}
    </div>
  </div></section>

  <section class="v-sec wrap fs-dark" id="logo"><div class="in">
    {head('02','Logo and symbol','Four bars, one cut.','The symbol is a grill seen from above, cut to a circle and flipped the same way as the name. It reads at 20 pixels, and on a building.')}
    <div class="v-grid">
      <div class="v-full fs-steps" data-reveal>
        <div><svg viewBox="37 157 181 181" aria-hidden="true"><path d="{L['S'][0]}"/></svg><b>The grill</b></div>
        <div><svg viewBox="272 157 181 181" aria-hidden="true"><path d="{L['S'][1]}"/></svg><b>The mark</b></div>
        <div><svg viewBox="506 157 181 181" aria-hidden="true"><path d="{L['S'][2]}"/><line x1="502" y1="267" x2="692" y2="228"/></svg><b>The cut</b></div>
        <div><svg viewBox="741 157 181 181" aria-hidden="true"><path d="{L['S'][3]}"/><path d="{L['S'][4]}"/></svg><b>The flip</b></div>
      </div>
      <div class="v-full fs-two" data-reveal>{cell('pin','A dark green enamel pin with the Flipside symbol on a green canvas jacket')}{cell('round','A round Flipside sign on a building against a blue sky')}</div>
      <div class="v-full fs-ways" data-reveal role="img" aria-label="The logo in six colourways, the last one over hot coals">
        <div style="background:{Li}">{LG(C,C,C)}</div><div style="background:{M}">{LG(C,C,C)}</div><div style="background:#21473B">{LG(M,Li,M)}</div>
        <div style="background:{E}">{LG(K,K,K)}</div><div style="background:{K}">{LG(M,M,M)}</div><div class="hot">{LG(M,M,M)}</div>
      </div>
    </div>
  </div></section>

  <section class="v-sec wrap" id="colour"><div class="in">
    {head('03','Colour and type','Char, lime and a little ember.','Dark green and lime split the brand in half. Ember is the heat, so it stays small. Mona Sans does all the talking.')}
    <div class="v-grid">
      <div class="v-full fs-pal" data-reveal role="img" aria-label="The palette as slanted bars: Char, Lime, Mist and Ember on Coal"><div><i class="c1"><b>Char</b><span>#18352C</span></i><i class="c2"><b>Lime</b><span>#C4F68C</span></i><i class="c3"><b>Mist</b><span>#EEF4E4</span></i><i class="c4"><b>Ember</b><span>#F47A35</span></i></div><em>Coal #0D1713</em></div>
      <div class="v-full fs-two w" data-reveal>{cell('bottles','Three sauce bottles: Both sides in dark green, Cool side in lime and Hot side in ember')}
        <figure class="fs-cv fs-type" role="img" aria-label="Mona Sans, the brand typeface"><span class="aa" aria-hidden="true">Aa</span><strong>Mona Sans</strong><p>Smell that? Wings, fries and jerk chicken, both sides.</p></figure></div>
      {bleed('split','Wings on one side and loaded fries on the other in one long box, split along the brand angle',r='16/9',rm='16/9')}
    </div>
  </div></section>

  <section class="v-sec wrap fs-lime" id="packaging"><div class="in">
    {head('04','Packaging','Made to be opened.','Boxes, bags, tubs and cups all come from the same few bars, so an order looks like Flipside before the lid comes up.')}
    <div class="v-grid">
      {fr('flat','The packaging family laid flat: boxes in dark green and lime, a sauce tub, a patterned box and a bag')}
      <div class="v-full fs-two" data-reveal>{cell('bag','A dark green paper bag with the symbol on a doorstep')}{cell('cup','An iced cup wrapped in the grill bars, with fresh lime')}</div>
      {fr('toast','Two shawarma wraps in dark green Flipside paper: Both sides, toasted','toast-m',rm='1200/731')}
    </div>
  </div></section>

  <section class="v-sec wrap" id="world"><div class="in">
    {head('05','Brand in the world','Easy to spot, hard to pass.','One big photo of the food and one short line. The same rule works on a pavement board, a bus stop and a truck.')}
    <div class="v-grid">
      {bleed('truck','A food truck painted dark green and lime with the Flipside logo along its side',rm='16/9')}
      <div class="v-full fs-two" data-reveal>{cell('hang','A hanging Flipside sign by a dark doorway')}{cell('tote','A dark green tote bag with the symbol in the sun')}</div>
      {fr('board','A pavement board: Smell that? above a photo of wings',rm='4/3')}
      <div class="v-full fs-two" data-reveal>{cell('cap','A dark green cap with the symbol on a wooden stool')}{cell('apron','A dark green apron with the Flipside logo hanging in a kitchen')}</div>
      {bleed('bus','A bus stop poster in lime: Wings.','bus-m',rm='1/1')}
      {fr('menu','Four posters: Wings, Shawarma, Fries and Jerk',rm='16/9')}
    </div>
  </div></section>

  <section class="v-sec wrap fs-dark" id="voice"><div class="in">
    {head('06','Voice','Two sides to how it talks.','Short and a bit cheeky when we want people hungry. Short and exact once they have ordered.')}
    <div class="v-grid">
      <div class="v-full fs-voice" data-reveal><div class="h"><span>Hot side</span><p>Smell that?</p><p>Open.</p><p>That good.</p><p>Bring napkins.</p></div><div class="c"><span>Cool side</span><p>Got it.</p><p>On the grill now.</p><p>Rider has left.</p><p>Wings are finished. Sorry.</p></div></div>
      {fr('order','Ordering on a phone: One photo. One choice. One button.','order-m',r='2560/1330',rm='1200/1064')}
    </div>
  </div></section>

  <section class="v-sec wrap" id="book"><div class="in">
    {head('07','The brand book','Everything in one book.','The logo, colours, type, photos, voice, packaging and signs, in 43 pages, so the brand stays the same whoever is using it.')}
  </div>
    <div class="fs-book" role="img" aria-label="The 43 pages of the Flipside Grill brand book">{mq(pages,'r1')}{mq(pages2,'r2')}</div>
  <div class="in">
    <div class="s-end" data-reveal>
      <h2>From a name to a brand with taste.</h2>
      <div><p>We gave a new grill a logo, a look, a voice and packaging it can start using on day one. If you’re opening something of your own, start here.</p>
      <a class="btn v-btn" href="/contact?door=build"><span>Build or improve a business</span>{btn}</a></div>
    </div>
  </div></section>

  <section class="v-next wrap"><div class="in">
    <span class="v-tag"><i></i>Other work</span>
    <h2 class="v-nh">Next project</h2>
    <a class="v-card" href="/work/pacta" data-reveal>
      <figure><img src="/assets/img/work-pa-sphere-1440.webp" alt="The PACTA mark built from solid blocks on orange, with one block lit" loading="lazy" decoding="async"></figure>
      <div class="vc-t"><h3>One mark for Africa’s technology alliance</h3><p>PACTA</p>
        <div class="vc-f"><span class="v-lab">Expertise</span><ul><li>Branding</li><li>Logo</li><li>Guidelines</li></ul><i>{arr}</i></div></div>
    </a>
  </div></section>

'''
css=open('/home/claude/fs/fs.css').read()
s=src; s=s[:s.index('<main')]+main+s[s.index('</main>'):]
i=s.index('<style id="pa2">'); j=s.index('</style>',i)+8; s=s[:i]+'<style id="fs1">\n'+css+'</style>'+s[j:]
s=re.sub(r'<script defer src="/assets/js/pa\.js[^>]*></script>','<script defer src="/assets/js/fs.js"></script>',s)
T='Flipside Grill case study · Brand identity and packaging · SOUL'; D='How SOUL built the brand for Flipside Grill: a logo cut once and flipped, a symbol made of four grill bars, packaging, signs, a voice and a 43-page brand book.'
s=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',s); s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+D,s)
s=re.sub(r'(property="og:title" content=")[^"]*',lambda m:m[1]+'Flipside Grill: a brand that is good on both sides',s); s=re.sub(r'(property="og:description" content=")[^"]*',lambda m:m[1]+'A logo cut once and flipped, grill-bar packaging, signs and a 43-page brand book. A SOUL case study.',s)
s=re.sub(r'cs-pa-og\.jpg(\?v=\w+)?','cs-fs-og.jpg',s); s=s.replace('soulagency.co/work/pacta','soulagency.co/work/flipside')
open(R+'case-flipside.html','w').write(s); print(len(s),[m for m in set(re.findall(r'cs-pa-[\w-]+',s))])
