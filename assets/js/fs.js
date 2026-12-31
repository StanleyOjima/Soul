/* Flipside case study: the name is cut once and its lower half slides over. */
(() => {
  const f = document.querySelector('[data-cut]'); if (!f) return;
  const b = f.querySelector('.fs-again');
  new IntersectionObserver((es, io) => { if (es[0].isIntersecting) { f.classList.add('go'); io.disconnect(); } }, { threshold: .55 }).observe(f);
  b.addEventListener('click', () => { f.classList.add('reset'); f.classList.remove('go'); void f.offsetWidth; f.classList.remove('reset'); requestAnimationFrame(() => requestAnimationFrame(() => f.classList.add('go'))); });
})();
