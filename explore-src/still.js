/* Why SOUL, still: the box opens, the words arrive once and stay. No switching. */
const R=document.documentElement,st=document.getElementById('studio'),hero=document.getElementById('top'),N=2.5;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),U=()=>hero.offsetHeight/N;
const V=window.__why||(/[?&]why=([1-4])/.exec(location.search)||[])[1]||'4';
const w=(t,c='')=>t.split(' ').map(x=>`<span class="w ${c}"><i>${x}</i></span>`).join(' ');
const D=[['Strategy','Test the idea, find the customer, plan the first steps.'],['Branding','A name, a look and a voice that work as one.'],['Websites','Clear, fast sites that bring the right people in.'],['Products','Apps and tools built around how you work.']];
const H={
1:`<div class="s1"><span class="label">Why SOUL?</span><h2 class="display">${w('Good ideas need more than ideas.')} ${w('They need strategy, branding, websites and products.')}</h2><p>${w('One team for all of it.')}</p></div>`,
2:`<div class="s2"><span class="label">Why SOUL?</span><h2 class="display">${w('Good ideas need')}<br><em class="bar">${w('more than ideas.')}</em></h2><ul class="display">${D.map(d=>`<li>${w(d[0])}</li>`).join('')}</ul><p>${w('One team, from the first plan to the finished product.')}</p></div>`,
3:`<div class="s3"><div><span class="label">Why SOUL?</span><h2 class="display">${w('Good ideas need')}<br>${w('more than ideas.')}</h2></div><ul>${D.map(d=>`<li><b class="display">${w(d[0])}</b><p>${d[1]}</p></li>`).join('')}</ul></div>`};
H[4]=H[2];
window.__len=N;R.classList.add('xl','g3','still','y'+V);
const pat=V==='3'?((document.querySelector('#services .g-ct')||{}).outerHTML||'').replace('class="g-ct"','class="y-ct"'):'';
st.classList.add('hid');st.innerHTML=`<div class="y">${pat}${H[V]}</div>`;
const g=st.firstElementChild;g.querySelectorAll('.w i').forEach((e,i)=>e.style.setProperty('--i',i));
const go=(y,s)=>{const t=hero.offsetTop+y*U();window.__lenis?window.__lenis.scrollTo(t,{duration:1.2}):scrollTo({top:t,behavior:'smooth'})};
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href$="#services"]');if(a&&hero.offsetHeight){e.preventDefault();e.stopImmediatePropagation();go(1.12)}},true);
window.__box=({x,y,w,h,r,e,W,H,sy})=>{g.style.clipPath=e<1?`inset(${y.toFixed(1)}px ${(W-x-w).toFixed(1)}px ${(H-y-h).toFixed(1)}px ${x.toFixed(1)}px round ${r.toFixed(1)}px)`:'none';if(sy>.66)g.classList.add('in');else if(sy<.5)g.classList.remove('in')};
/* turning the phone keeps your place */
let rw=innerWidth,rh=U(),ry=scrollY,ho=hero.offsetHeight,hold=0;
addEventListener('scroll',()=>{if(performance.now()>hold&&innerWidth===rw)ry=scrollY,rh=U(),ho=hero.offsetHeight},{passive:true});
addEventListener('resize',()=>{if(innerWidth===rw)return;const inH=ry<ho-rh*.5,q=ry/rh,rest=ry-ho;rw=innerWidth;hold=performance.now()+600;const f=()=>{const y=inH?q*U():hero.offsetHeight+rest;window.__lenis?(window.__lenis.resize&&window.__lenis.resize(),window.__lenis.scrollTo(y,{immediate:true,force:true})):scrollTo({top:y,behavior:'instant'})};if(ry>10){requestAnimationFrame(f);setTimeout(f,220)}setTimeout(()=>{ry=scrollY;rh=U();ho=hero.offsetHeight},650)});
