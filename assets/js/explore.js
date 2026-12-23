/* Exploration only: "Why SOUL" and "What we do" as one section. ?v=1 or ?v=2 */
(()=>{const v=new URLSearchParams(location.search).get('v')||window.__V||'1',R=document.documentElement;if(!/^[12]$/.test(v))return;R.classList.add('xl','o'+v);
const st=document.getElementById('studio'),hero=document.getElementById('top'),I=n=>(window.__A||{})[n]||'/assets/img/'+n+'.webp',cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,sm=t=>t*t*t*(t*(t*6-15)+10),mob=()=>innerWidth<=760;
const F=[['Strategy','We test the idea, find the customer and plan what to do first.'],['Branding','Logos, identity and graphics that work as one system.'],['Websites','Clear websites that bring the right people in, designed and built by us.'],['Products','Apps and tools built around how your business actually runs.']];
const HEAD='<span class="label">Why SOUL?</span><h2 class="display">Good ideas need<br>more than ideas.</h2>',END='One team takes you from the first plan to the finished product.';
const jump=y=>{const t=hero.offsetTop+y*innerHeight;window.__lenis?window.__lenis.scrollTo(t,{duration:1.2}):scrollTo({top:t,behavior:'smooth'})};
/* the hero hands over the box (x,y,w,h) and how far it has opened (e) on every frame */
let draw;window.__box=b=>draw&&draw(b);

if(v==='1'){
 const S0=1.42,HOLD=.40,OPEN=.52,ST=HOLD+OPEN;                        // screens of scroll: statement ends, each craft holds, the next one opens
 st.innerHTML=`<div class="o1">${F.map((f,i)=>{const n='one-'+f[0].toLowerCase();return `<div class="o1-s q${i}"><picture><source media="(max-width:760px),(max-aspect-ratio:9/10)" srcset="${I(n+'-p')}"><img src="${I(n)}" alt=""></picture></div>`}).join('')}<div class="o1-g"></div>
 <div class="o1-x"><div class="o1-t on">${HEAD}</div>${F.map(f=>`<div class="o1-t"><h3 class="display">${f[0]}</h3><p>${f[1]}</p></div>`).join('')}</div>
 <div class="o1-n">${F.map((f,i)=>`<button type="button" class="q${i}"><span class="o1-i"><img src="${I('one-'+f[0].toLowerCase()+(i===1?'':'-p'))}" alt=""></span><b>${f[0]}</b><s></s></button>`).join('')}</div></div>`;
 const g=st.firstElementChild,S=[...g.querySelectorAll('.o1-s')],P=S.map(s=>s.firstElementChild),T=[...g.querySelectorAll('.o1-t')],N=[...g.querySelectorAll('.o1-n button')],Q=N.map(n=>n.firstElementChild),nv=g.querySelector('.o1-n'),X=g.querySelector('.o1-x'),G=g.querySelector('.o1-g');let c=-2;
 N.forEach((b,i)=>b.addEventListener('click',()=>jump(i?S0+i*ST+HOLD*.4:S0+.15)));
 const put=(i,x,y,w,h,r,W,H)=>{const s=Math.max(w/W,h/H);S[i].style.clipPath=`inset(${y.toFixed(1)}px ${(W-x-w).toFixed(1)}px ${(H-y-h).toFixed(1)}px ${x.toFixed(1)}px round ${r.toFixed(1)}px)`;P[i].style.transform=`translate3d(${(x+w/2-W/2*s).toFixed(1)}px,${(y+h/2-H/2*s).toFixed(1)}px,0) scale(${s.toFixed(4)})`};
 draw=({x,y,w,h,r,e,W,H,sy})=>{const q=(sy-S0)/ST,open=e>=1;
  if(open){S[0].style.clipPath='none';P[0].style.transform=`scale(${mix(1,1.05,cl((sy-.9)/1.4)).toFixed(4)})`}else put(0,x,y,w,h,r,W,H);
  const gr=open?g.getBoundingClientRect():0;
  for(let i=1;i<4;i++){const t=cl((sy-S0-(i-1)*ST-HOLD)/OPEN);S[i].style.visibility=t>0?'visible':'hidden';if(!t)continue;
   if(t>=1){S[i].style.clipPath='none';P[i].style.transform=`scale(${mix(1,1.05,cl((q-i)/.8)).toFixed(4)})`;continue}
   const b=Q[i].getBoundingClientRect(),k=sm(t);put(i,mix(b.left-gr.left,0,k),mix(b.top-gr.top,0,k),mix(b.width,W,k),mix(b.height,H,k),mix(8,0,k),W,H)}
  const ui=cl((e-.9)/.1);nv.style.opacity=X.style.opacity=G.style.opacity=ui;
  const k=sy<S0?-1:Math.min(3,Math.floor((sy-S0+OPEN*.45)/ST));
  N.forEach((b,i)=>b.style.setProperty('--f',cl(i?(sy-S0-i*ST+OPEN*.45)/ST:(sy-S0)/(ST-OPEN*.45)).toFixed(3)));
  if(k!==c){T.forEach((t,i)=>{t.classList.toggle('on',i===k+1);t.classList.toggle('up',i<k+1)});N.forEach((b,i)=>b.classList.toggle('on',i===k));c=k}};
}

if(v==='2'){
 /* x,y = centre of each print from the centre of its group, w = width; d: desktop (1440x900), m: phone (390x780) */
 const D={0:[['s1',1.776,-452,-272,470],['s2',1.778,58,-300,430],['s4',1.776,506,-250,400],['s3',1.776,-500,262,390],['s5',1.778,-52,300,450],['s6',1.778,450,268,480]],
  1:[['b2',1.414,-500,-250,410],['b4',1.778,-26,-298,470],['b1',1.501,470,-262,440],['b5',1,-585,262,250],['b3',1.333,-240,292,380],['b7',1.778,215,300,460],['b6',1.778,612,250,290]],
  2:[['w1',1.6,-430,-262,520],['w4',1.6,118,-306,440],['w3',1.6,560,-240,360],['w5',1.6,-560,268,350],['w2',1.6,-120,292,470],['w7',1.6,398,288,470]],
  3:[['p2',.45,-560,-214,196],['p1',.45,-318,-318,196],['p3',.45,-76,-352,196],['p4',.45,166,-352,196],['p6',.45,408,-318,196],['p7',.45,650,-214,196],['p8',.45,-430,372,196],['p5',.45,-150,392,196],['p4',.45,130,392,196],['p7',.45,410,372,196]]};
 const M={0:[['s1',1.776,-24,-292,300],['s2',1.778,58,-142,250],['s3',1.776,-62,186,262],['s5',1.778,40,328,300]],
  1:[['b2',1.414,-62,-280,270],['b5',1,136,-292,112],['b1',1.501,70,-138,216],['b4',1.778,-70,-128,0],['b3',1.333,-70,196,226],['b6',1.778,122,176,150],['b7',1.778,24,340,320]],
  2:[['w1',1.6,-20,-284,320],['w4',1.6,64,-134,220],['w2',1.6,-54,186,270],['w7',1.6,34,334,300]],
  3:[['p2',.45,-122,-232,112],['p1',.45,0,-262,112],['p4',.45,122,-232,112],['p3',.45,-122,264,112],['p5',.45,0,234,112],['p6',.45,122,264,112]]};
 let ln,C,built;
 st.innerHTML=`<div class="o2"><div class="o2-w"></div><div class="o2-h">${HEAD}<p>Strategy, branding, websites and products, from one team.</p></div><div class="o2-e"><h2 class="display">${END}</h2></div></div>`;
 const g=st.firstElementChild,w=g.querySelector('.o2-w'),h=g.querySelector('.o2-h'),en=g.querySelector('.o2-e');
 const build=()=>{const m=mob()||innerWidth/innerHeight<.9;if(built===m)return;built=m;g.classList.toggle('m',m);const A=m?M:D;
  w.innerHTML=(m?'':'<svg class="o2-l" width="2260" height="1380" viewBox="-1130 -690 2260 1380"><path class="a" d="M-1130-690H1130V690H-1130"/><path class="b" pathLength="1" d="M-1130-690H1130V690H-1130"/></svg>')+F.map((f,i)=>`<div class="o2-c c${i}"><div class="o2-t"><h3 class="display">${f[0]}</h3><p>${f[1]}</p></div>${A[i].filter(a=>a[4]).map(a=>`<figure class="${a[0][0]==='p'?'ph':''}" data-x="${a[2]}" data-y="${a[3]}" style="width:${a[4]}px;aspect-ratio:${a[1]}"><img src="${I('two-'+a[0])}" alt="" decoding="sync"></figure>`).join('')}</div>`).join('');
  ln=w.querySelector('.o2-l .b');C=[...w.querySelectorAll('.o2-c')].map(c=>({el:c,t:c.firstElementChild,f:[...c.querySelectorAll('figure')]}))};
 build();addEventListener('resize',build);
 const pos=(m)=>m?[[-262,-560],[262,-560],[262,560],[-262,560]]:[[-1130,-690],[1130,-690],[1130,690],[-1130,690]];
 const A0=1.12,MV=.62,HO=.34,ST=MV+HO;
 draw=({x,y,w:bw,h:bh,r,e,W,H,sy})=>{const m=built,PO=pos(m),k1=m?Math.min(W/390,H/790):Math.min(W/1440,H/880),k0=m?Math.min(W/930,H/2060):Math.max(W/3700,Math.min(W/3450,H/2250));
  const p=cl((sy-A0)/ST,0,5),i=Math.min(4,Math.floor(p)),t=sm(cl((p-i)*ST/MV)),cam=j=>j<0||j>3?{x:0,y:0,s:k0}:{x:PO[j][0],y:PO[j][1],s:k1},a=cam(i-1),b=cam(i===4?9:i);
  let s=Math.exp(mix(Math.log(a.s),Math.log(b.s),t));if(i>0&&i<4)s*=1-.3*Math.sin(Math.PI*t);
  const cx=mix(a.x,b.x,t),cy=mix(a.y,b.y,t),z=e<1?Math.max(bw/W,bh/H):1,ox=e<1?x+bw/2:W/2,oy=e<1?y+bh/2:H/2;
  g.style.clipPath=e<1?`inset(${y.toFixed(1)}px ${(W-x-bw).toFixed(1)}px ${(H-y-bh).toFixed(1)}px ${x.toFixed(1)}px round ${r.toFixed(1)}px)`:'none';
  w.style.transform=`translate3d(${(ox-cx*s*z).toFixed(2)}px,${(oy-cy*s*z).toFixed(2)}px,0) scale(${(s*z).toFixed(5)})`;
  if(ln){const z1=i<1?0:i>3?1:[0,2260,3640,5900][i-1]+[2260,1380,2260][i-1]*t;ln.style.strokeDashoffset=i<1?1:i>3?0:(1-z1/5900).toFixed(4)}
  const near=j=>(i===j?t:0)+(i-1===j?1-t:0);
  C.forEach((c,j)=>{const f=near(j),q=sm(cl(f*1.15-.1)),d=mix(.92,1,q);c.el.style.transform=`translate3d(${PO[j][0]}px,${PO[j][1]}px,0)`;
   c.t.style.transform=`translate(-50%,-50%) scale(${mix(m?.7:.62,1,q).toFixed(4)})`;c.t.style.setProperty('--f',q.toFixed(3));
   c.f.forEach((n,l)=>{const X=+n.dataset.x,Y=+n.dataset.y;n.style.transform=`translate3d(${(X*d).toFixed(1)}px,${(Y*d).toFixed(1)}px,0) translate(-50%,-50%)`})});
  const o0=i===0?cl(1-t*3.2):0,zz=s/k0;h.style.opacity=o0;h.style.transform=`translate(-50%,-50%) translate3d(${(ox-W/2-cx*s*z).toFixed(1)}px,${(oy-H/2-cy*s*z).toFixed(1)}px,0) scale(${(zz*z).toFixed(4)})`;h.style.visibility=o0?'visible':'hidden';
  const o1=i===4?cl((t-.62)/.38):0;en.style.opacity=o1;en.style.transform=`translate(-50%,-50%) scale(${mix(1.12,1,o1).toFixed(4)})`};
}
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href$="#services"]');if(a&&hero.offsetHeight){e.preventDefault();e.stopImmediatePropagation();jump(1)}},true);
})();
