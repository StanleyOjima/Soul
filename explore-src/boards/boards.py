import re
logo=open('/home/claude/soul/assets/img/cs-rl-logo-ice.svg').read()
def rl(c1,c2,u): return logo.replace('#DAF3F3',c1).replace('#63AAAB',c2).replace('rp','r'+u).replace('<svg ','<svg class="lg" ')
def nm(sq,bar): return f'<svg class="mk" viewBox="0 0 100 100"><rect width="100" height="100" rx="6" fill="{sq}"/><rect x="45" y="0" width="10" height="68" fill="{bar}"/></svg>'
css='''@font-face{font-family:G;src:url(nc-geist-400.woff2);font-weight:400}@font-face{font-family:G;src:url(nc-geist-500.woff2);font-weight:500}@font-face{font-family:M;src:url(nc-plex-mono-400.woff2)}
*{box-sizing:border-box;margin:0}body{background:#000;width:1600px;font-family:G;color:#F4F8F8;-webkit-font-smoothing:antialiased}
.b{position:relative;width:1600px;height:900px;overflow:hidden;background:#000}.b>*{position:absolute}.bg{inset:0;width:100%;height:100%;object-fit:cover}
.rl{--k:#021F1F;--k2:#023433;--a:#63AAAB;--i:#DAF3F3;--p:#8FE0E0}.nc{--k:#0B1A1B;--k2:#162F31;--a:#73D199;--i:#E3EFE5;--p:#73D199}
.lg{height:46px;width:auto;display:block}.mk{height:46px;width:46px;display:block}.nw{display:flex;align-items:center;gap:16px;font-weight:500;letter-spacing:.17em;font-size:21px;white-space:nowrap}
.line{left:64px;right:64px;top:50%;transform:translateY(-50%);display:flex;align-items:center;justify-content:space-between;font-size:19px}
.line .y{font-size:58px;letter-spacing:-.05em}.sq{display:inline-block;width:10px;height:10px;background:var(--p);margin-right:14px}.rl .sq{border-radius:5px;width:18px}
.sent{left:0;right:0;top:50%;transform:translateY(-50%);display:flex;justify-content:center;align-items:center;gap:44px;font-size:72px;letter-spacing:-.045em;white-space:nowrap}
.sent svg{height:50px}
.s{font-size:28px;line-height:1.22;letter-spacing:-.02em}
.t{font-size:16px}.mu{opacity:.62}
h2{font-weight:500;letter-spacing:-.045em;line-height:.98}'''
def patt(kind):
    d='<defs>'; o=''
    for g in range(3):
        op=[1,.55,.26][g]
        for k in range(5):
            i=g*5+k
            if kind=='rl':
                x=300+g*430+k*50; e=f'<g transform="translate({x} 400) rotate(24)"><rect x="-128" y="-330" width="256" height="660" rx="128" fill="url(#q{kind}{g})" stroke="#63AAAB" stroke-opacity="{.75*op}" stroke-width="1.2"/></g>'
            else:
                x=130+g*478+k*62; h=300+ i*30; h=640; e=f'<rect x="{x}" y="{90+(4-k)*34}" width="150" height="{620-(4-k)*34}" fill="url(#q{kind}{g})" stroke="#73D199" stroke-opacity="{.7*op}" stroke-width="1.2"/>'
            o=e+o if kind=='rl' else o+e
        c='#4FA3A4' if kind=='rl' else '#3FA56C'; k0='#021F1F' if kind=='rl' else '#0B1A1B'
        d+=f'<radialGradient id="q{kind}{g}" cx=".5" cy=".55" r=".62"><stop offset="0" stop-color="{k0}"/><stop offset=".45" stop-color="{k0}" stop-opacity=".96"/><stop offset="1" stop-color="{c}" stop-opacity="{op}"/></radialGradient>'
    ys=(98,400) if kind=='rl' else (90,400)
    return f'<svg class="bg" viewBox="0 0 1600 900">{d}</defs>{o}'+''.join(f'<path d="M90 {y}H1510" stroke="#fff" stroke-opacity=".28" stroke-dasharray="9 9"/>' for y in ys)+'</svg>'
