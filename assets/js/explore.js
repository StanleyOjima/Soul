/* Exploration only: three ways to merge "Why SOUL" and "What we do". ?v=1|2|3 */
(()=>{const v=new URLSearchParams(location.search).get('v')||'1',R=document.documentElement;if(!/^[123]$/.test(v))return;R.classList.add('x'+v);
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
})();
