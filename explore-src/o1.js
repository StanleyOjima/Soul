/* the SOUL mark is drawn on a grid, so it comes apart into blocks, and the same blocks build each word */
import * as T from 'three';import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';import MARK from './mark.json';import {cl,mix,sm} from './base.js';import wall from './wall.js';
const N=1060,K=0x0b0b0a,W=0xffffff,G=[0x16300f,0x2c5a18,0x4c8a24,0x79b935],P=0xefeee7;
let sd=7;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;
const shapes=()=>{const out=[];{const c=[];for(let z=0;z<5;z++)for(const [x,y] of MARK)c.push([x-11.5,10.5-y,2-z,1,1,1,z<2?K:(z%2?W:P)]);out.push({c,s:1.02,r:[.08,-.5,0],o:[0,0,0]})}
 { // strategy: a landscape with one clear route to the top
  const c=[],n=27,H=(x,y)=>{const f=(a,b,w,h)=>h*Math.exp(-((x-a)**2+(y-b)**2)/w);return 1+f(19,7,26,10)+f(6,9,20,4.6)+f(9,20,30,3.4)+f(22,21,16,3.2)};
  const rt=[];let x=2,y=25;const go=(a,b)=>{while(x!==a||y!==b){if(Math.abs(a-x)>Math.abs(b-y))x+=Math.sign(a-x);else y+=Math.sign(b-y);rt.push(x+','+y)}};go(2,17);go(13,17);go(13,13);go(19,12);go(19,7);const S=new Set(rt);
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){const h=Math.round(H(i,j)*2)/2,r=S.has(i+','+j);c.push([i-13,h/2-3,j-13,1,h+(r?.5:0),1,r?W:h>8?G[3]:h>5?G[2]:h>2.6?G[1]:G[0]])}
  for(let i=0;i<7;i++)c.push([19-13,8.7+i,7-13,.42,1,.42,K]);for(let a=0;a<5;a++)for(let b=0;b<3;b++)c.push([6.7+a,15.2-b,-6,1,1,.42,a===4&&b===1?0:W]);
  for(const [a,b] of [[2,25],[13,17]])for(const e of [0,1,2])c.push([a-13,H(a,b)-1.6+e,b-13,.8,.8,.8,K]);
  out.push({c:c.filter(q=>q[6]!==0),s:.86,r:[.52,.66,0],o:[0,-1.5,0]})}
 { // branding: a small identity: the mark on its tile, a letter card and the colours
  const c=[],MS=new Set(MARK.map(q=>q.join()));for(let y=0;y<26;y++)for(let x=0;x<26;x++){if((x===0||x===25)&&(y===0||y===25))continue;const on=MS.has((x-1)+','+(y-2));c.push([x-15.5,13.5-y,on?.75:0,1,1,on?2.5:1,on?W:K])}
  const AA=['...#.........','..#.#........','..#.#...###..','.#...#.....#.','.#...#..####.','.#####.#...#.','.#...#.#...#.','.#...#..####.'];for(let y=0;y<12;y++)for(let x=0;x<15;x++){const on=(AA[y-2]||'')[x-1]==='#';c.push([x+5.5,-3.5-y,4.5+(on?.4:0),1,1,on?1.8:1,on?K:W])}
  [G[3],G[1],K,W].forEach((k,j)=>{for(let y=0;y<4;y++)for(let x=0;x<4;x++)c.push([x+12.5,11.5-y-j*4.6+(j>2?999:0),2,1,1,1.4,k])});
  out.push({c:c.filter(q=>q[1]<500),s:.84,r:[.1,-.46,0],o:[-1,0,0]})}
 { // websites: a page, and a pointer in front of it
  const c=[],w=34,h=23;for(let y=0;y<h;y++)for(let x=0;x<w;x++){let k=P,z=1;if(y<2){k=K;z=1.5;if(y===0||x<1||x>4)k=K;if(y===1&&(x===1||x===2||x===3))k=[G[3],W,W][x-1]}
    else if(y===4&&((x>1&&x<6)))k=K;else if(y===4&&(x>20&&x<33&&x%4!==0))k=G[2];
    else if(x>1&&x<16&&(y===7||y===8)){k=K;z=2}else if(x>1&&x<12&&(y===10||y===11)){k=K;z=2}else if(x>1&&x<14&&y===13)k=0xb9c0ab;else if(x>1&&x<11&&y===14)k=0xb9c0ab;
    else if(x>1&&x<9&&(y===16||y===17)){k=G[3];z=2.4}else if(x>17&&x<32&&y>5&&y<19){const m=6+Math.abs(x-27)*.9,m2=9+Math.abs(x-21)*.8;k=y>Math.min(m+1,m2+1)?(y>14?G[0]:G[1]):G[3];z=y>Math.min(m+1,m2+1)?2.2:1.5;if((x-21)**2+(y-8)**2<3){k=W;z=2.4}}
    else if(y>19&&y<22&&x>1&&x<32&&(x-2)%10<8)k=0xd5d9c9;c.push([x-16.5,11-y,z/2,1,1,z,k])}
  ['X','XX','XXX','XXXX','XXXXX','XXXXXX','XXXXXXX','XXXXX','XX.XX','X...XX','....XX'].forEach((r,y)=>[...r].forEach((q,x)=>q==='X'&&[0,1].forEach(z=>c.push([x*.95+7,-4.5-y*.95,7+z*.9,.95,.95,.9,z?K:W]))));
  out.push({c,s:.8,r:[.1,-.46,0],o:[0,0,0]})}
 { // products: an app in use
  const c=[],w=15,h=30;const ph=(ox,oy,oz,ui)=>{for(let y=0;y<h;y++)for(let x=0;x<w;x++){if((x===0||x===w-1)&&(y===0||y===h-1))continue;const e=x===0||y===0||x===w-1||y===h-1,q=e?[K,1.8]:ui(x,y);c.push([ox+x-7,oy+14.5-y,oz+q[1]/2,1,1,q[1],q[0]])}};
  const R=new Set(['4,13','4,12','4,11','5,11','6,11','7,11','8,11','8,10','8,9','8,8','8,7','9,7','10,7','10,6','10,5']);
  ph(-4.6,1,3,(x,y)=>{if(y<17){if(R.has(x+','+y))return[W,1.9];if(x===4&&y===14||x===10&&y===4)return[K,3];return[(x*3+y*5)%11===0||(x%5===0)||(y%6===2)?G[2]:G[3],1]}if(y===17)return[P,1.4];if(y>18&&y<21&&x>1&&x<9)return[K,2];if(y===22&&x>1&&x<11)return[0xb9c0ab,1.4];if(y>23&&y<27&&x>1&&x<13)return[G[3],2.4];return[P,1.4]});
  ph(10.5,-2,-4,(x,y)=>{if(y<9)return y===4&&x>1&&x<10||y===6&&x>1&&x<7?[W,1.6]:[G[0],1];const k=(y-10)%6;if(y>9&&k<4&&x>1&&x<13)return x<5&&k>0&&k<3?[G[3],2]:x>5&&x<11&&k===1?[K,1.6]:[W,1.5];return[P,1]});
  for(let y=0;y<5;y++)for(let x=0;x<13;x++)c.push([x-19,8-y,8.4,1,1,1.2,x>0&&x<4&&y>0&&y<4?G[3]:x>4&&x<11&&y===1?K:x>4&&x<9&&y===3?0xb9c0ab:W]);
  out.push({c,s:.76,r:[.08,-.44,0],o:[-.6,0,0]})}
 return out};