def chart(kind):
    L=['Booked','Rider found','Paid','On the way','At the door','Delivered'] if kind=='rl' else ['Users','Coverage','Use','Approvals','Timeline']
    n=len(L); per=3 if kind=='rl' else 4; tot=n*per; W=1468; g=22; w=(W-g*(tot-1))/tot; o=''; base=742
    for i in range(tot):
        s=i//per+1; H=70+ (s/n)*330 ; r=w/2 if kind=='rl' else 0
        o+=f'<rect x="{66+i*(w+g):.1f}" y="{base-H:.1f}" width="{w:.1f}" height="{H:.1f}" rx="{r:.1f}" fill="url(#{kind}c{"L" if s==n else ""})"/>'
    a,b=('#63AAAB','#DAF3F3') if kind=='rl' else ('#3FA56C','#D6F5E2')
    df=f'<linearGradient id="{kind}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}" stop-opacity=".12"/><stop offset=".45" stop-color="{b}" stop-opacity=".92"/><stop offset=".62" stop-color="{a}" stop-opacity=".85"/><stop offset="1" stop-color="{a}" stop-opacity=".05"/></linearGradient><linearGradient id="{kind}cL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{b}"/><stop offset=".6" stop-color="{a}"/><stop offset="1" stop-color="{a}" stop-opacity=".12"/></linearGradient>'
    lab=''.join(f'<text x="{66+i*per*(w+g):.1f}" y="792" fill="#fff" fill-opacity=".7" font-family="G" font-size="17">{t}</text>' for i,t in enumerate(L))
    return f'<svg class="bg" viewBox="0 0 1600 900"><defs>{df}</defs>{o}<path d="M66 756H1534" stroke="#fff" stroke-opacity=".3"/>{lab}</svg>'
def data(kind,tag,big,sub,txt,tri,foot):
    t=''.join(f'<div><div style="font-size:36px;letter-spacing:-.04em">{a}</div><div class="mu" style="font-size:14px;margin-top:5px;width:150px;line-height:1.3">{b}</div></div>' for a,b in tri)
    nm_='Relay' if kind=='rl' else 'NewCo Solutions'
    return f'<div class="b" style="background:var(--k)">{chart(kind)}<div class="t" style="left:66px;top:50px;font-size:14px;letter-spacing:.02em"><span class="sq" style="margin-right:12px;height:8px;width:{"16px" if kind=="rl" else "8px"}"></span>{tag}</div><div class="t mu" style="right:66px;top:50px;font-size:14px">{nm_} · Brand identity</div><div style="left:58px;top:88px;font-size:150px;letter-spacing:-.07em;line-height:1">{big}</div><svg style="left:66px;top:262px" width="480" height="14"><path d="M0 7H474" stroke="#fff"/><circle cx="474" cy="7" r="6" fill="#fff"/></svg><div style="left:66px;top:294px;font-size:20px">{sub}</div><div style="left:900px;top:100px;width:634px;font-size:25px;line-height:1.28;letter-spacing:-.018em">{txt}</div><div style="left:900px;top:232px;display:flex;gap:56px">{t}</div><div class="mu" style="left:66px;bottom:36px;font-size:13px">{foot}</div><div class="mu" style="right:66px;bottom:36px;font-size:13px">©2026</div></div>'
