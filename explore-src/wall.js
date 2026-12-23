/* one photographed set. The sun crosses the wall as you scroll, and each pass brings the next piece of work */
import {cl,mix,I} from './base.js';import LQ from './lq.js';
/* phones get lighter files. Photos load as soon as the hero picture is in (or on the first scroll), never later than 2.5s, and try again if the network drops */
const SM=Math.min(screen.width,screen.height)<=600?'-m':'';
const first=new Promise(r=>{const h=document.querySelector('.hd-bg img');setTimeout(r,2500);['scroll','touchstart','wheel'].forEach(e=>addEventListener(e,r,{once:true,passive:true}));if(!h||h.complete)r();else{h.addEventListener('load',r,{once:true});h.addEventListener('error',r,{once:true})}});
const get=(m,n,i)=>{let k=0,w=0;const u=I(n+SM),go=()=>{w=0;m.src=u+(k?'&t='+k:'')},again=()=>{k++;w=setTimeout(go,Math.min(8000,700*k))};m.decoding='async';m.fetchPriority=i<4?'high':'low';m.onerror=()=>{if(k<8)again()};addEventListener('online',()=>{if(!(m.complete&&m.naturalWidth)){clearTimeout(w);k++;go()}});first.then(()=>setTimeout(go,i*40))};
const FS=`precision highp float;uniform sampler2D A,B,V;uniform vec2 res,off;uniform float sc,pos,gate,dim,D,pan,k,va,vb,vs;uniform vec3 sun;
float pane(vec2 p){vec2 q=vec2(p.x-p.y*.62,p.y+p.x*.30);float s=.014+.026*clamp(p.x+.4,0.,1.);float gx=q.x/.27,gy=(q.y+.14)/.34;vec2 c=fract(vec2(gx,gy));float mx=.045,my=.05;
 float a=smoothstep(mx-s/.27,mx+s/.27,c.x)*smoothstep(1.-mx+s/.27,1.-mx-s/.27,c.x)*smoothstep(my-s/.34,my+s/.34,c.y)*smoothstep(1.-my+s/.34,1.-my-s/.34,c.y);
 return a*smoothstep(-.02,.02,q.x)*smoothstep(.83,.79,q.x)*smoothstep(1.5,.85,q.y);}
// the display on the Websites set: x, y, w, h in the photo; the phone standing in front of it is left alone
const vec4 M=vec4(${(837.68/1536).toFixed(5)},${(134.28/864).toFixed(5)},${(527.45/1536).toFixed(5)},${(321.16/864).toFixed(5)});const vec2 P=vec2(${(1380/1536).toFixed(5)},${(309/864).toFixed(5)});
vec3 pic(sampler2D T,vec2 t,float live){vec3 c=texture2D(T,t).rgb;if(live>.5){vec2 m=(t-M.xy)/M.zw;if(m.x>0.&&m.x<1.&&m.y>0.&&m.y<1.){vec2 d=(t-P)*vec2(1536.,864.);float r=14.;vec2 e=max(vec2(r)-d,0.);if(!(d.x>0.&&d.y>0.&&length(e)<r)){float y=vs+m.y;c=texture2D(V,vec2(m.x,clamp(mod(y,4.)/4.,.0008,.9992))).rgb;}}}return c;}
void main(){vec2 f=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y)/D;vec2 u=(f-off)/sc;u.x-=pan;float X=u.x*.5625;float low=max(u.y-.985,0.);float y=u.y<0.?abs(mod(-u.y+.11,.22)-.11):(low>0.?.985:u.y);
 vec2 t=vec2(X<0.?.2-abs(mod(-X,.4)-.2):X,y);if(t.x>1.)t.x=2.-t.x;
 float g=k<=0.?0.:k>=1.?1.:1.-smoothstep(gate-.05,gate+.05,u.x-(u.y-.5)*.5);
 vec3 c=mix(pic(A,t,va),pic(B,t,vb),g);if(low>0.){float r=min(.03,abs(t.x-.4818)*.9);vec3 e=vec3(0.);for(int i=0;i<13;i++){vec2 q=vec2(t.x+r*(float(i)/6.-1.),.985-mod(float(i)*.0043,.02));e+=mix(texture2D(A,q).rgb,texture2D(B,q).rgb,g);}c=mix(c,e/13.,min(low/.012,1.));}
 vec2 p=vec2(u.x+pan*.72-pos,u.y);float L=pane(p)+pane(p+vec2(1.95,0.));if(X>.485&&u.y>.665){L*=.62;}
 float gw=smoothstep(.14,.34,min(c.r,c.g)-c.b);vec3 sh=mix(vec3(.93),vec3(.835,.875,.80),gw)-dim*mix(vec3(.17),vec3(.17,.155,.15),gw);
 vec3 li=mix(vec3(1.03,1.02,1.),vec3(1.10,1.055,1.22)*sun,gw);gl_FragColor=vec4(min(c*mix(sh,li,L*(1.-dim*.25)),1.),1.);}`;
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* no WebGL: the same photos, crossfading */
function still(cv,s){const P=[1,2,3,4].map(i=>{const m=new Image();m.alt='';get(m,'set-'+i,i-1);m.style.cssText='background:url('+LQ[i-1]+') center/cover;position:absolute;max-width:none;opacity:0;transition:opacity .4s ease;-webkit-mask:linear-gradient(90deg,transparent 40%,#000 47%);mask:linear-gradient(90deg,transparent 40%,#000 47%)';cv.after(m);return m});
 return{fit(){const m=s.m,sc=m?Math.min(s.W/.895,s.ph/.60):Math.max(s.H,s.W*.5625),x=m?s.W/2-sc*1.3156:s.W-sc*16/9,y=m?Math.max(-sc*.12,s.ph-sc*.64):(s.H-sc)*.5+sc*.045;P.forEach(p=>{p.style.width=sc*16/9+'px';p.style.height=sc+'px';p.style.left=x+'px';p.style.top=y+'px'})},draw(s){const n=Math.round(cl(s.u,0,3));P.forEach((p,i)=>p.style.opacity=i===n&&s.t>.6?1:0)}}}
