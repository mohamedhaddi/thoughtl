// thoughtl About pages: theme, motion, the logo's opening, the footer scene.
// Everything here is an enhancement: with no script the page is complete and still.
{
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ar = root.lang === 'ar';
  const store = {
    get(k){ try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v){ try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} }
  };
  const session = {
    get(k){ try { return sessionStorage.getItem(k); } catch { return null; } },
    set(k, v){ try { sessionStorage.setItem(k, v); } catch {} }
  };
  const t = ar
    ? { system:'المظهر: حسب الجهاز', light:'المظهر: فاتح', dark:'المظهر: داكن', pause:'إيقاف حركة القماش', play:'تشغيل حركة القماش', clock:h => `الساعة ${h} في الرباط` }
    : { system:'Theme: same as your device', light:'Theme: light', dark:'Theme: dark', pause:'Pause the moving cloth', play:'Play the moving cloth', clock:h => `It's ${h} in Rabat` };

  // theme: the device's by default, then light, then dark
  const themeBtn = document.getElementById('theme');
  const order = ['system', 'light', 'dark'];
  const applyTheme = mode => {
    if (mode === 'system') root.removeAttribute('data-theme'); else root.dataset.theme = mode;
    if (themeBtn) { themeBtn.setAttribute('aria-label', t[mode]); themeBtn.title = t[mode]; themeBtn.dataset.mode = mode; }
  };
  themeBtn?.addEventListener('click', () => {
    const next = order[(order.indexOf(themeBtn.dataset.mode) + 1) % order.length];
    store.set('theme', next === 'system' ? null : next);
    applyTheme(next);
  });

  // the cloth: one video behind the page and one inside the contact card, calmer than real time
  const video = document.querySelector('.cloth video');
  const film = document.querySelector('.contact .film');
  const pauseBtn = document.getElementById('pause');
  let filmInView = false;
  const paused = () => root.classList.contains('paused');
  const syncFilm = () => {
    if (!film) return;
    const mode = root.dataset.contact || 'moving';
    const want = filmInView && !paused() && !reduce && (mode === 'moving' || mode === 'window');
    if (want) { film.preload = 'auto'; film.play().catch(() => {}); } else film.pause();
  };
  // in the window version the card shows the page's own cloth, so its film keeps the page's time
  const keepTime = () => {
    if (film && video && !film.paused && root.dataset.contact === 'window' && Math.abs(film.currentTime - video.currentTime) > .08) film.currentTime = video.currentTime;
  };
  setInterval(keepTime, 250);
  const setPaused = p => {
    root.classList.toggle('paused', p);
    if (video) p ? video.pause() : video.play().catch(() => {});
    syncFilm();
    if (pauseBtn) { pauseBtn.setAttribute('aria-pressed', String(p)); pauseBtn.setAttribute('aria-label', p ? t.play : t.pause); pauseBtn.title = p ? t.play : t.pause; }
  };
  for (const v of [video, film]) if (v) {
    v.playbackRate = 0.7;
    v.addEventListener('loadedmetadata', () => { v.playbackRate = 0.7; });
    v.addEventListener('play', () => { v.playbackRate = 0.7; });
  }
  pauseBtn?.addEventListener('click', () => { const p = !paused(); store.set('motion', p ? 'off' : null); setPaused(p); });
  if (film && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => { filmInView = e.isIntersecting; syncFilm(); }, { rootMargin: '200px 0px' }).observe(film);
  }
  addEventListener('tl:variant', syncFilm);

  // the logo's opening plays once a visit: arriving from the homepage, switching language or
  // reloading shows it already drawn
  const head = document.querySelector('.brand .mark');
  const hero = document.querySelector('.cover .mark');
  const foot = document.querySelector('footer.site .mark');
  if (!reduce && !session.get('tl-mark')) {
    hero?.classList.add('play', 'glow');
    head?.classList.add('play');
    session.set('tl-mark', '1');
  }
  if (foot && !reduce && 'IntersectionObserver' in window) {
    const fio = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      if (!session.get('tl-foot')) { foot.classList.add('play'); session.set('tl-foot', '1'); }
      fio.disconnect();
    }, { threshold: .6 });
    fio.observe(foot);
  }

  // scroll, read at 12 frames a second so the page moves like film
  const top = document.querySelector('.top');
  const cover = document.querySelector('.cover');
  const footer = document.querySelector('footer.site');
  const q = x => (Math.round(Math.min(1, Math.max(0, x)) * 12) / 12).toFixed(3);
  let last = 0, queued = false, lastY = scrollY, io = null;
  function reveal(el) { el.classList.remove('will'); el.classList.add('shown'); io?.unobserve(el); }
  const frame = now => {
    queued = false;
    if (now - last < 83) { queue(); return; }
    last = now;
    const y = scrollY, h = cover ? cover.offsetHeight : innerHeight;
    root.style.setProperty('--p', reduce ? 0 : q(y / h));
    // the veil: none on the cover, full once 60% of the cover has gone, lifting again at the
    // end when the footer brings the cloth back
    let v = Math.min(1, y / (h * .6));
    if (footer && (root.dataset.footer || 'cloth') === 'cloth') {
      const lift = (y + innerHeight - footer.offsetTop) / footer.offsetHeight;
      v *= 1 - .9 * Math.min(1, Math.max(0, lift));
    }
    root.style.setProperty('--v', q(v));
    // the header settles on the ground once you scroll; in the default version it steps out
    // of the way going down and comes back going up
    top?.classList.toggle('solid', y > 40);
    if (Math.abs(y - lastY) > 6) { top?.classList.toggle('away', y > lastY && y > h * .5); lastY = y; }
    // a jump (a section link, a fast fling) shows everything it passed
    document.querySelectorAll('.will').forEach(el => { if (el.getBoundingClientRect().top < innerHeight * .92) reveal(el); });
  };
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  addEventListener('tl:variant', queue);

  // reveals: only what starts below the fold waits, and it never hides fully
  if (!reduce && 'IntersectionObserver' in window) {
    const items = [...document.querySelectorAll('[data-reveal]')].filter(el => el.getBoundingClientRect().top > innerHeight);
    items.forEach(el => el.classList.add('will'));
    io = new IntersectionObserver(entries => entries.forEach(e => { if (e.isIntersecting) reveal(e.target); }), { rootMargin: '0px 0px -8% 0px' });
    items.forEach(el => io.observe(el));
  }

  // the horizon footer: the sky over the sea at Rabat, at Rabat's own hour
  const scene = document.querySelector('footer.site .scene');
  const clock = document.querySelector('footer.site .clock');
  const rabatNow = () => {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Africa/Casablanca', hour: '2-digit', minute: '2-digit', hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric' }).formatToParts(new Date()).map(x => [x.type, x.value]));
    const local = Date.UTC(+p.year, p.month - 1, +p.day, +p.hour, +p.minute);
    return {
      hours: +p.hour + p.minute / 60,
      day: Math.round((Date.UTC(+p.year, p.month - 1, +p.day) - Date.UTC(+p.year, 0, 0)) / 864e5),
      offset: Math.round((local - Math.floor(Date.now() / 6e4) * 6e4) / 18e5) / 2,
      label: `${p.hour}:${p.minute}`
    };
  };
  const sunTimes = (day, offset) => { // NOAA's short form, for Rabat (34.02 N, 6.84 W)
    const lat = 34.02 * Math.PI / 180, lon = -6.84, g = 2 * Math.PI / 365 * (day - 1);
    const eq = 229.18 * (0.000075 + 0.001868 * Math.cos(g) - 0.032077 * Math.sin(g) - 0.014615 * Math.cos(2 * g) - 0.040849 * Math.sin(2 * g));
    const dec = 0.006918 - 0.399912 * Math.cos(g) + 0.070257 * Math.sin(g) - 0.006758 * Math.cos(2 * g) + 0.000907 * Math.sin(2 * g);
    const ha = Math.acos(Math.cos(90.833 * Math.PI / 180) / (Math.cos(lat) * Math.cos(dec)) - Math.tan(lat) * Math.tan(dec)) * 180 / Math.PI;
    const noon = (720 - 4 * lon - eq) / 60 + offset;
    return { rise: noon - ha / 15, set: noon + ha / 15 };
  };
  const PHASES = {
    day:   { top:'#c9bfb0', bottom:'#ece7de', sea:'#c8bdad', wave:'#8a7f72', sun:'#fbf8f2', ink:'#000', muted:'#2e2a26' },
    dusk:  { top:'#b9a48d', bottom:'#e6cfb2', sea:'#a8957f', wave:'#6f6254', sun:'#ffe2b0', ink:'#000', muted:'#1f1b17' },
    night: { top:'#1d1a17', bottom:'#38342f', sea:'#2a2622', wave:'#5a524a', sun:'#ede9e0', ink:'#ede9e0', muted:'#c8bdad' }
  };
  const paintScene = () => {
    if (!scene || !footer) return;
    const now = rabatNow(), s = sunTimes(now.day, now.offset), h = now.hours;
    const phase = h > s.rise + .75 && h < s.set - .75 ? 'day' : (h > s.rise - .5 && h < s.set + .5 ? 'dusk' : 'night');
    const c = PHASES[root.dataset.sky || phase];
    for (const [k, v] of Object.entries({ '--sky-top': c.top, '--sky-bottom': c.bottom, '--sea': c.sea, '--wave': c.wave, '--sun': c.sun, '--sky-ink': c.ink, '--sky-muted': c.muted })) footer.style.setProperty(k, v);
    // the sun crosses by day and the moon by night, on one low arc over the horizon at y 430
    const isDay = h > s.rise && h < s.set;
    const span = isDay ? s.set - s.rise : 24 - (s.set - s.rise);
    const f = isDay ? (h - s.rise) / span : ((((h - s.set) % 24) + 24) % 24) / span;
    scene.querySelector('.body').setAttribute('transform', `translate(${(140 + f * 1160).toFixed(0)} ${(430 - Math.sin(Math.PI * f) * 280).toFixed(0)})`);
    scene.querySelector('.sun-rays').style.display = isDay ? '' : 'none';
    if (clock) clock.textContent = t.clock(now.label);
  };
  addEventListener('tl:variant', paintScene);
  setInterval(paintScene, 60000);

  applyTheme(store.get('theme') || 'system');
  setPaused(reduce || store.get('motion') === 'off');
  paintScene();
  queue();
}

// questions and work rows open in steps, like the rest of the page
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && Element.prototype.animate) for (const d of document.querySelectorAll('.work details, .faq details')) {
    const summary = d.querySelector('summary'), body = summary.nextElementSibling;
    let anim = null;
    summary.addEventListener('click', e => {
      e.preventDefault();
      const opening = !d.open || d.classList.contains('closing');
      anim?.cancel();
      const from = d.open ? body.getBoundingClientRect().height : 0;
      if (opening) { d.classList.remove('closing'); d.open = true; }
      else d.classList.add('closing');
      const to = opening ? body.scrollHeight : 0;
      anim = body.animate([{ height: from + 'px', opacity: opening ? .35 : 1 }, { height: to + 'px', opacity: opening ? 1 : .35 }],
        { duration: 480, easing: 'steps(8, end)' });
      body.style.overflow = 'hidden';
      anim.onfinish = () => { if (!opening) { d.open = false; d.classList.remove('closing'); } body.style.overflow = ''; anim = null; };
    });
  }
}
