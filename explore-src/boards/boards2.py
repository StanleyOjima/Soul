exec(open('boards.py').read().split("open('b.html'")[0])
R1,N1,N4=R[0],N[0],N[3]
R1=R1.replace('Brand identity','Electric parcel delivery')
pl=['Booked','Rider found','Paid','On the way','At the door','Delivered']; who=['Customer','Rider','Rider','Rider','Rider','Receiver']
sub=['The price is fixed first','Named and vetted','Before the parcel moves','Live on the map','No code, no handover','Closed with the code']
g=''
W6=[3.95+(14.7-3.95)*i/5 for i in range(6)]
for i,(a_,b_) in enumerate(zip(pl,sub)):
    r_=65+W6[i]*100; l_=65 if i==0 else 65+W6[i-1]*100; cx=(l_+r_)/2+(0 if i==0 else -4); tc='#021F1F' if i>3 else '#F4F8F8'
    g+=f'<div style="left:{cx-110:.0f}px;width:220px;top:492px;text-align:center;color:{tc};line-height:1"><div style="font-size:84px;letter-spacing:-.06em;position:static">{i+1}</div><div style="font-size:27px;letter-spacing:-.035em;margin-top:18px;position:static">{a_}</div></div>'
q=[('Users','60 site staff'),('Coverage','3 sites, up to 15 km apart'),('Use','Security and logistics'),('Approvals','None yet'),('Timeline','Within 8 weeks')]
h=''
for i,(a,b) in enumerate(q):
    H=300+i*106; last=i==4; bg=['#142B2D','#18383A','#1D4A44','#2E8A5A','#73D199'][i]; tc='#0B1A1B' if last else '#F4F3EE'
    h+=f'<div style="left:{i*320}px;bottom:0;width:320px;height:{H}px;background:{bg};color:{tc};padding:26px 26px 0 28px"><div style="font-size:17px;opacity:.75">{a}</div><div style="font-size:33px;line-height:1.08;letter-spacing:-.04em;margin-top:10px;max-width:250px">{b}</div><div style="position:absolute;left:24px;bottom:18px;font-size:112px;letter-spacing:-.07em;line-height:1;opacity:{1 if last else .2}">{i+1}</div></div>'
gr=lambda a:f'<div style="inset:0;background:{a}"></div>'
R=[R1,
f'<div class="b"><img class="bg" src="v2-r2.png"><div style="inset:0;background:radial-gradient(95% 105% at 0% 100%,rgba(1,18,18,.97) 30%,rgba(1,18,18,.8) 48%,rgba(1,18,18,0) 78%)"></div><h2 style="left:66px;bottom:56px;font-size:104px">Peter is<br>almost there.</h2></div>',
f'<div class="b"><img class="bg" src="v2-r3.png"><div style="left:985px;top:352px;width:545px">{re.sub(r"<g transform=.translate.0 -202.50.. scale.17.5515..>.*?</g></g>","",logo,flags=re.S) if False else "@WM@"}</div><div style="right:66px;bottom:58px;text-align:right;font-size:36px;letter-spacing:-.035em;line-height:1.12">Runs on electricity,<br>not petrol.</div></div>',
f'<div class="b" style="color:#023433"><img class="bg" src="v2-r4.png"><h2 style="left:0;right:0;top:334px;text-align:center;font-size:88px">Delivery you can<br>run a business on.</h2><div style="left:0;right:0;bottom:44px;display:flex;justify-content:center">{rl("#023433","#F7FFFF","c")}</div></div>',
f'<div class="b"><img class="bg" src="v2-r5.png"></div>',
f'<div class="b"><img class="bg" src="v2-r6.png"><h2 style="left:66px;top:62px;font-size:104px">6 steps,<br>one record.</h2><div style="right:66px;top:76px;width:330px;font-size:21px;line-height:1.36;color:#CFE6E6">Every hand-off lands on the same record, so you can always see who has the parcel.</div>{g}</div>']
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
OP5='<div class="b"><img class="bg" src="v2-r5e.png"></div>'
# two options for board 2
OP={'pic':'<div class="b"><img class="bg" src="g-pan2.jpg"><div style="inset:0;background:linear-gradient(0deg,rgba(3,20,20,.86) 0%,rgba(3,20,20,.55) 26%,rgba(3,20,20,0) 58%)"></div><h2 style="left:66px;bottom:56px;font-size:104px">Peter is<br>almost there.</h2></div>',
'map':'<div class="b"><img class="bg" src="v2-rm.png"><h2 style="left:66px;bottom:56px;font-size:104px">Peter is<br>almost there.</h2><div style="right:40px;bottom:30px;font-size:13px;opacity:.6">Map data © OpenStreetMap contributors</div></div>'}
R[1]=OP['map']
open('b.html','w').write(f'<meta charset="utf-8"><style>{css}</style>'+''.join(f'<div id="r{i+1}" class="rl">{x}</div>' for i,x in enumerate(R))+''.join(f'<div id="n{i+1}" class="nc">{x}</div>' for i,x in enumerate(N)))

open('b2.html','w').write(f'<meta charset="utf-8"><style>{css}</style>'+''.join(f'<div id="{k}" class="rl">{x}</div>' for k,x in OP.items()))