chev='<svg viewBox="0 0 24 44" fill="none"><path d="M5 5l12 17L5 39" stroke="var(--p)" stroke-width="7"/></svg>'
pill='<svg viewBox="0 0 70 44"><rect x="0" y="9" width="70" height="26" rx="13" transform="rotate(-24 35 22)" fill="var(--p)"/></svg>'
bar='<svg viewBox="0 0 16 60" style="height:66px"><rect width="12" height="60" fill="var(--p)"/></svg>'
R=[f'<div class="b"><img class="bg" src="r1.png" style="transform:scale(.9)"><div class="line">{rl("#DAF3F3","#63AAAB","a")}<span class="y">’26</span></div><div style="left:64px;bottom:52px;font-size:19px">Brand identity</div><div style="right:64px;bottom:52px;font-size:19px"><span class="sq"></span>Every hand-off, on the record.</div></div>',
f'<div class="b"><img class="bg" src="rl2.jpg"><div class="sent" style="gap:0"></div><div style="right:900px;top:405px;font-size:74px;letter-spacing:-.045em;white-space:nowrap">Tunde is</div><div style="left:985px;top:405px;font-size:74px;letter-spacing:-.045em;white-space:nowrap">almost there.</div></div>',
f'<div class="b" style="background:var(--k)">{patt("rl")}<div class="s" style="left:64px;top:56px;width:520px">Electric delivery,<br>starting in Abuja.</div><div style="right:64px;top:60px;font-size:19px">relaylogistics.co</div><div style="left:52px;right:52px;bottom:26px">{rl("#F2FBFB","#8FD3D3","b").replace("class=lg","").replace("<svg class=\"lg\"","<svg style=\"width:100%;display:block\"")}</div></div>',
f'<div class="b" style="background:linear-gradient(#FBFFFF,#DAF3F3 55%,#A9DCDC);color:#023433"><div style="left:0;right:0;top:46px;display:flex;justify-content:center">{rl("#023433","#63AAAB","c")}</div><div style="left:250px;right:250px;top:118px;text-align:center;font-size:19.5px;line-height:1.45">Electric motorcycles we own, battery-swap hubs we run and riders we train.<br>When your parcel is with us, one company is responsible for it, from the booking to the door.</div><img class="bg" src="r4.png" style="top:70px"><h2 style="left:0;right:0;bottom:62px;text-align:center;font-size:102px">Delivery you can<br>run a business on.</h2></div>',
'<div class="b"><img class="bg" src="rl5.jpg"></div>',
data('rl','THE RECORD','6','steps, one record','Every delivery moves through the same six steps, and each one lands on the same record. You can always see who has the parcel.',[('1 price','shown before you book'),('1 rider','named and vetted'),('1 code','to close the delivery')],'The six delivery steps in the Relay app.')]
N=[f'<div class="b"><img class="bg" src="n1.png"><div class="line" style="top:88px"><span class="nw">{nm("#2A4A4B","#73D199")}NEWCO SOLUTIONS</span><span>Brand identity</span><span style="width:120px"></span><span><span class="sq"></span>Specification first.</span><span class="y">’26</span></div></div>',
f'<div class="b"><img class="bg" src="nc2.jpg"><div class="sent"><span>Specification first.</span>{bar}<span>Commitment last.</span></div></div>',
f'<div class="b" style="background:var(--k)">{patt("nc")}<div style="left:64px;top:52px">{nm("#2A4A4B","#73D199")}</div><div class="s" style="left:64px;top:132px">Infrastructure equipment,<br>sourced to specification.</div><div style="right:64px;top:62px;font-size:19px">newcosolutions.org</div><div style="left:34px;bottom:-50px;font-size:474px;line-height:1;letter-spacing:-.067em;font-weight:500;color:#F4F3EE;white-space:nowrap">NewCo</div></div>',
f'<div class="b" style="background:linear-gradient(#FCFDFA,#E3EFE5 50%,#B5E4C6);color:#162F31"><div style="left:0;right:0;top:46px;display:flex;justify-content:center"><span class="nw">{nm("#162F31","#73D199")}NEWCO SOLUTIONS</span></div><div style="left:250px;right:250px;top:114px;text-align:center;font-size:19.5px;line-height:1.45">Communications, CNG, elevator, solar and tractor equipment for businesses and institutions across Nigeria.<br>Every enquiry starts with your specification and ends with responsibilities agreed in writing.</div><img class="bg" src="n4.png" style="top:22px"><h2 style="left:0;right:0;bottom:44px;text-align:center;font-size:92px">Your specification. Our responsibility.</h2></div>',
'<div class="b"><img class="bg" src="nc5.jpg"></div>',
data('nc','THE ENQUIRY','5','answers are enough to start','A clear enquiry gets a clear answer. Five answers give us enough to start checking a supply route, whatever the equipment.',[('5 areas','of equipment, one way of working'),('4 steps','the same for every order'),('In writing','before any commitment')],'The five questions for a business communications enquiry on newcosolutions.org.')]
open('b.html','w').write(f'<meta charset="utf-8"><style>{css}</style>'+''.join(f'<div id="r{i+1}" class="rl">{x}</div>' for i,x in enumerate(R))+''.join(f'<div id="n{i+1}" class="nc">{x}</div>' for i,x in enumerate(N)))
