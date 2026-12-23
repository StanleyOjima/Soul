import wall from './wall.js';
/* one photographed set: each time the sun crosses the wall, the next piece of work is standing there */
export default(cv,s)=>{const w=wall(cv,s,true);return{fit(){w.fit()},draw(s,tm){w.draw(s,Math.min(3.9999,Math.max(0,(s.tr-.3)/.7)+s.u),tm)}}};
