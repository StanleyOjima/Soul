import wall from './wall.js';import {cl} from './base.js';
const N=[['Relay Logistics','Strategy'],['Pantech','Brand identity'],['Vista Craft','Website'],['Relay Logistics','Customer and rider app']];
export default(cv,s,g)=>{const w=wall(cv,s),c=document.createElement('div');c.className='g-cap';c.innerHTML=N.map(n=>`<p><b>${n[0]}</b>${n[1]}</p>`).join('');g.appendChild(c);const P=[...c.children];let k=-2;
 return{fit(){w.fit();c.style.left=(s.m?0:s.lx)+'px';c.style.top=s.ly+'px';c.style.display=s.m&&(s.ph-s.ly)<-1e3?'none':''},draw(s,tm){w.draw(s,tm);const u=cl(s.u,0,3),i=Math.floor(u),f=u-i,n=s.t<.97?-1:f<.12?i:f>.86?i+1:-1;if(n!==k){P.forEach((p,j)=>p.classList.toggle('on',j===n));k=n}}}};
