/* Exploration only: "Why SOUL" and "What we do" as one section: the list on the left, a flip pad on a desk on the right */
(()=>{const R=document.documentElement,st=document.getElementById('studio'),hero=document.getElementById('top');R.classList.add('xl','fp');
const I=n=>(window.__A||{})[n]||'/assets/img/'+n+'.webp',cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,sm=t=>t*t*t*(t*(t*6-15)+10);
const F=[['Strategy','We test the idea, find the customer and plan what to do first.'],['Branding','Logos, identity and graphics that work as one system.'],['Websites','Clear websites that bring the right people in, designed and built by us.'],['Products','Apps and tools built around how your business actually runs.']];
/* screens of scroll: statement, move to the left, then each craft holds and its page turns */
const S1=1.32,S2=1.86,HOLD=.36,TURN=.46,ST=HOLD+TURN;
st.innerHTML=`<div class="fp-r"><div class="fp-b"><span class="label">Why SOUL?</span><p>One team takes you from the first plan to the finished product.</p></div><h2 class="display">Good ideas need<br>more than ideas.</h2><span class="label fp-k">Why SOUL?</span>
<ul class="fp-l">${F.map(f=>`<li><button type="button"><b class="display"><i>${f[0]}</i></b><span><em>${f[1]}</em></span></button></li>`).join('')}</ul>
<div class="fp-p"><div class="fp-s"><img src="${I('pad-plate')}" alt="A flip pad on a dark green desk. Its pages show Relay Logistics: the strategy, the brand, the website and the app."><canvas></canvas><img class="rg" src="${I('pad-rings')}" alt=""></div></div></div>`;
const g=st.firstElementChild,b=g.querySelector('.fp-b'),h=g.querySelector('h2'),k0=g.querySelector('.fp-k'),l=g.querySelector('.fp-l'),L=[...l.children],P=g.querySelector('.fp-p'),sc=P.firstElementChild,[plate,rings]=sc.querySelectorAll('img'),cv=sc.querySelector('canvas');
const jump=y=>{const t=hero.offsetTop+y*innerHeight;window.__lenis?window.__lenis.scrollTo(t,{duration:1.2}):scrollTo({top:t,behavior:'smooth'})};
L.forEach((n,i)=>n.firstElementChild.addEventListener('click',()=>jump(S2+i*ST+HOLD*.35)));

/* the pad: the camera is solved from the photo, so a turning page sits in the same space as the desk. Units are the photo's own pixels. */
const CAM=[[1536.62461, -476.32276, -1620.19974, 5004.55043], [-124.60908, 1997.52468, -907.64863, 1225.88489], [-0.46924, -0.20457, -0.8592, 5.94553]],ASP=1.4400000000000002,TOP=[841.73,206.19,1369.55,198.57],N=26,gl=cv.getContext('webgl',{antialias:true,alpha:true,premultipliedAlpha:true});let U,vb,V=null,T=[],ready=0,last='';
if(gl){
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},pr=gl.createProgram();
 gl.attachShader(pr,sh(gl.VERTEX_SHADER,`attribute vec4 a;attribute float s;uniform vec4 r0,r1,r2,v;varying vec2 uv;varying float z,l;void main(){vec4 p=vec4((a.x*1.009-.0045)*${ASP.toFixed(4)},a.y*1.009-.004,a.z,1.);vec3 q=vec3(dot(r0,p),dot(r1,p),dot(r2,p));uv=vec2(a.x,a.w);z=a.z;l=s;vec2 c=(q.xy-v.xy*q.z)/v.zw*2.;gl_Position=vec4(c.x-q.z,q.z-c.y,0.,q.z);}`));
 gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform sampler2D t;uniform float sd,H,pk;uniform vec4 v,tp;varying vec2 uv;varying float z,l;void main(){vec2 p=v.xy+vec2(gl_FragCoord.x,H-gl_FragCoord.y)*pk;float ln=tp.y+(p.x-tp.x)*(tp.w-tp.y)/(tp.z-tp.x);if(z<-.004&&p.y>ln)discard;vec3 c=!gl_FrontFacing?texture2D(t,uv).rgb:vec3(.97,.96,.93)*mix(.94,1.,uv.y);gl_FragColor=vec4(c*l*(1.-sd*(1.-uv.y*.55)),1.);}`));
 gl.linkProgram(pr);gl.useProgram(pr);U=n=>gl.getUniformLocation(pr,n);vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);
 const A=gl.getAttribLocation(pr,'a'),S=gl.getAttribLocation(pr,'s');gl.enableVertexAttribArray(A);gl.enableVertexAttribArray(S);gl.vertexAttribPointer(A,4,gl.FLOAT,false,20,0);gl.vertexAttribPointer(S,1,gl.FLOAT,false,20,16);
 CAM.forEach((r,i)=>gl.uniform4f(U('r'+i),...r));gl.uniform4f(U('tp'),...TOP);gl.frontFace(gl.CCW);
 const an=gl.getExtension('EXT_texture_filter_anisotropic');
 for(let i=0;i<4;i++){const m=new Image();m.onload=()=>{const c=document.createElement('canvas');c.width=c.height=innerWidth>760?2048:1024;c.getContext('2d').drawImage(m,0,0,c.width,c.height);const t=T[i]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,c);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);if(an)gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,8);ready++;last='';hold&&paint(hold)};m.src=I('pad-'+(i+1))}
}
let hold=null,locs;
const sheet=(tex,th,cu,sd)=>{const d=new Float32Array((N+1)*2*5);let y=0,z=0;for(let i=0;i<=N;i++){const s=i/N,p=th+cu*s;if(i){const q=th+cu*(s-.5/N);y+=Math.cos(q)/N;z+=Math.sin(q)/N}
  const li=th?cl(1-.30*Math.abs(Math.sin(p))+.05*Math.sin(p*2),.55,1.04):1;for(let x=0;x<2;x++)d.set([x,y,z,s,li],(i*2+x)*5)}
 gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.bindTexture(gl.TEXTURE_2D,tex);gl.uniform1f(locs.sd,sd);gl.drawArrays(gl.TRIANGLE_STRIP,0,(N+1)*2)};
const paint=q=>{hold=q;if(!gl||ready<4||!V)return;const i=Math.min(3,Math.floor(q)),t=i>2?0:q-i,key=i+'|'+t.toFixed(4)+'|'+V.k;if(key===last)return;last=key;
 locs=locs||{sd:U('sd'),v:U('v'),H:U('H'),pk:U('pk')};gl.viewport(0,0,cv.width,cv.height);gl.uniform4f(locs.v,V.x,V.y,V.w,V.h);gl.uniform1f(locs.H,cv.height);gl.uniform1f(locs.pk,V.w/cv.width);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
 if(!t){sheet(T[i],0,0,0);return}
 const th=t*5.35,cu=1.15*Math.sin(t*Math.PI*2),lift=cl(t*7),far=cl((t-.12)/.3);           // up over the rings and down the back
 const under=()=>sheet(T[i+1],0,0,.5*lift*(1-far)),turn=()=>sheet(T[i],th,cu,0);
 if(th>3.0){turn();under()}else{under();turn()}};

let dim;const fit=()=>{const W=innerWidth,H=g.clientHeight||innerHeight,m=W<=760||W/H<.9,pw=m?W:W-Math.round(W*.45),ph=m?Math.round(H*(H<720?.43:H<800?.47:.51)):H;g.classList.toggle('m',m);
 P.style.cssText=`left:${W-pw}px;top:0;width:${pw}px;height:${ph}px`;
 const k=m?Math.max(W/690,ph/800):Math.max(pw/790,ph/864),vw=pw/k,vh=ph/k,x=cl(1088-vw/2,560,1536-vw),y=cl((m?405:425)-vh/2,0,864-vh),dp=Math.min(devicePixelRatio||1,2);
 V={x,y,w:vw,h:vh,k:[pw,ph,dp].join()};cv.width=pw*dp;cv.height=ph*dp;const at=(n,X,Y,w)=>{n.style.cssText=`left:${((X-x)*k).toFixed(2)}px;top:${((Y-y)*k).toFixed(2)}px;width:${(w*k).toFixed(2)}px`};at(plate,560,0,976);at(rings,831.5,178.5,548);
 h.style.transform='none';const hw=h.offsetWidth,hh=h.offsetHeight,gx=parseFloat(getComputedStyle(b).paddingLeft);
 dim={W,H,m,pw,ph,hw,hh,gx,s:m?.6:Math.min(1,(W*.45-gx*2.2)/hw*.74)};last='';hold!==null&&paint(hold)};
fit();addEventListener('resize',fit);document.fonts&&document.fonts.ready.then(fit);
let c=-2;
window.__box=({x,y,w,h:bh,r,e,W,H,sy})=>{g.style.clipPath=e<1?`inset(${y.toFixed(1)}px ${(W-x-w).toFixed(1)}px ${(H-y-bh).toFixed(1)}px ${x.toFixed(1)}px round ${r.toFixed(1)}px)`:'none';
 const d=dim,a=cl((sy-.74)/.18),t=sm(cl((sy-S1)/(S2-S1))),cx=(W-d.hw)/2,cy=(H-d.hh)/2-(d.m?20:26),ty=d.m?d.ph-d.hh*.5:Math.max(112,H*.135);
 h.style.opacity=d.m?a*(1-cl(t*2.2)):a;h.style.transform=`translate3d(${mix(cx,d.m?cx:d.gx,t).toFixed(1)}px,${(mix(cy,ty,t)+(1-a)*34).toFixed(1)}px,0) scale(${mix(1,d.s,t).toFixed(4)})`;
 b.style.opacity=a*(1-cl(t*3));b.style.setProperty('--y',((H/2)+(1-a)*34).toFixed(1)+'px');b.style.setProperty('--h',(d.hh/2).toFixed(1)+'px');k0.style.opacity=d.m?0:cl((t-.7)/.3);k0.style.top=(ty-32)+'px';
 P.style.clipPath=d.m?`inset(0 0 ${((1-t)*100).toFixed(2)}% 0)`:`inset(0 0 0 ${((1-t)*100).toFixed(2)}%)`;sc.style.transform=d.m?`translate3d(0,${((1-t)*-60).toFixed(1)}px,0)`:`translate3d(${((1-t)*120).toFixed(1)}px,0,0)`;P.style.visibility=t?'visible':'hidden';
 const u=cl((sy-S2)/ST,0,3.6),i=Math.min(3,Math.floor(u)),f=i>2?0:cl(((u-i)*ST-HOLD)/TURN);paint(i+f*f*(3-2*f)*(f<1?1:.99999));
 l.classList.toggle('in',t>.55);const n=t<.7?-1:i+(f>.16?1:0);if(n!==c){L.forEach((q,j)=>q.classList.toggle('on',j===n));c=n}};
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href$="#services"]');if(a&&hero.offsetHeight){e.preventDefault();e.stopImmediatePropagation();jump(1)}},true);
})();