export default(cv,s,g)=>{
 s.bgc=document.createElement('canvas');s.bgc.className='g-c';g.insertBefore(s.bgc,g.firstChild);
 const sw=document.createElement('div');sw.className='g-sw';sw.innerHTML='<button class="on">Green</button><button>Light green</button>';g.appendChild(sw);const TN=[[1.13,1.15,1.35],[1.42,1.27,3.0]];s.tint=TN[0];[...sw.children].forEach((b,i)=>b.addEventListener('click',()=>{s.tint=TN[i];g.classList.toggle('lt',i===1);[...sw.children].forEach((c,j)=>c.classList.toggle('on',j===i))}));
 const gl=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'});gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap;gl.toneMapping=T.NoToneMapping;
 const sc=new T.Scene(),cam=new T.PerspectiveCamera(24,1,1,400);cam.position.set(0,0,92);
 sc.add(new T.HemisphereLight(0xffffff,0xa6d95a,1.9));const sun=new T.DirectionalLight(0xffffff,2.5);sun.position.set(-26,44,46);sun.castShadow=true;sun.shadow.mapSize.set(s.m?1024:2048,s.m?1024:2048);Object.assign(sun.shadow.camera,{left:-34,right:34,top:34,bottom:-34,near:1,far:150});sun.shadow.radius=5;sun.shadow.bias=-.0012;sun.shadow.normalBias=.05;sc.add(sun);
 const rig=new T.Group();sc.add(rig);const wall_=new T.Mesh(new T.PlaneGeometry(400,400),new T.ShadowMaterial({opacity:.0,color:0x24500c}));wall_.position.z=-13;wall_.receiveShadow=true;sc.add(wall_);
 const me=new T.InstancedMesh(new RoundedBoxGeometry(.97,.97,.97,s.m?1:2,.09),new T.MeshStandardMaterial({roughness:.62,metalness:0}),N);me.castShadow=me.receiveShadow=true;me.frustumCulled=false;rig.add(me);
 const col=new T.Color(),SH=shapes().map(q=>{const L=q.c.slice(0,N).sort((a,b)=>Math.round(a[1])-Math.round(b[1])||a[0]-b[0]||a[2]-b[2]);while(L.length<N)L.splice(Math.floor(rn()*L.length),0,null);let pv=L.find(Boolean);
  return{...q,p:L.map(c=>{if(c){pv=c;col.setHex(c[6]);return[c[0],c[1],c[2],c[3],c[4],c[5],col.r,col.g,col.b]}col.setHex(pv[6]);return[pv[0],pv[1],pv[2]-.2,.001,.001,.001,col.r,col.g,col.b]})}});
 const RD=[...Array(N)].map((_,i)=>({d:i/N,v:rn()*2-1,w:rn(),z:rn()})),svg=document.querySelector('.ha-show .lmk')||document.querySelector('.ha-show svg'),bg=wall(s.bgc,s,false);
 const M=new T.Matrix4(),q=new T.Quaternion(),e=new T.Euler(),v=new T.Vector3(),z=new T.Vector3();let rx=0,ry=0,hw=30,hh=20;
 return{fit(){bg.fit();gl.setPixelRatio(s.dp);gl.setSize(s.W,s.H,false);cam.aspect=s.W/s.H;hh=Math.tan(12*Math.PI/180)*92;hw=hh*cam.aspect;cam.updateProjectionMatrix()},
 draw(s,tm){const u=Math.min(3.9999,s.tr+s.u),i=Math.floor(u),t=u-i,A=SH[i],B=SH[i+1],Q=sm(t);bg.draw(s,u,tm);
  rx+=((s.pt==='mouse'?s.py*.1:0)-rx)*.06;ry+=((s.pt==='mouse'?s.px*.2:0)-ry)*.06;
  /* the logo leaves the hero box as blocks and settles where the work will stand */
  const pxw=2*hh/s.H,LP=svg?svg.clientWidth||34:34,g=sm(cl((s.sy-.34)/.62)),gw=Math.min(mix(LP,Math.min(s.W*.34,s.H*.4),sm(cl((s.sy-.14)/.4))),Math.min(s.bw,s.bh)*.74)/24*pxw;
  const sz=s.m?Math.min(hw/17.5,hh*(s.ph/s.H)/18.2):Math.min(hw*.54/16.4,hh/18),px=s.m?0:hw*.445,py=s.m?hh*(1-s.ph/s.H):0,H0=Math.sin(Math.PI*Q);
  rig.position.set(mix((s.bx-s.W/2)*pxw,px,g),mix((s.H/2-s.by)*pxw,py,g)+Math.sin(tm*.7)*.12*g,0);rig.scale.setScalar(mix(gw/A.s,sz,g));const y0=sm(cl((s.sy-.16)/.8));
  rig.rotation.set((mix(A.r[0],B.r[0],Q)+rx+Math.sin(tm*.5)*.02)*g,mix(0,mix(A.r[1],B.r[1],Q)-Math.PI*2,y0)+(ry+Math.sin(tm*.37)*.06)*g,0);wall_.position.z=s.m?-6.5:-13;wall_.material.opacity=.3*g;
  const ss=mix(A.s,B.s,Q),oy=mix(A.o[1],B.o[1],Q),ox=mix(A.o[0],B.o[0],Q);
  /* blocks travel in rows, lowest first, so one thing is taken down as the next goes up */
  for(let n=0;n<N;n++){const a=A.p[n],b=B.p[n],r=RD[n],k=sm(cl(t*1.75-r.d*.6-r.w*.15)),f=Math.sin(Math.PI*k),y2=k*k*(3-2*k);
   v.set((mix(a[0],b[0],k)+r.v*1.1*f+ox)*ss,(mix(a[1],b[1],y2)+f*(1.2+r.w*1.6)+oy)*ss,(mix(a[2],b[2],k)+f*(3+r.z*5))*ss);const m=(1-.22*f)*ss;z.set(mix(a[3],b[3],k)*m,mix(a[4],b[4],k)*m,mix(a[5],b[5],k)*m);
   e.set(r.v*.5*f,r.v*.7*f,0);q.setFromEuler(e);M.compose(v,q,z);me.setMatrixAt(n,M);col.setRGB(mix(a[6],b[6],k),mix(a[7],b[7],k),mix(a[8],b[8],k));me.setColorAt(n,col)}
  me.instanceMatrix.needsUpdate=true;me.instanceColor.needsUpdate=true;gl.render(sc,cam)}}};
