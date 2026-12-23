import {base} from './base.js';import o1 from './o1.js';import o2 from './o2.js';
const v=new URLSearchParams(location.search).get('v')||window.__V||'1';base(v,({1:o1,2:o2})[v]||o1,v!=='2');
