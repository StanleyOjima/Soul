/* SOUL's dither draws the picture, and the SOUL box looks through it at the real thing */
import {cl,mix,sm,I} from './base.js';
export default(cv,s,g)=>{
 const gl=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true});const bx=document.createElement('span');bx.className='g-w';bx.innerHTML='<i></i><i></i><i></i><i></i>';g.insertBefore(bx,g.children[1]);if(!gl)return{fit(){},draw(){}};
 const sh=(t,c)=>{const o=gl.createShader(t);gl.shaderSource(o,c);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.log(gl.getShaderInfoLog(o));return o},p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
 gl.attachShader(p,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform sampler2D A,B;uniform vec2 res,wa,wb;uniform vec4 R,win;uniform float k,t,cell,g,mob,tm;
 float b2(vec2 a){a=floor(a);return fract(a.x/2.+a.y*a.y*.75);}
 float b8(vec2 a){return ((b2(a*.25)*.25+b2(a*.5))*.25+b2(a));}
 float h1(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5);}
 vec2 cov(vec2 q,vec2 w){float r=R.z/R.w,i=w.x/w.y;vec2 f=r>i?vec2(1.,i/r):vec2(r/i,1.);return (q-.5)*f+.5;}
 void main(){vec2 fc=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y),c=floor(fc/cell),cc=(c+.5)*cell,q=(cc-R.xy)/R.zw;
  float n=h1(floor(c/6.)),sw=smoothstep(0.,1.,clamp(k*1.9-(q.x*.45+(1.-q.y)*.25+n*.2),0.,1.));float dis=sin(3.14159*sw);
  vec2 off=(vec2(h1(floor(c/3.)+3.),h1(floor(c/3.)+9.))-.5)*dis*.10;
  float la=dot(texture2D(A,cov(q+off,wa)).rgb,vec3(.3,.59,.11)),lb=dot(texture2D(B,cov(q+off,wb)).rgb,vec3(.3,.59,.11)),L=mix(la,lb,sw);
  L=clamp((L-.08)/.74,0.,1.);
  float edge=mob>.5?smoothstep(1.02,.74,q.y):smoothstep(-.04,.34,q.x+(h1(floor(c/8.))-.5)*.1);float in_=step(0.,q.x)*step(q.x,1.)*step(0.,q.y)*step(q.y,1.);
  float d=(1.-L)*edge*in_*smoothstep(0.,1.,g*1.6-n*.6);d*=1.-.35*dis;
  float on=step(b8(c)+.012,d);vec3 col=vec3(.043,.043,.039);float al=on;
  vec2 f=(fc-win.xy)/win.zw;if(g>.6&&f.x>0.&&f.x<1.&&f.y>0.&&f.y<1.){vec2 z=(fc-R.xy)/R.zw;col=mix(texture2D(A,cov(z,wa)).rgb,texture2D(B,cov(z,wb)).rgb,step(.5,sw));al=1.;}
  gl_FragColor=vec4(col*al,al);}`));gl.linkProgram(p);gl.useProgram(p);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);gl.useProgram(p);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 const U=n=>gl.getUniformLocation(p,n),X=[];['strategy','branding','websites','products'].forEach((n,i)=>{const m=new Image();m.onload=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,m);for(const [a,c] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,c);X[i]={t,w:m.width,h:m.height}};m.src=I('dit-'+n)});
 const SP=[[.5,.4],[.3,.42],[.5,.36],[.52,.46]];let wx=null,wy;
 return{fit(){cv.width=s.W*s.dp;cv.height=s.H*s.dp},
 draw(s,tm){if(X.filter(Boolean).length<4)return;const u=cl(s.u,0,3),i=Math.min(2,Math.floor(u)),k=u-i,A=X[i],B=X[i+1],D=s.dp,x0=s.m?0:Math.round(s.W*.36),R=[x0,0,s.W-x0,s.m?s.ph*1.06:s.H];
  const z=s.m?Math.min(118,s.W*.31):Math.min(230,s.W*.15),a=SP[i],c=SP[i+1],kk=sm(k),ms=s.pt==='mouse'&&s.mx>x0+60;let tx=ms?s.mx:R[0]+R[2]*(mix(a[0],c[0],kk)+Math.sin(tm*.5)*.1),ty=ms?s.my:R[1]+R[3]*(mix(a[1],c[1],kk)+Math.cos(tm*.43)*.07);if(wx===null){wx=tx;wy=ty}wx+=(tx-wx)*.09;wy+=(ty-wy)*.09;
  const w=[wx-z/2,wy-z/2,z,z],o=cl((s.t-.6)/.3);bx.style.cssText=`width:${z}px;height:${z}px;transform:translate3d(${w[0].toFixed(1)}px,${w[1].toFixed(1)}px,0) scale(${mix(.6,1,o)});opacity:${o}`;
  gl.viewport(0,0,cv.width,cv.height);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,A.t);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,B.t);gl.uniform1i(U('A'),0);gl.uniform1i(U('B'),1);gl.uniform2f(U('res'),cv.width,cv.height);gl.uniform2f(U('wa'),A.w,A.h);gl.uniform2f(U('wb'),B.w,B.h);gl.uniform4f(U('R'),...R.map(q=>q*D));gl.uniform4f(U('win'),...(o>.5?w:[0,0,1,1].map(()=>-9)).map(q=>q*D));gl.uniform1f(U('k'),k);gl.uniform1f(U('cell'),Math.max(2,Math.round((s.m?3:4)*D)));gl.uniform1f(U('g'),s.t);gl.uniform1f(U('mob'),s.m?1:0);gl.drawArrays(gl.TRIANGLES,0,3)}}};
