export const R=document.documentElement,st=document.getElementById('studio'),hero=document.getElementById('top');
export const I=n=>(window.__A||{})[n]||'/assets/img/'+n+'.webp?v=r16',cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,sm=t=>t*t*t*(t*(t*6-15)+10);
const F=[['Strategy','We test the idea, find the customer and plan what to do first.'],['Branding','Logos, identity and graphics that work as one system.'],['Websites','Clear websites that bring the right people in, designed and built by us.'],['Products','Apps and tools built around how your business actually runs.']];
/* screens of scroll: the statement, its move to the left, then each word holds and the right side changes */
const S1=1.4,S2=2.2,HOLD=.34,TURN=.5,ST=HOLD+TURN;
/* one screen of scroll. Not innerHeight: that changes when the phone's address bar slides away, and everything would jump */
export const U=()=>hero.offsetHeight/6.05;
const ss=t=>t*t*(3-2*t);
export function base(v,make,side){
 R.classList.add('xl','g3','v'+v);if(side)R.classList.add('sd');
 const pat=((document.querySelector('#services .g-ct')||{}).outerHTML||'').replace('class="g-ct"','class="g-pt"');
 st.classList.add('hid');st.innerHTML=`<div class="g-r">${pat}<canvas class="g-c"></canvas><div class="g-b"><span class="label">Why SOUL?</span><p>One team takes you from the first plan to the finished product.</p></div><h2 class="display">Good ideas need<br><i>more than ideas.</i></h2><span class="label g-k">Why SOUL?</span>
 <ul class="g-l">${F.map(f=>`<li><button type="button"><b class="display"><i>${f[0]}</i></b><span><em>${f[1]}</em></span></button></li>`).join('')}</ul></div>`;
 const g=st.firstElementChild,cv=g.querySelector('canvas'),b=g.querySelector('.g-b'),h=g.querySelector('h2'),k0=g.querySelector('.g-k'),l=g.querySelector('.g-l'),L=[...l.children];
 const jump=y=>{const t=hero.offsetTop+y*U();window.__lenis?window.__lenis.scrollTo(t,{duration:1.4}):scrollTo({top:t,behavior:'smooth'})};
 L.forEach((n,i)=>n.firstElementChild.addEventListener('click',()=>jump(S2+i*ST+HOLD*.35)));
 document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href$="#services"]');if(a&&hero.offsetHeight){e.preventDefault();e.stopImmediatePropagation();jump(1)}},true);
 /* s is what the right side draws from: t = 0 behind the statement, 1 in place; u = 0..3 along the four words */
 const s={t:0,tr:0,u:0,on:false,m:false,W:0,H:0,dp:1,px:0,py:0,mx:-1,my:-1,open:0};let dim,art,c=-2;const pt=g.querySelector('.g-pt');
 let key='';const fit=f=>{const W=innerWidth,H=g.clientHeight||innerHeight,ky=W+'x'+H+'x'+devicePixelRatio;if(f!==1&&ky===key)return;key=ky;const m=W<=760||W/H<.9;g.classList.toggle('m',m);g.classList.toggle('sh',!m&&H<560);h.style.transform='none';const hw=h.offsetWidth,hh=h.offsetHeight,gx=parseFloat(getComputedStyle(b).paddingLeft);
  dim={W,H,m,f:m||H<560,hw,hh,gx,s:m?.6:Math.min(1,(W*.42-gx)/hw*.8)};Object.assign(s,{W,H,m,dp:Math.min(devicePixelRatio||1,m?2:1.75),ph:m?H*(H<720?.45:.5):H});rest();art&&art.fit(s)};
 /* where the four words stand under the statement, and how far each is from its place in the list */
 let D=[];const rest=()=>{const{W,H,m,gx}=dim,k=m?.56:.4,B=L.map(n=>n.querySelector('b')),bh=B[0].offsetHeight,top=l.offsetTop,lx=l.offsetLeft,pad=m?26:Math.max(26,H*.05);
  D=L.map((n,i)=>{const x=m?0:i*(W-2*lx)/4,y=m?H-pad-(4-i)*bh*(k+.045):H-pad-bh*k;return[x,y-(top+n.offsetTop),k]})};
 L[0].classList.add('op');fit(1);try{art=make(cv,s,g)}catch(e){art={fit(){},draw(){}}}art.fit(s);addEventListener('resize',fit);
 /* turning the phone keeps you on the same word, and at the same place further down the page */
 let rw=innerWidth,rh=U(),ry=scrollY,ho=hero.offsetHeight,hold=0;addEventListener('scroll',()=>{if(performance.now()>hold&&innerWidth===rw)ry=scrollY,rh=U(),ho=hero.offsetHeight},{passive:true});
 addEventListener('resize',()=>{if(innerWidth===rw)return;const inH=ry<ho-rh*.5,q=ry/rh,rest=ry-ho,o=Math.max(1,document.documentElement.scrollHeight);rw=innerWidth;hold=performance.now()+600;const go=()=>{const y=inH?q*U():hero.offsetHeight+rest;window.__lenis?(window.__lenis.resize&&window.__lenis.resize(),window.__lenis.scrollTo(y,{immediate:true,force:true})):scrollTo({top:y,behavior:'instant'})};if(ry>10){requestAnimationFrame(go);setTimeout(go,220)}setTimeout(()=>{ry=scrollY;rh=U();ho=hero.offsetHeight},650)});document.fonts&&document.fonts.ready.then(()=>fit(1));
 addEventListener('pointermove',e=>{s.px=e.clientX/innerWidth*2-1;s.py=e.clientY/innerHeight*2-1;s.mx=e.clientX;s.my=e.clientY;s.pt=e.pointerType},{passive:true});
 window.__box=({x,y,w,h:bh,r,e,W,H,sy})=>{g.style.clipPath=e<1?`inset(${y.toFixed(1)}px ${(W-x-w).toFixed(1)}px ${(H-y-bh).toFixed(1)}px ${x.toFixed(1)}px round ${r.toFixed(1)}px)`:'none';
  const d=dim,a=cl((sy-.8)/.18),tr=cl((sy-S1)/(S2-S1)),t=ss(tr),s0=side&&!d.m?.86:1,cx=side&&!d.m?d.gx:(W-d.hw)/2,cy=d.m?Math.max(H*.2,150):(H-d.hh)/2-(d.f?34:Math.min(40,H*.045)),ty=d.f?cy:Math.max(112,H*.135);
  h.style.opacity=d.f?a*(1-cl(t*2.3)):a;h.style.transform=`translate3d(${mix(cx,d.f?-W*.9:d.gx,t).toFixed(1)}px,${(mix(cy,ty,t)+(1-a)*34).toFixed(1)}px,0) scale(${mix(s0,d.f?1:d.s,t).toFixed(4)})`;
  b.style.opacity=a*(1-cl(t*2.6));b.style.transform=`translate3d(${(-t*W*(d.f?.9:.5)).toFixed(1)}px,0,0)`;b.style.setProperty('--y',(cy+d.hh*s0/2+(d.m?20:26)+(1-a)*34).toFixed(1)+'px');b.style.setProperty('--h',(d.hh*s0/2).toFixed(1)+'px');k0.style.opacity=d.f?0:cl((t-.7)/.3);k0.style.top=(ty-32)+'px';
  if(pt){pt.style.setProperty('--o',sm(cl((sy-.35)/1.1)).toFixed(3));pt.style.transform=`translate3d(0,${(-cl((sy-.9)/5)*H*.55).toFixed(1)}px,0)`}s.sy=sy;s.bx=x+w/2;s.by=y+bh/2;s.bw=w;s.bh=bh;const q=cl((sy-S2)/ST,0,3.6),i=Math.min(3,Math.floor(q)),f=i>2?0:cl(((q-i)*ST-HOLD)/TURN);s.t=t;s.tr=tr;s.u=i+f;s.open=cl((sy-.3)/.6);s.on=sy>.04&&sy<6.03;
  l.classList.toggle('in',a>.01);l.classList.toggle('st',t<.35);h.classList.toggle('lit',a>.85&&t<.3);
  /* the words travel with the scroll, one just behind the other, and are standing still before Strategy lights up */
  L.forEach((o,j)=>{const e=ss(cl((tr-.06-j*.05)/.72)),z=D[j],k=1-e,ap=cl((sy-.84-j*.02)/.14);o.style.opacity=ap.toFixed(3);o.style.transform=e>=1&&ap>=1?'none':`translate3d(${(z[0]*k).toFixed(1)}px,${(z[1]*k+(1-ap)*18).toFixed(1)}px,0) scale(${mix(1,z[2],k).toFixed(4)})`});const n=t<.9?-1:i+(f>.45?1:0);if(n!==c){L.forEach((o,j)=>{o.classList.toggle('on',j===n);o.classList.toggle('op',n<0&&!j)});c=n}};
 let last=0;const loop=T=>{requestAnimationFrame(loop);if(!s.on)return;const dt=Math.min(.05,(T-last)/1000||0);last=T;art.draw(s,T/1000,dt)};requestAnimationFrame(loop);
}
