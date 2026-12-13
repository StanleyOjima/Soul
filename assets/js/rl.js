/* Relay case study: the track hero and the one-parcel scroll */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- hero: lanes of a track, a light that hands off lane to lane ---------- */
  const stage = document.querySelector('.rl-stage');
  if (stage) {
    const cv = stage.querySelector('canvas'), ctx = cv.getContext('2d');
    const steps = [...stage.querySelectorAll('.rl-steps li')];
    const TEAL = [99, 170, 171], ICE = [218, 243, 243];
    let W = 0, H = 0, D = 1, L = 9, geo = null, visible = true;
    let lane = 0, pos = 0, run = 0, hand = 0, last = 0, boost = 0, px = -1, py = -1;
    let mob = false;
    function size() {
      const r = stage.getBoundingClientRect(); if (!r.width || getComputedStyle(cv).display === 'none') { W = 0; return; } D = Math.min(devicePixelRatio || 1, 2);
      W = r.width; H = r.height; cv.width = W * D; cv.height = H * D; ctx.setTransform(D, 0, 0, D, 0, 0);
      mob = H > W; L = mob ? 8 : 9;
      // the long axis of the track follows the long side of the frame: across on a laptop, upright on a phone
      const along = mob ? H : W, across = mob ? W : H;
      const rx = Math.min(along * (mob ? .4 : .36), across * 1.6), ry = Math.min(across * (mob ? .44 : .34), rx * .62);
      geo = { cx: W / 2, cy: H / 2, rx, ry, gap: Math.max(9, ry * (mob ? .1 : .075)) };
    }
    // a stadium (two straights, two half circles) for lane k: point at t in 0..1
    function lanePath(k) {
      const g = geo, inset = (L - 1 - k) * g.gap, a = g.rx - inset, b = g.ry - inset, r = b, s = Math.max(0, a - r);
      const per = 4 * s + 2 * Math.PI * r;
      const m = mob ? (u, v) => [g.cx - v, g.cy - u] : (u, v) => [g.cx + u, g.cy + v];
      return { per, at(t) {
        let d = ((t % 1) + 1) % 1 * per;
        if (d < 2 * s) return m(-s + d, r);
        d -= 2 * s; if (d < Math.PI * r) { const q = Math.PI / 2 - d / r; return m(s + r * Math.cos(q), r * Math.sin(q)); }
        d -= Math.PI * r; if (d < 2 * s) return m(s - d, -r);
        d -= 2 * s; const q = -Math.PI / 2 - d / r; return m(-s + r * Math.cos(q), r * Math.sin(q));
      } };
    }
    function stroke(path, t0, t1, col, a, w) {
      ctx.beginPath(); const n = Math.max(2, Math.ceil((t1 - t0) * path.per / 6));
      for (let i = 0; i <= n; i++) { const p = path.at(t0 + (t1 - t0) * i / n); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }
      ctx.strokeStyle = `rgba(${col},${a})`; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.stroke();
    }
    const DASH = [[.62, .04], [.18, .03], [.09, .025], [.31, .05], [.13, .02], [.45, .06], [.07, .02], [.22, .035], [.11, .03]];
    function draw(now) {
      if (!visible || !W) { last = now; return requestAnimationFrame(draw); }
      const dt = Math.min(48, now - (last || now)) / 1000; last = now;
      ctx.clearRect(0, 0, W, H);
      const lw = Math.max(mob ? 3.2 : 2.5, geo.gap * (mob ? .38 : .34));
      for (let k = 0; k < L; k++) {                         // the lanes: dashes that drift, each lane its own rhythm
        const p = lanePath(k), [seg, gp] = DASH[k % DASH.length], off = (now / 1000) * (.006 + k * .0015) * (k % 2 ? 1 : -1);
        let near = 0;
        if (px >= 0) near = Math.max(0, 1 - Math.abs(Math.hypot(px - geo.cx, py - geo.cy) - (geo.ry - (L - 1 - k) * geo.gap)) / (geo.gap * 2.5)) * .35;
        for (let t = 0; t < 1; t += seg + gp) stroke(p, t + off, t + off + seg, TEAL.join(','), (mob ? .34 : .2) + near + (k === lane ? .12 : 0), lw);
      }
      if (!RM) {                                            // the runner: one light on one lane, handed to the next
        const sp = (.16 + boost * .22) * dt; boost *= .96; pos += sp; run += sp;
        const p = lanePath(lane);
        stroke(p, pos - .14, pos, TEAL.join(','), .35, lw * 1.2); stroke(p, pos - .07, pos, ICE.join(','), .45, lw * 1.25); stroke(p, pos - .025, pos, ICE.join(','), .95, lw * 1.3);
        const hd = p.at(pos); ctx.beginPath(); ctx.arc(hd[0], hd[1], lw * 1.6, 0, 7); ctx.fillStyle = `rgb(${ICE})`;
        ctx.shadowColor = `rgba(${TEAL},.9)`; ctx.shadowBlur = 18; ctx.fill(); ctx.shadowBlur = 0;
        if (run >= .62) { run = 0;                                   // hand-off: the next lane takes it from here
          lane = (lane + 1) % L; hand++;
          const s = hand % steps.length; steps.forEach((li, i) => { li.classList.toggle('on', i <= s); li.classList.toggle('cur', i === s); });
        }
      }
      requestAnimationFrame(draw);
    }
    size(); addEventListener('resize', size);
    new IntersectionObserver(e => { visible = e[0].isIntersecting; }).observe(stage);
    stage.addEventListener('pointermove', e => { const r = stage.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top; boost = Math.min(1, boost + .08); });
    stage.addEventListener('pointerleave', () => { px = -1; });
    steps[0] && steps[0].classList.add('on', 'cur');
    requestAnimationFrame(draw);
  }

  /* ---------- one parcel: both apps move together. Laptop: driven by scroll. Phone: plays by itself, tap to step ---------- */
  const sync = document.querySelector('.rl-sync');
  if (sync) {
    const st = [...sync.querySelectorAll('.rl-rec li')], cu = [...sync.querySelectorAll('.rl-cu img')], ri = [...sync.querySelectorAll('.rl-ri img')];
    const cnt = sync.querySelector('.rl-cnt b'), lab = sync.querySelector('.rl-cnt span'), bar = sync.querySelector('.rl-prog i');
    const seg = [...sync.querySelectorAll('.rl-seg i')], say = sync.querySelector('.rl-say');
    const mq = matchMedia('(max-width:760px)'), STEP = 2800;
    let cur = -1, timer = 0, vis = false;
    sync.style.setProperty('--step', STEP + 'ms');
    function set(i) {
      if (i === cur) return; cur = i;
      st.forEach((li, k) => { li.classList.toggle('on', k === i); li.classList.toggle('done', k < i); });
      cu.forEach((im, k) => im.classList.toggle('on', k === i)); ri.forEach((im, k) => im.classList.toggle('on', k === i));
      seg.forEach((sg, k) => { sg.classList.remove('on'); sg.classList.toggle('done', k < i); });
      if (seg[i]) { void seg[i].offsetWidth; seg[i].classList.add('on'); }
      if (cnt) cnt.textContent = String(i + 1).padStart(2, '0'); if (lab) lab.textContent = st[i].dataset.l;
      if (say) say.textContent = st[i].querySelector('span').textContent;
    }
    function go() {
      if (mq.matches) return;
      const r = sync.getBoundingClientRect(), h = sync.offsetHeight - innerHeight;
      const p = Math.min(.9999, Math.max(0, -r.top / Math.max(1, h)));
      set(Math.floor(p * st.length)); if (bar) bar.style.transform = `scaleX(${p})`;
    }
    function play() { clearInterval(timer); if (mq.matches && vis && !RM) timer = setInterval(() => set((cur + 1) % st.length), STEP); }
    new IntersectionObserver(e => { vis = e[0].isIntersecting; play(); }, { threshold: .35 }).observe(sync);
    const n = st.length;
    sync.addEventListener('click', e => {                 // phone: arrows, the bars, or a tap anywhere steps it
      if (!mq.matches) return;
      const sg = e.target.closest('.rl-seg i');
      if (sg) set(seg.indexOf(sg)); else set((cur + (e.target.closest('.pv') ? n - 1 : 1)) % n);
      play();
    });
    mq.addEventListener('change', () => { cur = -1; mq.matches ? set(0) : go(); play(); });
    addEventListener('scroll', go, { passive: true }); addEventListener('resize', go);
    mq.matches ? set(0) : go();
    sync.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  }

  /* ---------- the wall of screens: rows drift in CSS; here, cells keep switching to other screens ---------- */
  const rows = document.querySelector('.rl-wall .rows');
  if (rows && !RM) {
    const pool = rows.dataset.pool.split(','); let p = 0, vis = false;
    const cells = [...rows.querySelectorAll('.c')];
    new IntersectionObserver(e => { vis = e[0].isIntersecting; }).observe(rows);
    setInterval(() => {
      if (!vis || document.hidden) return;
      const vw = innerWidth, on = cells.filter(c => { const r = c.getBoundingClientRect(); return r.right > 0 && r.left < vw; });
      if (!on.length) return;
      const c = on[Math.floor(Math.random() * on.length)], cur = c.querySelector('img');
      const nx = new Image(); nx.decoding = 'async'; nx.alt = ''; nx.className = 'out';
      nx.onload = () => { c.appendChild(nx); requestAnimationFrame(() => requestAnimationFrame(() => { nx.classList.remove('out'); setTimeout(() => cur.remove(), 800); })); };
      nx.src = (window.RLW && RLW[pool[p]]) || `/assets/img/rlw/${pool[p]}.webp`; p = (p + 1) % pool.length;
    }, 700);
  }
})();
