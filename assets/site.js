// thoughtl About pages: theme, motion, the logo's opening. The footer scenes are in footer.js.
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
    ? { system:'التبديل إلى الوضع الفاتح', light:'التبديل إلى الوضع الداكن', dark:'التبديل إلى إعداد الجهاز', pause:'إيقاف حركة الخلفية', play:'تشغيل حركة الخلفية' }   // Neon's Arabic
    // English labels are Neon's. The button names what a press does next: from the device's theme it goes to light,
    // from light to dark, from dark back to the device's.
    : { system:'Switch to light theme', light:'Switch to dark theme', dark:'Switch to device theme', pause:'Pause background animation', play:'Play background animation' };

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

  // the cloth: one video behind the page, calmer than real time
  const video = document.querySelector('.cloth video');
  const pauseBtn = document.getElementById('pause');
  let cardInView = false;
  const paused = () => root.classList.contains('paused');
  // the window version shows the page's own cloth inside the card. It draws the one video that is
  // already playing behind the page into a canvas, lined up with where that video sits on screen,
  // and darkens it. There is no second video to decode and nothing to keep in sync.
  const card = document.querySelector('.contact .card');
  const pane = card?.querySelector('.pane'), pctx = pane?.getContext('2d');
  let paneOn = false, paneCb = 0;
  const paintPane = () => {
    if (!pane || !video || video.readyState < 2) return;
    const dpr = Math.min(devicePixelRatio || 1, 2), C = card.getBoundingClientRect();
    const w = Math.round(C.width * dpr), h = Math.round(C.height * dpr);
    if (pane.width !== w || pane.height !== h) { pane.width = w; pane.height = h; }
    const R = video.getBoundingClientRect(), vw = video.videoWidth, vh = video.videoHeight;
    const s = Math.max(R.width / vw, R.height / vh), cx = R.left + (R.width - vw * s) / 2, cy = R.top + (R.height - vh * s) / 2;
    pctx.globalCompositeOperation = 'copy';
    pctx.drawImage(video, (C.left - cx) / s, (C.top - cy) / s, C.width / s, C.height / s, 0, 0, w, h);
    pctx.globalCompositeOperation = 'source-over';
    const m = /brightness\(([\d.]+)\)/.exec(getComputedStyle(card).getPropertyValue('--card-filter') || 'brightness(.3)');
    const dim = m ? 1 - parseFloat(m[1]) : 0;
    if (dim > 0) { pctx.fillStyle = `rgba(0,0,0,${dim})`; pctx.fillRect(0, 0, w, h); }
  };
  const paneLoop = () => {
    if (!paneOn) return;
    paintPane();
    paneCb = video.requestVideoFrameCallback ? video.requestVideoFrameCallback(paneLoop) : setTimeout(paneLoop, 42);
  };
  const syncPane = () => {
    const want = !!pane && cardInView && !reduce;
    if (want === paneOn) { if (want) paintPane(); return; }
    paneOn = want;
    if (want) paneLoop();
    else if (video) video.cancelVideoFrameCallback ? video.cancelVideoFrameCallback(paneCb) : clearTimeout(paneCb);
  };
  // scrolling moves the card over the still video, so it is painted again on every scroll frame
  addEventListener('scroll', () => { if (paneOn) requestAnimationFrame(paintPane); }, { passive: true });
  addEventListener('resize', () => paneOn && paintPane());
  video?.addEventListener('loadeddata', () => paneOn && paintPane());
  const setPaused = p => {
    root.classList.toggle('paused', p);
    if (video) p ? video.pause() : video.play().catch(() => {});
    syncPane();
    if (pauseBtn) { pauseBtn.setAttribute('aria-pressed', String(p)); pauseBtn.setAttribute('aria-label', p ? t.play : t.pause); pauseBtn.title = p ? t.play : t.pause; }
  };
  for (const v of [video]) if (v) {
    v.playbackRate = 0.7;
    v.addEventListener('loadedmetadata', () => { v.playbackRate = 0.7; });
    v.addEventListener('play', () => { v.playbackRate = 0.7; });
  }
  pauseBtn?.addEventListener('click', () => { const p = !paused(); store.set('motion', p ? 'off' : null); setPaused(p); });
  if (card && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => { cardInView = e.isIntersecting; syncPane(); }, { rootMargin: '200px 0px' }).observe(card);
  }

  // the logo's opening plays when the page is loaded for itself (first visit, reload, the address typed, a
  // bookmark, a link from elsewhere, a new tab). Coming from inside the site (the homepage, the other language,
  // Back or Forward) the logo is already drawn, as it was on the page before. The site's own links and moves leave
  // a one-shot mark for the next page, since the referrer can be empty on some hosts and browsers.
  const head = document.querySelector('.brand .mark');
  const hero = document.querySelector('.cover .mark');
  const foot = document.querySelector('footer.site .mark');
  if (!reduce && !window.tlInside) {
    hero?.classList.add('play', 'glow');
    head?.classList.add('play');
  }
  // the footer's logo plays once a visit when it comes into view. It is set to its opening's first frame (hidden)
  // from the start, so it can't be seen drawn while it scrolls in and then vanish as the opening begins
  if (foot && !reduce && 'IntersectionObserver' in window && !session.get('tl-foot')) {
    foot.classList.add('play', 'wait');
    const fio = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      foot.classList.remove('wait'); session.set('tl-foot', '1');
      fio.disconnect();
    }, { threshold: .6 });
    fio.observe(foot);
  }

  // the night sky over the footer's dunes (his ask, Dec 21): in dark mode a star now and then brightens and fades,
  // seconds apart and never in the same place, and far more rarely a faint meteor crosses. Nothing runs in light mode,
  // with reduced motion or the pause button, or while the footer is off screen. Stars keep clear of the footer's text.
  const stage = document.querySelector('footer.site .scene-stage'), site = document.querySelector('footer.site');
  if (stage && site && !reduce && 'IntersectionObserver' in window) {
    const sky = document.createElement('div'); sky.className = 'sky'; sky.setAttribute('aria-hidden', 'true'); site.prepend(sky);
    let skyOn = false; new IntersectionObserver(([e]) => { skyOn = e.isIntersecting; }).observe(stage);
    const night = () => getComputedStyle(root).colorScheme.includes('dark');
    const rnd = (a, b) => a + Math.random() * (b - a);
    // a point in the sky: between a tenth and a half of the way down the picture, away from any line of text
    const spot = () => {
      const F = site.getBoundingClientRect(), S = stage.getBoundingClientRect();
      const text = [...site.querySelectorAll('.wrap a, .wrap p')].map(el => el.getBoundingClientRect());
      for (let i = 0; i < 12; i++) {
        const x = rnd(16, F.width - 16), y = S.top - F.top + S.height * rnd(.12, .5);
        if (!text.some(r => x > r.left - F.left - 24 && x < r.right - F.left + 24 && y > r.top - F.top - 24 && y < r.bottom - F.top + 24)) return [x, y];
      }
      return null;
    };
    const live = () => skyOn && night() && !paused() && !document.hidden;
    const twinkle = () => {
      if (live()) { const p = spot(); if (p) {
        const s = document.createElement('i'); s.className = 'star';
        s.style.cssText = `left:${p[0].toFixed(1)}px;top:${p[1].toFixed(1)}px;--o:${rnd(.35, .6).toFixed(2)};--t:${rnd(2.4, 3.6).toFixed(2)}s`;
        s.addEventListener('animationend', () => s.remove()); sky.append(s);
      } }
      setTimeout(twinkle, rnd(3500, 11000));
    };
    const meteor = () => {
      if (live()) { const p = spot(); if (p) {
        const m = document.createElement('i'); m.className = 'meteor';
        const dx = rnd(110, 190) * (Math.random() < .5 ? -1 : 1), dy = rnd(40, 80);
        m.style.cssText = `left:${p[0].toFixed(1)}px;top:${p[1].toFixed(1)}px;--dx:${dx.toFixed(0)}px;--dy:${dy.toFixed(0)}px;--a:${(Math.atan2(dy, dx) * 180 / Math.PI + 180).toFixed(1)}deg`;
        m.addEventListener('animationend', () => m.remove()); sky.append(m);
      } }
      setTimeout(meteor, rnd(40000, 90000));
    };
    setTimeout(twinkle, rnd(1500, 4000)); setTimeout(meteor, rnd(15000, 35000));
  }

  // scroll, read at 12 frames a second so the page moves like film
  const top = document.querySelector('.top');
  const cover = document.querySelector('.cover');
  top?.addEventListener('focusin', () => top.classList.remove('away'));
  const q = x => (Math.round(Math.min(1, Math.max(0, x)) * 12) / 12).toFixed(3);
  let last = 0, queued = false, io = null, lastY = scrollY;
  function reveal(el) { el.classList.remove('will'); el.classList.add('shown'); io?.unobserve(el); }
  const frame = now => {
    queued = false;
    if (now - last < 83) { queue(); return; }
    last = now;
    const y = scrollY, h = cover ? cover.offsetHeight : innerHeight;
    root.style.setProperty('--p', reduce ? 0 : q(y / h));
    // the veil: none on the cover, full once 60% of the cover has gone
    const v = Math.min(1, y / (h * .6));
    root.style.setProperty('--v', q(v));
    // after the contact card the cloth fades out to the plain ground, so the footer's picture sits on plain colour:
    // from when the card's bottom comes up from the foot of the screen until it reaches the middle
    const cb = card ? card.getBoundingClientRect().bottom : Infinity;
    root.style.setProperty('--f', (Math.round(Math.min(1, Math.max(0, (innerHeight - cb) / (innerHeight * .5))) * 48) / 48).toFixed(3));
    // the header frosts once you scroll, and takes the logo once the cover's own logo has gone
    top?.classList.toggle('solid', y > 40);
    // his pick (Dec 21): the header steps out of the way while you read down the page and comes back as soon as
    // you head back up; near the top, or while something in it has focus, it stays
    if (top) {
      if (y <= 120 || top.contains(document.activeElement) || y < lastY - 6) top.classList.remove('away');
      else if (y > lastY + 6) top.classList.add('away');
      if (Math.abs(y - lastY) > 6 || y <= 120) lastY = y;
    }
    top?.classList.toggle('with-mark', !hero || hero.getBoundingClientRect().bottom < 80);
    // a jump (a section link, a fast fling) shows everything it passed
    document.querySelectorAll('.will').forEach(el => { if (el.getBoundingClientRect().top < innerHeight * .92) reveal(el); });
  };
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };
  // how far the links move to sit where the header's logo goes, measured with no shift applied
  const navEl = document.querySelector('nav.sections'), brandEl = document.querySelector('.top .brand');
  const measureShift = () => {
    if (!navEl || !brandEl) return;
    const prev = navEl.style.transition; navEl.style.transition = 'none';
    top.style.setProperty('--nav-shift', '0px');
    const n = navEl.getBoundingClientRect(), b = brandEl.getBoundingClientRect();
    const shift = document.dir === 'rtl' ? b.right - n.right : b.left - n.left;
    top.style.setProperty('--nav-shift', shift.toFixed(1) + 'px');
    navEl.getBoundingClientRect(); navEl.style.transition = prev;
  };
  measureShift();
  addEventListener('resize', measureShift);
  document.fonts?.ready.then(measureShift);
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

  applyTheme(store.get('theme') || 'system');
  setPaused(reduce || store.get('motion') === 'off');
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
      // ten held frames along an ease-out curve: the film feel, without reading as lag
      const ease = t => 1 - Math.pow(1 - t, 3);
      const frames = Array.from({ length: 11 }, (_, i) => { const k = ease(i / 10); return { offset: i / 10, easing: 'step-end', height: (from + (to - from) * k) + 'px', opacity: opening ? .35 + .65 * k : 1 - .65 * k }; });
      anim = body.animate(frames, { duration: 560 });
      body.style.overflow = 'hidden';
      anim.onfinish = () => { if (!opening) { d.open = false; d.classList.remove('closing'); } body.style.overflow = ''; anim = null; };
    });
  }

  // the homepage is the first screen of the same page: pulling up again at the very top goes back to it.
  // The page has to have rested at the top for a moment, so the momentum of a scroll up from below never
  // carries the visitor out by accident.
  {
    const home = document.querySelector('a.brand')?.href;
    let restedAt = scrollY === 0 ? performance.now() : 0, pull = 0, gone = false, touchY = null;
    const rested = () => scrollY <= 0 && restedAt && performance.now() - restedAt > 450;
    const goHome = () => { if (home && !gone) { gone = true; window.tlLeave?.(); location.href = home; } };
    addEventListener('scroll', () => { restedAt = scrollY <= 0 ? performance.now() : 0; pull = 0; }, { passive: true });
    addEventListener('wheel', e => {
      if (e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
      if (e.deltaY >= 0 || !rested()) { pull = 0; return; }
      pull += -e.deltaY * (e.deltaMode === 1 ? 33 : 1);
      if (pull > 90) goHome();
    }, { passive: true });
    addEventListener('touchstart', e => { touchY = rested() && e.touches.length === 1 ? e.touches[0].clientY : null; }, { passive: true });
    addEventListener('touchmove', e => { if (touchY !== null && e.touches[0].clientY - touchY > 110) { touchY = null; goHome(); } }, { passive: true });
    addEventListener('keydown', e => {
      if ((e.key === 'ArrowUp' || e.key === 'PageUp') && !e.altKey && !e.metaKey && !e.ctrlKey && rested()
          && !e.target.closest?.('input, textarea, select, [contenteditable]')) goHome();
    });
  }
}
