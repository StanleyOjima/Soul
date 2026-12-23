/* the painted wall: a photographed set, with the window light moving over it */
import {cl,mix,sm,I} from './base.js';
const FS=`precision highp float;uniform sampler2D W,A,B;uniform vec2 res,off;uniform float sc,pos,gate,hA,hB,led,dim,D;uniform vec3 sun,tint;
float pane(vec2 p){ // one tall window, leaning with the sun
 vec2 q=vec2(p.x-p.y*.62,p.y+p.x*.30);float s=.012+.022*clamp(p.x+.4,0.,1.);float v=0.;
 float gx=q.x/.27,gy=(q.y+.14)/.34;vec2 c=fract(vec2(gx,gy));float mx=.045,my=.05;
 float a=smoothstep(mx-s/.27,mx+s/.27,c.x)*smoothstep(1.-mx+s/.27,1.-mx-s/.27,c.x)*smoothstep(my-s/.34,my+s/.34,c.y)*smoothstep(1.-my+s/.34,1.-my-s/.34,c.y);
 return a*smoothstep(-.02,.02,q.x)*smoothstep(.83,.79,q.x)*smoothstep(1.42,.9,q.y);}
void main(){vec2 f=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y)/D;vec2 u=(f-off)/sc; // u.x 0..16/9, u.y 0..1 of the photo
 float uy=u.y<0.?-u.y:u.y;float low=max(uy-.985,0.);if(low>0.)uy=.985-abs(mod(low+.1,.2)-.1);
 vec2 t=vec2(u.x*.5625,uy);vec3 c;
 if(led>.5)c=texture2D(W,vec2(abs(1.-mod(t.x+1.,2.)),t.y)).rgb;else c=texture2D(W,abs(1.-mod(u*vec2(.62,.9)+1.,2.))).rgb;
 float r=(t.x-.47)/.53,fe=smoothstep(0.,.05,r)*step(r,1.)*step(low,0.)*step(0.,u.y);vec2 o=vec2(r,uy);
 if(led>.5&&r>0.){float g=smoothstep(gate-.06,gate+.06,u.x-(u.y-.5)*.62);vec3 a=mix(c,texture2D(A,o).rgb,hA),b=mix(c,texture2D(B,o).rgb,hB);c=mix(c,mix(b,a,g),fe);}
 vec2 p=vec2(u.x-pos,u.y);if(led>.5&&u.y>.778)p.x+=(u.y-.778)*.5;float L=pane(p)+pane(p+vec2(1.95,0.));L*=led>.5&&u.y>.778?.72:1.;
 vec3 amb=vec3(1.)-dim*vec3(.185,.18,.17);vec3 k=c*tint*amb;float wh=1.-.86*smoothstep(.35,.8,min(k.r,min(k.g,k.b)));float gw=smoothstep(.16,.32,min(c.r,c.g)-c.b);vec3 gn=mix(vec3(.27,.26,.235),vec3(.30*sun.r,.245*sun.g,.95*sun.b),gw);vec3 lit=k*(1.+L*gn*wh*(led>.5?1.:.62));gl_FragColor=vec4(min(lit,1.),1.);}`;
export default function wall(cv,s,led){
 const gl=cv.getContext('webgl',{alpha:false,antialias:false});if(!gl)return{fit(){},draw(){}};const sh=(t,c)=>{const o=gl.createShader(t);gl.shaderSource(o,c);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.log(gl.getShaderInfoLog(o));return o},p=gl.createProgram();
 gl.attachShader(p,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);gl.useProgram(p);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 const U={};['W','A','B','res','off','sc','pos','gate','hA','hB','led','dim','D','sun','tint'].forEach(n=>U[n]=gl.getUniformLocation(p,n));
 const X=[],ld=(n,i)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,1,1,0,gl.RGB,gl.UNSIGNED_BYTE,new Uint8Array([156,199,57]));X[i]={t,ok:0};const m=new Image();m.onload=()=>{gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,m);for(const[a,c]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,c);X[i].ok=1};m.src=I(n)};
 ld(led?'set-0':'set-wall',0);if(led)[1,2,3,4].forEach(i=>ld('set-'+i,i));
 const SUN=[[1,.99,.86],[1,.98,.82],[1,.97,.76],[1,.93,.66],[1,.88,.55]];let sc,ox,oy;
 return{fit(){const d=Math.min(s.dp,s.m?2:1.5);cv.width=Math.round(s.W*d);cv.height=Math.round(s.H*d);cv._d=d;
   if(s.m&&led){sc=Math.min(s.W/.845,s.ph/.66);ox=s.W/2-sc*1.2945;oy=Math.max(-sc*.13,s.ph-sc*.815)}else{sc=Math.max(s.H,s.W*.5625);ox=(s.W-sc*16/9)*(led?.72:.5);oy=(s.H-sc)*.5}gl.viewport(0,0,cv.width,cv.height)},
  /* q runs 0 (empty set) to 4 (the last word); every whole step is one pass of the sun */
  draw(s,q,tm){const i=Math.min(led?3:9,Math.floor(q)),k=q-i,e=k*k*(3-2*k),rest=s.m?.72:.34,ps=rest+1.95*e+Math.sin(tm*.12)*.012,a=SUN[Math.min(4,i)],b=SUN[Math.min(4,i+1)];
   gl.uniform2f(U.res,cv.width,cv.height);gl.uniform1f(U.D,cv._d);gl.uniform2f(U.off,ox,oy);gl.uniform1f(U.sc,sc);gl.uniform1f(U.pos,ps);gl.uniform1f(U.gate,ps-.36);gl.uniform1f(U.led,led?1:0);gl.uniform1f(U.dim,Math.sin(Math.PI*e)*(led?.8:.35)+(led?.12:0));gl.uniform3f(U.sun,mix(a[0],b[0],e),mix(a[1],b[1],e),mix(a[2],b[2],e));gl.uniform3f(U.tint,...(s.tint||[1,1,1]));
   if(led){const A=X[Math.max(1,i)],B=X[Math.min(4,i+1)];gl.uniform1f(U.hA,i===0?0:A.ok);gl.uniform1f(U.hB,B.ok);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,A.t);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,B.t);gl.uniform1i(U.A,1);gl.uniform1i(U.B,2)}
   gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,X[0].t);gl.uniform1i(U.W,0);gl.drawArrays(gl.TRIANGLES,0,3)}}}
