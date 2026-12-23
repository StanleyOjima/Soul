/* Exploration only: ways to merge "Why SOUL" and "What we do". ?v=1|2|3 */
(()=>{const v=new URLSearchParams(location.search).get('v')||'7',R=document.documentElement;if(!/^[1-9]$/.test(v))return;R.classList.add('x'+v);
const st=document.getElementById('studio'),sv=document.getElementById('services'),AR='<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.7" stroke-linecap="square"/></svg>';
const B=[['strategy','We test the idea, find the customer and plan what to do first.','Talk to us about strategy','/contact'],['branding','Logos, identity and graphics that work as one system.','Talk to us about branding','/contact'],['websites','Clear websites that bring the right people in, designed and built by us.','Talk to us about a website','/contact'],['products','Apps and tools built around how your business actually runs.','Talk to us about a product','/contact'],['partners','Introductions to the right companies, and help getting to an agreement.','Explore a partnership','/partnerships']];
const img=n=>'/assets/img/why-'+n+'.webp',cl=(x,a,b)=>Math.min(b,Math.max(a,x));
if(v==='1'){
 st.innerHTML=`<div class="s1" data-b="0"><div class="s1-t"><span class="label">Why SOUL?</span><h2 class="display" aria-label="Good ideas need more than ideas: strategy, branding, websites, products and partners"><span class="s1-a" aria-hidden="true">Good ideas need</span><span class="s1-w" aria-hidden="true"><b class="on">more than ideas.</b>${B.map(b=>`<b>${b[0]}.</b>`).join('')}</span></h2>
 <div class="s1-d"><p class="on">No juggling separate firms. SOUL is one team for everything.</p>${B.map(b=>`<p>${b[1]}<a href="${b[3]}">${b[2]}<i>${AR}</i></a></p>`).join('')}</div></div>
 <div class="s1-m">${B.map(b=>`<img src="${img(b[0])}" alt="">`).join('')}</div><div class="s1-s" aria-hidden="true">${B.map(()=>'<i></i>').join('')}</div></div>`;
 const s=st.firstElementChild,W=[...s.querySelectorAll('.s1-w b')],P=[...s.querySelectorAll('.s1-d p')],M=[...s.querySelectorAll('.s1-m img')],G=[...s.querySelectorAll('.s1-s i')],hero=document.getElementById('top');let c=-1;
 const up=()=>{const vh=innerHeight,y=-hero.getBoundingClientRect().top,L=hero.offsetHeight-vh,a=vh*1.32,p=cl((y-a)/(L-a),0,.9999),k=y<a?0:1+Math.floor(p*5);G.forEach((g,i)=>g.style.setProperty('--f',cl(p*5-i,0,1).toFixed(3)));if(k!==c){W.forEach((w,i)=>{w.classList.toggle('on',i===k);w.classList.toggle('up',i<k)});P.forEach((w,i)=>w.classList.toggle('on',i===k));M.forEach((m,i)=>{m.classList.toggle('on',i<=k-1);m.classList.toggle('now',i===k-1)});s.dataset.b=k?1:0;c=k}};
 addEventListener('scroll',up,{passive:true});addEventListener('resize',up);up();
}
if(v==='2'){
 st.innerHTML='';sv.querySelector('.cr-top').innerHTML='<div class="s2-h"><span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2></div><p class="cr-intro">No juggling separate firms. SOUL is one team that thinks it through, designs it, builds it and finds the partners to grow it.</p>';
}
if(v==='3'){
 const cap=(b,t,i)=>`<a class="s3-c" href="${b[3]}" style="--i:${i}"><span class="s3-i"><img src="${img(b[0])}" alt=""></span><span class="s3-x">${t}</span></a>`;
 st.innerHTML=`<div class="s3"><span class="label">Why SOUL?</span><h2 class="display"><span class="r"><span class="m">Good ideas need</span> <span class="m">more than ideas.</span></span><span class="r"><span class="m">They need</span> <span class="m">${cap(B[0],"strategy,",0)}</span> <span class="m">${cap(B[1],"a brand,",1)}</span></span><span class="r"><span class="m">${cap(B[2],"a website,",2)}</span> <span class="m">${cap(B[3],"a product",3)}</span></span><span class="r"><span class="s3-l s3-and">and</span> ${cap(B[4],"the right partners.",4).replace("s3-c","s3-c lst")}</span></h2><div class="s3-f"><p>No juggling separate firms. One team for everything.</p><a class="s3-b" href="/venture-development">See how we work<i>${AR}</i></a></div></div>`;
 const s=st.firstElementChild,C=[...s.querySelectorAll('.s3-c')],hero=document.getElementById('top');
 const up=()=>{const vh=innerHeight,y=-hero.getBoundingClientRect().top,L=hero.offsetHeight-vh,a=vh*1.0,b=L-vh*.28,p=cl((y-a)/(b-a),0,1);C.forEach((c,i)=>c.classList.toggle('on',p>=(i+.35)/5.2));s.classList.toggle('and',p>=4.2/5.2);s.classList.toggle('end',p>=.98)};
 addEventListener('scroll',up,{passive:true});addEventListener('resize',up);up();
}
const hero=document.getElementById('top'),I=n=>'/assets/img/'+n+'.webp',ez=t=>1-Math.pow(1-t,3);
if(v>='4')R.classList.add('xl');
const run=(a,b,f)=>{const up=()=>{const vh=innerHeight,y=-hero.getBoundingClientRect().top;f(cl((y/vh-a)/(b-a),0,1),y/vh)};addEventListener('scroll',up,{passive:true});addEventListener('resize',up);up()};
const TXT='SOUL is one team that thinks it through, designs it, builds it and finds the partners to grow it.';
if(v==='4'){
 const T=[['websites','Websites','Bring the right people in','/contact'],['strategy','Strategy','Know what to do first','/contact'],['branding','Branding','Look like who you are','/contact'],['products','Products','Tools that fit how you run','/contact'],['partners','Partners','Meet the right companies','/partnerships']];
 st.innerHTML=`<div class="b4"><div class="b4-t b4-s"><span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2><p>${TXT}</p></div>${T.map((t,i)=>`<a class="b4-t b4-${t[0]}" href="${t[3]}"><img src="${img(t[0])}" alt=""><span class="b4-l"><b>${t[1]}</b><em>${t[2]}</em></span><i>${AR}</i></a>`).join('')}</div>`;
 const g=st.firstElementChild,E=[...g.children];let D=[];const ms=()=>{const r=g.getBoundingClientRect(),cx=r.width/2,cy=r.height/2;D=E.map(e=>[cx-(e.offsetLeft+e.offsetWidth/2),cy-(e.offsetTop+e.offsetHeight/2)])};ms();addEventListener('resize',ms);addEventListener('load',ms);
 run(.42,1.12,q=>E.forEach((e,i)=>{const k=ez(cl(q*1.35-(i?i*.05:0),0,1)),s=.16+.84*k;e.style.transform=k<1?`translate(${(D[i][0]*(1-k)).toFixed(1)}px,${(D[i][1]*(1-k)).toFixed(1)}px) scale(${s.toFixed(4)})`:'';e.style.opacity=cl(q*5,0,1)}));
}
if(v==='5'){
 const T=[['why-strategy','Business strategy','l'],['why-branding','Branding &amp; design','l'],['why-websites','Websites &amp; products','l'],['why-partners','Finding partners','r'],['home-9c88613798','Introductions','r'],['home-55117c852b','Planning next steps','r']];
 const ct=document.querySelector('.g-ct').cloneNode(true);
 st.innerHTML=`<div class="m5"><svg class="m5-n" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">${['M20 24 H28 V50 H31.5','M24 50 H31.5','M20 79 H28 V50 H31.5','M80 24 H72 V50 H68.5','M76 50 H68.5','M80 79 H72 V50 H68.5'].map(d=>`<path pathLength="1" d="${d}"/>`).join('')}</svg>${T.map((t,i)=>`<a class="m5-p p${i} ${t[2]}" href="${i<3?'/venture-development':'/partnerships'}"><span><img src="${I(t[0])}" alt=""></span><b>${t[1]}</b></a>`).join('')}<div class="m5-c"><span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2><p>${TXT}</p></div></div>`;
 st.prepend(ct);const m=st.querySelector('.m5'),E=[...m.querySelectorAll('.m5-p')];let X=0,Y=0,tx=0,ty=0;
 run(.5,1.25,q=>{E.forEach((e,i)=>{const k=ez(cl(q*1.7-(i%3)*.16-(i>2?.08:0),0,1));e.style.setProperty('--k',k.toFixed(4))});m.style.setProperty('--q',cl(q*1.6-.6,0,1).toFixed(3));m.style.setProperty('--c',cl(q*3-.3,0,1).toFixed(3))});
 if(matchMedia('(hover:hover)').matches){addEventListener('pointermove',e=>{X=e.clientX/innerWidth-.5;Y=e.clientY/innerHeight-.5},{passive:true});const t=()=>{tx+=(X-tx)*.06;ty+=(Y-ty)*.06;m.style.setProperty('--x',tx.toFixed(4));m.style.setProperty('--y',ty.toFixed(4));requestAnimationFrame(t)};t()}
}
if(v==='6'){
 const T=[['','The idea'],['why6-plan','Strategy'],['why6-brand','Branding'],['why6-web','Website'],['why6-app','Product'],['why6-biz','The business']];
 st.innerHTML=`<div class="g6"><div class="g6-h"><span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2><p>${TXT}</p></div><div class="g6-v"><ol class="g6-t">${T.map((t,i)=>`<li class="c${i}"><div class="g6-o">${i?`<img src="${I(t[0])}" alt="">`:'<p>Same-day delivery, on electric bikes.</p>'}</div><b>${t[1]}</b></li>`).join('')}</ol></div></div>`;
 const g=st.firstElementChild,E=[...g.querySelectorAll('li')],tr=g.querySelector('.g6-t'),vw=g.querySelector('.g6-v');
 run(.8,2.05,(q,y)=>{E.forEach((e,i)=>e.classList.toggle('on',y>.78&&q>=i*.17));const over=Math.max(0,tr.scrollWidth-vw.clientWidth);tr.style.transform=over?`translate3d(${(-over*cl((q-.12)/.8,0,1)).toFixed(1)}px,0,0)`:''});
}
const F=[['Strategy','We test the idea, find the customer and plan what to do first.'],['Branding','Logos, identity and graphics that work as one system.'],['Websites','Clear websites that bring the right people in, designed and built by us.'],['Products','Apps and tools built around how your business actually runs.']],WHY='One team takes you from the first plan to the finished product.';
const jump=y=>{const t=hero.offsetTop+y*innerHeight;window.__lenis?window.__lenis.scrollTo(t,{duration:1.1}):scrollTo({top:t,behavior:'smooth'})},mob=()=>innerWidth<=760;
if(v>'6')R.classList.add('xn');
if(v==='7'){
 st.innerHTML=`<div class="f7"><div class="f7-m">${F.map((f,i)=>{const n='why7-'+f[0].toLowerCase();return `<div class="f7-s q${i}"><div class="f7-k"><picture><source media="(max-width:760px)" srcset="${I(n+'-m')}"><img src="${I(n)}" alt=""></picture></div></div>`}).join('')}</div><div class="f7-g"></div><div class="f7-b"><div class="f7-h"><div><span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2></div><p>${WHY}</p></div><div class="f7-l">${F.map((f,i)=>`<button type="button"><s></s><b>${f[0]}</b><em><span>${f[1]}</span></em></button>`).join('')}</div></div></div>`;
 const S=[...st.querySelectorAll('.f7-s')],L=[...st.querySelectorAll('.f7-l button')],A0=1.05,SP=.62;let c=-1;
 L.forEach((b,i)=>b.addEventListener('click',()=>jump(A0+SP*(i+.35))));
 run(0,1,(q,y)=>{const p=cl((y-A0)/SP,0,3.999),k=Math.floor(p);L.forEach((b,i)=>b.style.setProperty('--f',cl((y-A0)/SP-i,0,1).toFixed(3)));if(k!==c){S.forEach((s,i)=>{s.classList.toggle('in',i<=k);s.classList.toggle('now',i===k)});L.forEach((b,i)=>b.classList.toggle('on',i===k));c=k}});
}
if(v==='8'){
 const Ob=[[234,480,400,275],[618,490,265,276],[1064,409,504,584],[1432,512,128,255]];
 st.innerHTML=`<div class="t8"><img class="t8-w" src="${I(innerWidth<=760?'why-table-m':'why-table')}" alt="A strategy document, a brand book, a laptop and a phone laid out on one table"><div class="t8-h"><span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2><p>${WHY}</p></div>${F.map(f=>`<div class="t8-c"><b>${f[0]}</b><p>${f[1]}</p></div>`).join('')}</div>`;
 const g=st.firstElementChild,w=g.querySelector('.t8-w'),h=g.querySelector('.t8-h'),C=[...g.querySelectorAll('.t8-c')],sm=t=>t*t*t*(t*(t*6-15)+10);
 const cam=(k)=>{const W=innerWidth,H=g.clientHeight,m=mob();if(m&&k<0)return{x:400,y:470,s:W/800,cx:W/2,cy:H*.66};if(k<0||k>3){const s=m?W*.94/1480:Math.max(W/1536,H/1010);return{x:m?766:768,y:m?430:425,s,cx:W/2,cy:m?H*.66:H*.60}}
  const o=Ob[k],s=m?Math.min(W*(k===3?.52:.84)/o[2],H*.5/o[3]):Math.min(W*.46/o[2],H*.60/o[3]);return{x:o[0],y:o[1],s,cx:W/2,cy:m?H*.40:H*.43}};
 run(0,1,(q,y)=>{const p=cl((y-1.12)/.62,0,mob()?4:5),i=Math.min(4,Math.floor(p)),t=sm(cl((p-i)/.62,0,1)),a=cam(i-1),b=cam(i===4?9:i),M=(u,v)=>u+(v-u)*t,s=Math.exp(M(Math.log(a.s),Math.log(b.s))),x=M(a.x,b.x),yy=M(a.y,b.y),cx=M(a.cx,b.cx),cy=M(a.cy,b.cy);
  w.style.transform=`translate3d(${(cx-(x+500)*s).toFixed(1)}px,${(cy-(yy+250)*s).toFixed(1)}px,0) scale(${(s*2536/w.naturalWidth||s).toFixed(5)})`;
  const wide=i===0?1-t:i===4?t:0;h.style.opacity=cl(wide*2-1,0,1);h.style.pointerEvents=wide>.6?'':'none';
  C.forEach((c,n)=>{const o=Ob[n],f=(i===n?t:0)+(i-1===n?1-t:0),bx=cx+(o[0]-x)*s,by=cy+(o[1]+o[3]/2-yy)*s+(mob()?0:wide*(701-o[1]-o[3]/2)*s);c.style.transform=`translate3d(${bx.toFixed(1)}px,${(by+(mob()?14:22)).toFixed(1)}px,0) translateX(-50%)`;c.style.setProperty('--f',f.toFixed(3));c.style.opacity=cl(Math.max(f*1.6-.6,mob()?0:wide*1.8-.8),0,1)});
 });w.addEventListener('load',()=>dispatchEvent(new Event('scroll')));
}
if(v==='9'){
 const G=n=>'home-g-'+n,K=[['home-91c697e45c-rl','cs-rl-answers','home-f05352a735-rl','cs-rl-record','home-c69976ff51-rl'],[G('pa10'),'home-9d2e806ff2',G('nc-g4').replace('g-nc-g4','nc-g4'),G('pa12'),G('rl04'),'home-6f0967bf7a',G('pa13'),G('rl01')],[G('vc8'),'home-49c43b6085',G('rl00'),G('sp09'),'home-nc-g1',G('vc7'),G('xp3')],['why7-products-m',G('rl05'),'cs-rl-sc2-02','cs-rl-sc3-15','cs-rl-sc5-07','cs-rl-sc4-06','cs-rl-sc9-05','cs-rl-sc5-20']];K[3]=K[3].concat(K[3]);
 st.innerHTML=`<div class="w9"><div class="w9-h"><div><span class="label">Why SOUL?</span><h2 class="display">Good ideas need more than ideas.</h2></div><p>${WHY}</p></div><div class="w9-r">${F.map((f,i)=>`<button type="button" class="w9-b"><span class="w9-t"><b>${f[0]}</b><em>${f[1]}</em></span><span class="w9-s"><span class="w9-m ${i%2?'rv':''}">${[0,1].map(()=>K[i].map(n=>`<img src="${I(n)}" alt="" loading="lazy" decoding="async">`).join('')).join('')}</span></span></button>`).join('')}</div></div>`;
 const L=[...st.querySelectorAll('.w9-b')],A0=1.0,SP=.55;let c=-1;L.forEach((b,i)=>b.addEventListener('click',()=>jump(A0+SP*(i+.4))));
 run(0,1,(q,y)=>{const k=Math.floor(cl((y-A0)/SP,0,3.999));if(k!==c){L.forEach((b,i)=>b.classList.toggle('on',i===k));c=k}});
}
})();
