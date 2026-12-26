exec(open('boards.py').read().split("open('b.html'")[0])
R1,N1,N4=R[0],N[0],N[3]
pl=['Booked','Rider found','Paid','On the way','At the door','Delivered']; who=['Customer','Rider','Rider','Rider','Rider','Receiver']
sub=['The price is fixed first','Named and vetted','Before the parcel moves','Live on the map','No code, no handover','Closed with the code']
g=''
for i,(a,b) in enumerate(zip(pl,sub)):
    x=66+i*218; y=236+i*92; last=i==5
    c=['#0B3A3A','#0E4A4A','#1C6263','#3B8586','#63AAAB','#DAF3F3'][i]; tc='#021F1F' if i>3 else '#F4F8F8'
    g+=f'<div style="left:{x}px;top:{y}px;width:378px;height:80px;border-radius:40px;background:{c};color:{tc};display:flex;align-items:center;padding:0 30px 0 12px;gap:18px;box-shadow:0 14px 34px rgba(0,0,0,.28)"><span style="width:56px;height:56px;border-radius:50%;background:{"#021F1F" if last else "rgba(255,255,255,.12)" if i<4 else "rgba(2,31,31,.16)"};color:{"#DAF3F3" if last else "inherit"};display:flex;align-items:center;justify-content:center;font-size:23px;letter-spacing:-.03em">{i+1}</span><span style="line-height:1.18"><span style="display:block;font-size:24px;letter-spacing:-.03em">{a}</span><span style="display:block;font-size:14px;opacity:.72">{b}</span></span></div>'
q=[('Users','60 site staff'),('Coverage','3 sites, up to 15 km apart'),('Use','Security and logistics'),('Approvals','None yet'),('Timeline','Within 8 weeks')]
h=''
for i,(a,b) in enumerate(q):
    H=300+i*106; last=i==4; bg=['#142B2D','#18383A','#1D4A44','#2E8A5A','#73D199'][i]; tc='#0B1A1B' if last else '#F4F3EE'
    h+=f'<div style="left:{i*320}px;bottom:0;width:320px;height:{H}px;background:{bg};color:{tc};padding:26px 26px 0 28px"><div style="font-size:17px;opacity:.75">{a}</div><div style="font-size:33px;line-height:1.08;letter-spacing:-.04em;margin-top:10px;max-width:250px">{b}</div><div style="position:absolute;left:24px;bottom:18px;font-size:112px;letter-spacing:-.07em;line-height:1;opacity:{1 if last else .2}">{i+1}</div></div>'
gr=lambda a:f'<div style="inset:0;background:{a}"></div>'
R=[R1,
f'<div class="b"><img class="bg" src="g-rider.png"><div style="right:985px;top:398px;font-size:80px;letter-spacing:-.045em;white-space:nowrap;line-height:1">Tunde is</div><div style="left:965px;top:398px;font-size:80px;letter-spacing:-.045em;white-space:nowrap;line-height:1">almost there.</div></div>',
f'<div class="b"><img class="bg" src="v2-r3.png"><div style="left:985px;top:352px;width:545px">{re.sub(r"<g transform=.translate.0 -202.50.. scale.17.5515..>.*?</g></g>","",logo,flags=re.S) if False else "@WM@"}</div><div class="s" style="right:66px;bottom:58px;text-align:right;font-size:23px">Three batons on one line,<br>each passing on to the next.</div></div>',
f'<div class="b" style="color:#023433"><img class="bg" src="v2-r4.png"><h2 style="left:0;right:0;top:334px;text-align:center;font-size:88px">Delivery you can<br>run a business on.</h2><div style="left:0;right:0;bottom:44px;display:flex;justify-content:center">{rl("#023433","#F7FFFF","c")}</div></div>',
f'<div class="b"><img class="bg" src="v2-r5.png"><div style="right:64px;bottom:52px;font-size:19px;text-align:right;line-height:1.35">Customer app<br>Rider app</div></div>',
f'<div class="b" style="background:var(--k)"><div style="right:66px;top:56px;text-align:right"><h2 style="font-size:84px">6 steps,<br>one record.</h2></div><div style="left:66px;bottom:62px;width:400px;font-size:21px;line-height:1.36;color:#BFD9D9">Every hand-off lands on the same record, so you can always see who has the parcel.</div>{g}</div>']
N=[N1,
f'<div class="b"><img class="bg" src="g-eq.png">{gr("rgba(6,16,16,.16)")}<div class="sent" style="top:46%;font-size:80px;gap:46px"><span>Specification first.</span>{bar}<span>Commitment last.</span></div></div>',
f'<div class="b"><img class="bg" src="v2-n3.png"></div>',
N4,
f'<div class="b"><img class="bg" src="v2-n5.png"><div style="right:64px;bottom:52px;font-size:19px">newcosolutions.org</div></div>',
f'<div class="b" style="background:var(--k)">{h}<h2 style="left:28px;top:52px;font-size:84px">5 answers<br>start the enquiry.</h2><div style="left:32px;top:238px;font-size:17px;opacity:.65">An example enquiry for communications equipment</div></div>']
# wordmark only, from the real logo
L=re.search(r'<svg[^>]*>(.*)</svg>',logo,re.S)[1]; ps=re.findall(r'<path[^>]*?/>',logo); 
import subprocess
R[2]=R[2].replace('@WM@',f'<div style="clip-path:inset(-20px 0 -60px 0);width:545px;height:206px;position:relative"><div style="position:absolute;right:0;top:0;width:{545*3368.9/2370:.0f}px">{logo.replace("#DAF3F3","#F7FFFF").replace("#63AAAB","#F7FFFF").replace("rp","rz").replace("<svg ","<svg style=&quot;display:block;width:100%&quot; ").replace("&quot;",chr(34)).replace("style="+chr(34)*2,"",1) if False else logo.replace("#DAF3F3","#F7FFFF").replace("rp","rz").replace(" style="+chr(34)*2," width="+chr(34)+"100%"+chr(34))}</div></div>')
open('b.html','w').write(f'<meta charset="utf-8"><style>{css}</style>'+''.join(f'<div id="r{i+1}" class="rl">{x}</div>' for i,x in enumerate(R))+''.join(f'<div id="n{i+1}" class="nc">{x}</div>' for i,x in enumerate(N)))
