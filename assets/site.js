// thoughtl About pages: theme, motion, reveals. Everything here is an enhancement:
// with no script the page is complete and still.
{
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const store = {
    get(k){ try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v){ try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} }
  };
  const t = root.lang === 'ar'
    ? { system:'المظهر: حسب الجهاز', light:'المظهر: فاتح', dark:'المظهر: داكن', pause:'إيقاف حركة القماش', play:'تشغيل حركة القماش' }
    : { system:'Theme: same as your device', light:'Theme: light', dark:'Theme: dark', pause:'Pause the moving cloth', play:'Play the moving cloth' };

  // theme: system by default, then light, then dark
  const themeBtn = document.getElementById('theme');
  const order = ['system', 'light', 'dark'];
  const applyTheme = mode => {
    if (mode === 'system') root.removeAttribute('data-theme'); else root.dataset.theme = mode;
    if (themeBtn) { themeBtn.setAttribute('aria-label', t[mode]); themeBtn.title = t[mode]; themeBtn.dataset.mode = mode; }
  };
  applyTheme(store.get('theme') || 'system');
  themeBtn?.addEventListener('click', () => {
    const next = order[(order.indexOf(themeBtn.dataset.mode) + 1) % order.length];
    store.set('theme', next === 'system' ? null : next);
    applyTheme(next);
  });

  // the cloth: one video behind the page, calmer than real time
  const video = document.querySelector('.cloth video');
  const pauseBtn = document.getElementById('pause');
  const setPaused = paused => {
    root.classList.toggle('paused', paused);
    if (video) paused ? video.pause() : video.play().catch(() => {});
    if (pauseBtn) { pauseBtn.setAttribute('aria-pressed', String(paused)); pauseBtn.setAttribute('aria-label', paused ? t.play : t.pause); pauseBtn.title = paused ? t.play : t.pause; }
  };
  if (video) {
    video.playbackRate = 0.7;
    video.addEventListener('loadedmetadata', () => { video.playbackRate = 0.7; });
  }
  setPaused(reduce.matches || store.get('motion') === 'off');
  pauseBtn?.addEventListener('click', () => {
    const paused = !root.classList.contains('paused');
    store.set('motion', paused ? 'off' : null);
    setPaused(paused);
  });

  // the logos play once, the cover's first and the header's just after
  if (!reduce.matches) document.querySelectorAll('.mark').forEach(m => m.classList.add('play'));
  else document.querySelectorAll('.mark').forEach(m => m.classList.add('still'));

  // scroll, read at 12 frames a second so the cover moves like film
  const top = document.querySelector('.top');
  const cover = document.querySelector('.cover');
  let last = 0, queued = false;
  const frame = now => {
    queued = false;
    if (now - last < 83) { queue(); return; }
    last = now;
    const h = cover ? cover.offsetHeight : innerHeight;
    const p = Math.min(1, Math.max(0, scrollY / h));
    root.style.setProperty('--p', reduce.matches ? 0 : (Math.round(p * 12) / 12).toFixed(3));
    top?.classList.toggle('solid', scrollY > 40);
    // a jump (a section link, a fast fling) shows everything it passed
    document.querySelectorAll('.will').forEach(el => { if (el.getBoundingClientRect().top < innerHeight * .92) reveal(el); });
  };
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', queue, { passive: true });
  queue();

  // reveals: only what starts below the fold waits, and it never hides fully
  let io = null;
  function reveal(el) { el.classList.remove('will'); el.classList.add('shown'); io?.unobserve(el); }
  if (!reduce.matches && 'IntersectionObserver' in window) {
    const items = [...document.querySelectorAll('[data-reveal]')].filter(el => el.getBoundingClientRect().top > innerHeight);
    items.forEach(el => el.classList.add('will'));
    io = new IntersectionObserver(entries => {
      entries.forEach(e => { if (e.isIntersecting) reveal(e.target); });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(el => io.observe(el));
  }
}