export default function wall(cv,s){
 const gl=cv.getContext('webgl',{alpha:false,antialias:false});if(!gl)return still(cv,s);const sh=(t,c)=>{const o=gl.createShader(t);gl.shaderSource(o,c);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.log(gl.getShaderInfoLog(o));return o},p=gl.createProgram();
 gl.attachShader(p,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);gl.useProgram(p);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 const U={};['A','B','V','res','off','sc','pos','gate','dim','D','pan','k','va','vb','vs','sun'].forEach(n=>U[n]=gl.getUniformLocation(p,n));
 const X=[],ld=(n,i)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,1,1,0,gl.RGB,gl.UNSIGNED_BYTE,new Uint8Array([184,229,96]));X[i]={t};const m=new Image(),up=(im,full)=>{if(!full&&X[i].ok)return;gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im);for(const[a,c]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,c);if(full)X[i].ok=1};
  if(LQ[i]){const q=new Image();q.onload=()=>up(q,0);q.src=LQ[i]}m.onload=()=>up(m,1);get(m,n,i)};
 ld('set-1',0);ld('set-2',1);ld('set-3',2);ld('set-4',3);ld('set-live',4);
 const SUN=[[1,1,.98],[1,1,.95],[1.01,.995,.9],[1.02,.985,.84]];let sc,ox,oy,v0=0;
 const A={fit(){const d=Math.max(1.5,Math.min(s.dp,s.m?2:1.6));cv.width=Math.round(s.W*d);cv.height=Math.round(s.H*d);cv._d=d;
   if(s.m){sc=Math.min(s.W/.895,s.ph/.60);ox=s.W/2-sc*1.3156;oy=Math.max(-sc*.12,s.ph-sc*.64)}else{sc=Math.max(s.H,s.W*.5625);ox=s.W-sc*16/9;oy=(s.H-sc)*.5+sc*.045}gl.viewport(0,0,cv.width,cv.height);s.lx=ox+sc*.8565;s.ly=oy+sc*.6655},
  draw(s,tm){if(RM)tm=0;const u=cl(s.u,0,2.9999),i=Math.floor(u),k=u-i,e=k*k*(3-2*k),rest=s.m?.98:.40,ps=rest+1.95*e+Math.sin(tm*.16)*.014,a=SUN[i],b=SUN[i+1],pan=(1-s.t)*(s.m?s.W/sc+.12:Math.max(.9,(s.W-ox)/sc-.80));
   /* the Vista Craft display pages through the site while it is on show */
   const on=u>1.5&&u<2.5;if(!on)v0=tm;const T=Math.max(0,tm-v0-1.2)/3,fl=Math.floor(T),fr=cl((T-fl)*3-1.9,0,1),vs=fl+fr*fr*(3-2*fr);
   gl.uniform2f(U.res,cv.width,cv.height);gl.uniform1f(U.D,cv._d);gl.uniform2f(U.off,ox,oy);gl.uniform1f(U.sc,sc);gl.uniform1f(U.pan,pan);gl.uniform1f(U.pos,ps);gl.uniform1f(U.gate,(s.m?.62:.55)+1.62*cl((e-.22)/.56));gl.uniform1f(U.k,k>=.999?1:e);gl.uniform1f(U.dim,Math.pow(Math.sin(Math.PI*e),1.4));gl.uniform3f(U.sun,mix(a[0],b[0],e),mix(a[1],b[1],e),mix(a[2],b[2],e));gl.uniform1f(U.va,i===2&&X[4].ok?1:0);gl.uniform1f(U.vb,i===1&&X[4].ok?1:0);gl.uniform1f(U.vs,vs%4);
   [[U.A,X[i]],[U.B,X[i+1]],[U.V,X[4]]].forEach(([n,x],j)=>{gl.activeTexture(gl.TEXTURE0+j);gl.bindTexture(gl.TEXTURE_2D,x.t);gl.uniform1i(n,j)});gl.drawArrays(gl.TRIANGLES,0,3)}}
 cv.addEventListener('webglcontextlost',()=>{const f=still(cv,s);cv.style.visibility='hidden';A.fit=f.fit;A.draw=f.draw;f.fit()});return A}
