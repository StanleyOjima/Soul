/* Exploration only: ways to merge "Why SOUL" and "What we do". ?v=1|2|3 */
(()=>{const v=new URLSearchParams(location.search).get('v')||'4',R=document.documentElement;if(!/^[1-6]$/.test(v))return;R.classList.add('x'+v);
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
})();
