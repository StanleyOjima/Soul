/* PACTA case study: the sphere you light, the live cipher field, the one-lit-cell index. */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const CELLS = [[4,0,2.56],[5,0,2.33],[6,0,2.04],[7,0,1.7],[8,0,1.31],[2,1,3.56],[3,1,3.46],[4,1,3.28],[5,1,3.04],[6,1,2.74],[7,1,2.37],[8,1,1.96],[9,1,1.49],[10,1,1.2],[1,2,4.31],[2,2,4.28],[3,2,4.17],[4,2,3.98],[5,2,3.73],[6,2,3.4],[7,2,3.01],[8,2,2.57],[9,2,2.08],[10,2,1.55],[11,2,1.2],[1,3,5.02],[2,3,4.98],[3,3,4.86],[4,3,4.66],[5,3,4.38],[6,3,4.03],[7,3,3.62],[8,3,3.16],[9,3,2.64],[10,3,2.08],[11,3,1.49],[0,4,5.64],[1,4,5.7],[2,4,5.67],[3,4,5.53],[4,4,5.31],[5,4,5.01],[6,4,4.63],[7,4,4.19],[8,4,3.7],[9,4,3.16],[10,4,2.57],[11,4,1.96],[12,4,1.31],[0,5,6.29],[1,5,6.36],[2,5,6.32],[3,5,6.17],[4,5,5.92],[5,5,5.59],[6,5,5.18],[7,5,4.71],[8,5,4.19],[9,5,3.62],[10,5,3.01],[11,5,2.37],[12,5,1.7],[0,6,6.91],[1,6,6.99],[2,6,6.95],[3,6,6.78],[4,6,6.5],[5,6,6.13],[6,6,5.69],[7,6,5.18],[8,6,4.63],[9,6,4.03],[10,6,3.4],[11,6,2.74],[12,6,2.04],[0,7,7.5],[1,7,7.59],[2,7,7.54],[3,7,7.34],[4,7,7.02],[5,7,6.62],[6,7,6.13],[7,7,5.59],[8,7,5.01],[9,7,4.38],[10,7,3.73],[11,7,3.04],[12,7,2.33],[0,8,8.04],[1,8,8.15],[2,8,8.09],[3,8,7.85],[4,8,7.48],[5,8,7.02],[6,8,6.5],[7,8,5.92],[8,8,5.31],[9,8,4.66],[10,8,3.98],[11,8,3.28],[12,8,2.56],[1,9,8.67],[2,9,8.58],[3,9,8.28],[4,9,7.85],[5,9,7.34],[6,9,6.78],[7,9,6.17],[8,9,5.53],[9,9,4.86],[10,9,4.17],[11,9,3.46],[1,10,9.12],[2,10,8.97],[3,10,8.58],[4,10,8.09],[5,10,7.54],[6,10,6.95],[7,10,6.32],[8,10,5.67],[9,10,4.98],[10,10,4.28],[11,10,3.56],[2,11,9.12],[3,11,8.67],[4,11,8.15],[5,11,7.59],[6,11,6.99],[7,11,6.36],[8,11,5.7],[9,11,5.02],[10,11,4.31],[4,12,8.04],[5,12,7.5],[6,12,6.91],[7,12,6.29],[8,12,5.64]]; // [i, j, size] from the mark, 13 x 13 grid, 10-unit pitch
  const LIT = '2,9';
  const CARBON = '#141414', CHALK = '#F4F4F1', LAT = '#E8602E';
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  function onScreen(el, cb) {
    const io = new IntersectionObserver(es => es.forEach(e => cb(e.isIntersecting)), { rootMargin: '120px' });
    io.observe(el);
  }

  /* ---------- 1. the sphere: cells sized by a light you move ---------- */
  function sphere(fig) {
    const cv = fig.querySelector('canvas'), g = cv.getContext('2d');
    const hud = fig.querySelector('[data-light]');
    const RAD = 7.2, K = 6.28, L0 = [-0.563, 0.563, 0.605];
    const th0 = Math.atan2(L0[1], L0[0]), r0 = Math.hypot(L0[0], L0[1]);
    const cs = CELLS.map(([i, j, w]) => {
      const x = (i - 6) / RAD, y = (j - 6) / RAD, z = Math.sqrt(Math.max(0, 1 - x * x - y * y));
      return { i, j, w, x, y, z, s: w, lit: (i + ',' + j) === LIT };
    });
    const model = (c, L) => K * (c.x * L[0] + c.y * L[1] + c.z * L[2]);
    cs.forEach(c => (c.m0 = model(c, L0)));
    let W = 0, H = 0, dpr = 1, cx = 0, cy = 0, u = 1;
    let lx = L0[0], ly = L0[1], tx = lx, ty = ly, user = 0, vis = false, raf = 0, f = 0;

    function size() {
      const r = cv.getBoundingClientRect();
      dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      u = Math.min(W, H) * 0.66 / 130; cx = W / 2; cy = H / 2;
    }
    function light(x, y) {
      const m = Math.hypot(x, y); if (m > 0.97) { x *= 0.97 / m; y *= 0.97 / m; }
      const z = Math.sqrt(Math.max(0.06, 1 - x * x - y * y)), n = Math.hypot(x, y, z);
      return [x / n, y / n, z / n];
    }
    function draw(t, snap) {
      if (!RM && performance.now() > user) {               // idle: the light swings around its home in the lower left
        const a = th0 + 0.62 * Math.sin(t * 0.00042), r = r0 + 0.12 * Math.sin(t * 0.00031);
        tx = Math.cos(a) * r; ty = Math.sin(a) * r;
      }
      if (snap) { lx = tx; ly = ty; } else { lx += (tx - lx) * 0.07; ly += (ty - ly) * 0.07; }
      const L = light(lx, ly);
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      g.fillStyle = CARBON; g.fillRect(0, 0, W, H);
      const R = 65 * u, sx = cx + lx * R * 1.42, sy = cy + ly * R * 1.42;
      const gl = g.createRadialGradient(sx, sy, 0, sx, sy, R * 1.1);
      gl.addColorStop(0, 'rgba(232,96,46,.22)'); gl.addColorStop(1, 'rgba(232,96,46,0)');
      g.fillStyle = gl; g.fillRect(0, 0, W, H);
      for (const c of cs) {
        const tgt = clamp(c.w + model(c, L) - c.m0, c.lit ? 3.4 : 0.45, 9.6);
        c.s = snap ? tgt : c.s + (tgt - c.s) * 0.16;
        const h = c.s * u / 2, px = cx + (c.i * 10 + 5 - 65) * u, py = cy + (c.j * 10 + 5 - 65) * u;
        g.fillStyle = c.lit ? LAT : CHALK;
        g.fillRect(px - h, py - h, h * 2, h * 2);
      }
      g.fillStyle = LAT; g.beginPath(); g.arc(sx, sy, Math.max(3, u * 1.1), 0, 7); g.fill();
      g.strokeStyle = 'rgba(232,96,46,.5)'; g.lineWidth = 1; g.beginPath(); g.arc(sx, sy, Math.max(9, u * 3.2), 0, 7); g.stroke();
      if (hud && (f++ % 6 === 0)) hud.textContent = 'X ' + (lx >= 0 ? '+' : '−') + Math.abs(lx).toFixed(2) + '   Y ' + (ly <= 0 ? '+' : '−') + Math.abs(ly).toFixed(2);
    }
    function loop(t) { draw(t); raf = vis ? requestAnimationFrame(loop) : 0; }
    function point(e) {
      const r = cv.getBoundingClientRect(), R = 65 * u * 1.42;
      tx = clamp((e.clientX - r.left - cx) / R, -1.2, 1.2); ty = clamp((e.clientY - r.top - cy) / R, -1.2, 1.2);
      user = performance.now() + 2600;
    }
    size(); draw(0, true);
    if (RM) {                                      // no drift; the light still follows a hand
      const p = e => { point(e); draw(0, true); };
      cv.addEventListener('pointermove', p); cv.addEventListener('pointerdown', p);
      addEventListener('resize', () => { size(); draw(0, true); }); return;
    }
    cv.addEventListener('pointermove', point); cv.addEventListener('pointerdown', point);
    cv.addEventListener('pointerleave', () => (user = performance.now() + 400));
    addEventListener('resize', size);
    onScreen(fig, v => { vis = v; if (v && !raf) raf = requestAnimationFrame(loop); });
  }

  /* ---------- 2. the cipher field: characters keep changing, lit where the light falls ---------- */
  function cipher(fig) {
    const cv = fig.querySelector('canvas'), g = cv.getContext('2d');
    const HEX = '0123456789abcdef';
    const LV = 12, COLS = [];
    const mix = (a, b, t) => a.map((v, k) => Math.round(v + (b[k] - v) * t));
    for (let k = 0; k < LV; k++) {                  // graphite → steel → laterite → light laterite
      const t = k / (LV - 1);
      const c = t < 0.45 ? mix([38, 38, 38], [92, 94, 98], t / 0.45)
              : t < 0.8 ? mix([92, 94, 98], [232, 96, 46], (t - 0.45) / 0.35)
              : mix([232, 96, 46], [248, 178, 140], (t - 0.8) / 0.2);
      COLS.push(`rgb(${c})`);
    }
    let W, H, dpr, fs, cw, lh, nc, nr, grid = [], gx = 0.35, gy = 0.55, tx = gx, ty = gy, user = 0, vis = false, raf = 0, last = 0;
    function size() {
      const r = cv.getBoundingClientRect();
      dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      fs = W < 700 ? 10.5 : 12.5; cw = fs * 0.62; lh = fs * 1.55;
      nc = Math.ceil(W / cw) + 1; nr = Math.ceil(H / lh) + 1;
      grid = [];
      for (let y = 0; y < nr; y++) {                // rows of hex groups with gaps, like the pattern
        const row = []; let x = 0;
        while (x < nc) {
          const run = 4 + (Math.random() * 14 | 0), gap = Math.random() < 0.18 ? 2 + (Math.random() * 6 | 0) : 1;
          for (let k = 0; k < run && x < nc; k++, x++) row.push(HEX[Math.random() * 16 | 0]);
          for (let k = 0; k < gap && x < nc; k++, x++) row.push(' ');
        }
        grid.push(row);
      }
    }
    function draw(t) {
      if (performance.now() > user) { tx = 0.5 + 0.32 * Math.sin(t * 0.00023); ty = 0.5 + 0.28 * Math.sin(t * 0.00037 + 1.3); }
      gx += (tx - gx) * 0.06; gy += (ty - gy) * 0.06;
      const n = Math.max(8, (nc * nr * 0.012) | 0);
      for (let k = 0; k < n; k++) {
        const r = grid[Math.random() * nr | 0], i = Math.random() * nc | 0;
        if (r && r[i] !== ' ') r[i] = HEX[Math.random() * 16 | 0];
      }
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      g.fillStyle = CARBON; g.fillRect(0, 0, W, H);
      g.font = `${fs}px PactaM, ui-monospace, monospace`; g.textBaseline = 'top';
      const LX = gx * W, LY = gy * H, RR = Math.max(W, H) * 0.34, buckets = COLS.map(() => []);
      for (let y = 0; y < nr; y++) {
        const py = y * lh, dy = (py - LY) / RR, row = grid[y];
        for (let x = 0; x < nc; x++) {
          const ch = row[x]; if (ch === ' ') continue;
          const px = x * cw, dx = (px - LX) / RR, v = Math.exp(-(dx * dx + dy * dy) * 2.4);
          buckets[Math.min(LV - 1, (v * LV) | 0)].push(px, py, ch);
        }
      }
      buckets.forEach((b, k) => {
        g.fillStyle = COLS[k];
        for (let q = 0; q < b.length; q += 3) g.fillText(b[q + 2], b[q], b[q + 1]);
      });
    }
    function loop(t) { if (t - last > 40) { draw(t); last = t; } raf = vis ? requestAnimationFrame(loop) : 0; }
    function point(e) {
      const r = cv.getBoundingClientRect();
      tx = (e.clientX - r.left) / r.width; ty = (e.clientY - r.top) / r.height; user = performance.now() + 2600;
    }
    const go = () => { size(); draw(0); };
    (document.fonts && document.fonts.load ? document.fonts.load('12px PactaM') : Promise.resolve()).then(go, go);
    if (RM) { addEventListener('resize', go); return; }
    cv.addEventListener('pointermove', point); cv.addEventListener('pointerdown', point);
    let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(go, 150); });
    onScreen(fig, v => { vis = v; if (v && !raf) raf = requestAnimationFrame(loop); });
  }

  /* ---------- 3. the index: one lit cell at a time ---------- */
  function index(ul) {
    const bs = [...ul.querySelectorAll('button')], out = ul.parentElement.querySelector('[data-area]');
    const set = b => {
      bs.forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
      if (out) out.textContent = b.dataset.n + ' — ' + b.getAttribute('aria-label');
    };
    bs.forEach(b => { b.addEventListener('click', () => set(b)); b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') set(b); }); });
  }

  const init = () => {
    document.querySelectorAll('.pa-stage').forEach(sphere);
    document.querySelectorAll('.pa-cipher').forEach(cipher);
    document.querySelectorAll('.pa-idx').forEach(index);
    document.querySelectorAll('.pa-book').forEach(bk => {      // load the pages before the marquee carries them in
      const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { bk.querySelectorAll('img[loading=lazy]').forEach(i => (i.loading = 'eager')); io.disconnect(); } }, { rootMargin: '900px' });
      io.observe(bk);
    });
  };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', init) : init();
})();
