// thoughtl footer scenes, chosen with data-footer on <html> (the versions panel sets it):
//   dunes (default): an engraved plate of dunes. Light rakes across ridges drawn as rows of fine
//     lines; a small caravan walks along one ridge; a cloud's shadow drifts over the sand.
//   shore: the Atlantic from the beach, engraved. The swell moves through the rows of the sea, the
//     sun sits low on the horizon with its glitter path, a sail crosses far out, and every eleven
//     seconds a wash runs up the sand and draws back.
//   tide: the beach seen from above, painted in a shader; a sheet of water washes over a wordmark
//     pressed into the sand, and the pointer draws in the wet sand.
// The two engraved scenes play at 12 frames a second, like the cloth. All three are aria-hidden
// pictures, sleep off-screen or when motion is paused, draw one still frame under reduced motion,
// and follow the theme.
(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const footer = document.querySelector('footer.site');
  const svg = document.querySelector('.brand .mark');
  if (!footer || !svg) return;
  const stage = footer.querySelector('.scene-stage');
  const DPR = () => Math.min(devicePixelRatio || 1, 2);
  const dark = () => root.dataset.theme === 'dark' || (root.dataset.theme !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches);
  const still = () => reduce || root.classList.contains('paused');
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const easeIO = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const easeOut = t => 1 - Math.pow(1 - t, 4);
  const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };

  // the wordmark as canvas paths, read from the header's own SVG, so there is one source for it
  const vb = svg.viewBox.baseVal;
  const word = new Path2D(svg.querySelector('.word').getAttribute('d'));
  const dotPath = new Path2D(svg.querySelector('.dot path').getAttribute('d'));
  const raySvg = svg.querySelector('.rays');
  const RX = +raySvg.getAttribute('x'), RY = +raySvg.getAttribute('y');
  const rayLine = svg.querySelector('.rays .core');
  const R1 = -rayLine.x1.baseVal.value, R2 = -rayLine.x2.baseVal.value;
  function drawMark(ctx, x, y, w) {
    const s = w / vb.width;
    ctx.save();
    ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-vb.x, -vb.y);
    ctx.fill(word);
    ctx.fill(dotPath);                        // its path is already in the wordmark's coordinates
    ctx.lineWidth = 49; ctx.lineCap = 'round'; ctx.strokeStyle = ctx.fillStyle;
    for (const a of [0, 45, 90, 135, 180]) {
      const r = a * Math.PI / 180;
      ctx.beginPath();
      ctx.moveTo(RX - R1 * Math.cos(r), RY - R1 * Math.sin(r));
      ctx.lineTo(RX - R2 * Math.cos(r), RY - R2 * Math.sin(r));
      ctx.stroke();
    }
    ctx.restore();
  }

  // a fixed scatter, so stipple and sparkle don't shimmer from frame to frame
  const rand = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();

  // ---------------------------------------------------------------- the engraved plates
  // Whatever stays still is cut once into an offscreen plate; each frame only composites the
  // plates and draws what moves, so the scene costs little to play.
  const engrave = (() => {
    const cv = stage.querySelector('canvas.engrave'), ctx = cv.getContext('2d');
    let W = 0, H = 0, d = 1, kind = 'dunes', visible = false, timer = 0, t0 = performance.now();
    let plate = null, shadow = null, band = null, sand = null, troupeRow = null;
    // four weights of line, from a hairline to a full stroke, like a burin cut deeper
    const WEIGHTS = [[.16, .55], [.34, .75], [.58, .95], [.86, 1.15]];
    const inks = () => kind === 'dunes'
      ? (dark() ? '#ddd2c0' : '#3a2e23')     // sepia, from the cloth
      : (dark() ? '#c3ccd8' : '#22324a');    // a sea ink
    const layer = () => { const c = document.createElement('canvas'); c.width = Math.round(W * d); c.height = Math.round(H * d); const x = c.getContext('2d'); x.setTransform(d, 0, 0, d, 0, 0); return [c, x]; };
    let paths = [];
    const begin = () => { paths = WEIGHTS.map(() => new Path2D()); };
    const finish = (c, ink, fade = 1) => {
      c.strokeStyle = ink; c.lineCap = 'butt'; c.lineJoin = 'bevel';
      WEIGHTS.forEach(([a, w], i) => { c.globalAlpha = a * fade; c.lineWidth = w; c.stroke(paths[i]); });
      c.globalAlpha = 1;
    };
    // one polyline, cut into runs by weight; skip() breaks the line (occlusion, glitter)
    function row(xs, ys, weightAt, skip) {
      let open = -1;
      for (let j = 0; j < xs.length - 1; j++) {
        if (skip && (skip(j) || skip(j + 1))) { open = -1; continue; }
        const k = weightAt(j);
        if (k < 0) { open = -1; continue; }
        const p = paths[k];
        if (open !== k) p.moveTo(xs[j], ys[j]);
        p.lineTo(xs[j + 1], ys[j + 1]);
        open = k;
      }
    }

    // ---- dunes
    const dune = s => { // a gentle windward slope up to a sharp crest, then the steep lee
      const u = s - Math.floor(s);
      return u < .72 ? Math.pow(u / .72, 1.35) : 1 - smooth(.72, 1, u);
    };
    // a few big dunes whose crests bend, smaller ones riding on them, and a slow swell under all
    const duneH = (X, Z) => .62 * dune(X * 1.55 + .22 * Math.sin(Z * 1.3 + X * 2.4) + Z * .3 + .3) + .24 * dune(X * 3.4 - Z * .55 + .18 * Math.sin(Z * 2.1) + 1.7) + .14 * (.5 + .5 * Math.sin(X * 1.1 + Z * .45));
    // the caravan, facing left (they walk right to left); 40 x 30 boxes, ground at y 30
    const CAMEL = [
      new Path2D('M.5 8.5L3 6.6 6.4 6 8 7.4C9.4 9.8 10 12.4 12.5 13 14 8.4 17 3.6 21 3.6 25 3.6 27.2 8 30 10 32 10.6 33.4 11.6 34 13L35 17 33.6 14.8C33 17 32 18 31 18.6L31.6 30H30.4L29.4 19.2H28.4L27.6 30H26.4L26.6 18.8C22 19.6 17.2 19.6 15.4 18.8L14.4 30H13.2L13.6 19H12.8L11.6 30H10.4L11.4 18C10.6 16 9.6 13.2 8.6 11L7.4 9.6 5.4 9.8 3 9.8 1 9.4Z'),
      new Path2D('M.5 8.5L3 6.6 6.4 6 8 7.4C9.4 9.8 10 12.4 12.5 13 14 8.4 17 3.6 21 3.6 25 3.6 27.2 8 30 10 32 10.6 33.4 11.6 34 13L35 17 33.6 14.8C33 17 32 18 31 18.6L30.2 30H29L29.4 19.2H28.4L28.8 30H27.6L26.6 18.8C22 19.6 17.2 19.6 15.4 18.8L15.6 30H14.4L13.6 19H12.8L12.8 30H11.6L11.4 18C10.6 16 9.6 13.2 8.6 11L7.4 9.6 5.4 9.8 3 9.8 1 9.4Z')
    ];
    const RIDER = new Path2D('M18.2 4.4L19.4-3.4A1.7 1.7 0 1 1 21.4-3.4L22.6 4.4Z');
    const WALKER = [
      new Path2D('M4 4.6A2 2 0 1 0 4 .6 2 2 0 1 0 4 4.6ZM2.4 5.4H5.6L7.8 30H5.6L4 21 2.6 30H.4ZM7 6L9.4 30H8.8L6.4 6.4Z'),
      new Path2D('M4 4.6A2 2 0 1 0 4 .6 2 2 0 1 0 4 4.6ZM2.4 5.4H5.6L7 30H4.8L4 21 3.2 30H1ZM7 6L8.6 30H8L6.4 6.4Z')
    ];
    const TROUPE = [ // who, and how far behind the leader, in figure heights
      { p: WALKER, dx: 0 }, { p: CAMEL, dx: .55, rider: true }, { p: CAMEL, dx: 1.95 }, { p: WALKER, dx: 3.35 }
    ];
    // cut the dunes into a plate; `dark` adds weight everywhere, for the cloud's shadow
    function cutDunes(c, extra) {
      const y0 = H * .14, N = Math.round(clamp(H / 2.7, 80, 180)), dx = W > 900 ? 3 : 2;
      const cols = Math.ceil(W / dx) + 1, xs = new Float32Array(cols), ys = new Float32Array(cols);
      const sky = new Float32Array(cols).fill(1e9);
      for (let j = 0; j < cols; j++) xs[j] = j * dx;
      const ic = Math.round((1 - .52) * (N - 1));   // the ridge the caravan walks, a third of the way back
      let lastYb = 1e9;
      begin();
      for (let i = 0; i < N; i++) {          // nearest row first, so nearer dunes hide farther ones
        const z = 1 - i / (N - 1), f = Math.pow(z, 1.7);
        const yb = y0 + (H - y0 + 40) * f, A = H * .34 * (.28 + .72 * f), sx = 1 / (.3 + .7 * f);
        const Z = z * 5.2, fade = .42 + .58 * f;   // the far rows paler, as in air
        for (let j = 0; j < cols; j++) ys[j] = yb - duneH((xs[j] - W / 2) / W * sx, Z) * A;
        // far off the rows crowd together; cut only those at least a line apart, so no moiré
        const cutRow = lastYb - yb >= 1.5;
        if (cutRow) { lastYb = yb; row(xs, ys, j => {
          const sl = (ys[j + 1] - ys[j]) / dx;   // going down to the right = facing the light
          const shade = clamp(.28 + sl * 2.6, 0, 1) + extra * (.4 + .6 * f);
          if (shade < .06 && !extra) return -1;    // the brightest faces left as bare paper
          return z < .02 ? 0 : Math.min(3, Math.floor(shade * fade * 4.4));
        }, j => ys[j] > sky[j] - .6); }
        if (i === ic && !extra) troupeRow = { dx, f, ground: Float32Array.from(ys), front: Float32Array.from(sky) };
        for (let j = 0; j < cols; j++) if (ys[j] < sky[j]) sky[j] = ys[j];
      }
      finish(c, inks());
      // a few lines of sky over the horizon, as an engraver closes a plate, never over the dunes
      begin();
      for (let k = 1; k < 9; k++) { const y = y0 - k * 4.2, p = paths[k < 4 ? 1 : 0]; p.moveTo(0, y); p.lineTo(W, y); }
      c.save(); c.beginPath();
      for (let j = 0; j < cols; j++) c.rect(xs[j] - dx / 2, 0, dx, sky[j] - 1);
      c.clip(); finish(c, inks(), .5); c.restore();
    }
    function dunes(t) {
      ctx.drawImage(plate, 0, 0, W, H);
      // the cloud's shadow drifts left to right: the heavier plate, shown through a soft band
      const cx = ((t * 9) % (W * 2)) - W * .5, cw = W * .28;
      const [bc, bx] = band;
      bx.globalCompositeOperation = 'copy'; bx.drawImage(shadow, 0, 0, W, H);
      bx.globalCompositeOperation = 'destination-in';
      const g = bx.createLinearGradient(cx - cw, 0, cx + cw, 0);
      g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.5, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      bx.fillStyle = g; bx.fillRect(0, 0, W, H);
      ctx.drawImage(bc, 0, 0, W, H);
      // the caravan crosses in about two and a half minutes, at four steps a second
      const { dx, f, ground, front } = troupeRow, h = clamp(H * .1, 22, 60) * (.3 + .7 * f) / 30;
      const lead = W + 60 - ((t * W / 150) % (W + 240)), step = Math.floor(t * 4) % 2;
      ctx.save();
      ctx.beginPath();                        // only above the nearer dunes, which hide the caravan's feet
      for (let j = 0; j < front.length; j++) ctx.rect(j * dx - dx / 2, 0, dx, Math.min(front[j], H) + .5);
      ctx.clip();
      ctx.fillStyle = inks(); ctx.globalAlpha = .9;
      for (const m of TROUPE) {
        const x = lead + m.dx * 30 * h, j = Math.round(x / dx);
        if (j < 0 || j >= ground.length) continue;
        ctx.save(); ctx.translate(x, ground[j] - 30 * h + 1); ctx.scale(h, h);
        ctx.fill(m.p[step]); if (m.rider) ctx.fill(RIDER);
        ctx.restore();
      }
      ctx.restore();
    }

    // ---- shore
    let sunX = 0, sunR = 0, y0s = 0, beach = 0;
    function cutShore(c) {          // the still parts: sky, sun's rim, the sand's stipple
      y0s = H * .3; beach = H * .84; sunX = W * (document.dir === 'rtl' ? .3 : .7); sunR = clamp(H * .13, 28, 80);
      const dx = 3, cols = Math.ceil(W / dx) + 1, xs = new Float32Array(cols), ys = new Float32Array(cols);
      for (let j = 0; j < cols; j++) xs[j] = j * dx;
      begin();
      for (let k = 1; k < 26; k++) {          // ruled sky over the horizon, left open where the sun is
        const y = y0s - k * 3.6, fadeK = 1 - k / 26;
        ys.fill(y);
        row(xs, ys, () => fadeK > .66 ? 1 : 0, j => {
          if (fadeK < .3 && (j * 7 + k * 13) % 11 < 5) return true;   // the top breaks up
          const ddx = xs[j] - sunX, ddy = y - y0s;
          return ddx * ddx + ddy * ddy < sunR * sunR;
        });
      }
      paths[2].moveTo(sunX + sunR, y0s); paths[2].arc(sunX, y0s, sunR, 0, Math.PI, true);
      finish(c, inks());
      // the sand: a stipple on its own plate, shown only where the wash has left it
      const [sc, sx] = layer(); sand = sc;
      sx.fillStyle = inks();
      for (let i = 0, n = Math.round(W * 2.2); i < n; i++) {
        const py = Math.pow(rand(), .9), y = beach + 4 + py * (H - beach);
        sx.globalAlpha = .25 + .35 * (1 - py);
        sx.fillRect(rand() * W, y, 1, 1);
      }
    }
    function shore(t) {
      ctx.drawImage(plate, 0, 0, W, H);
      const ink = inks(), dx = 6, cols = Math.ceil(W / dx) + 1;
      const xs = new Float32Array(cols), ys = new Float32Array(cols);
      for (let j = 0; j < cols; j++) xs[j] = j * dx;
      // the wash: up the sand and back every eleven seconds, eased each way
      const c = (t % 11) / 11, rise = c < .3 ? easeOut(c / .3) : 1 - easeIO((c - .3) / .7);
      const wy = beach + (H - beach) * (.75 - .6 * rise);
      ctx.save(); ctx.beginPath(); ctx.rect(0, wy, W, H); ctx.clip(); ctx.drawImage(sand, 0, 0, W, H); ctx.restore();
      begin();
      // the sea: rows closing up towards the horizon, the swell running through them
      const N = Math.round(clamp((beach - y0s) / 4.2, 30, 72));
      for (let i = 0; i < N; i++) {
        const z = i / (N - 1), f = Math.pow(z, 1.6);
        const yb = y0s + (beach - y0s) * f, A = 1 + 7 * f, kx = .018 / (.25 + .75 * f);
        for (let j = 0; j < cols; j++) ys[j] = yb + A * (.6 * Math.sin(xs[j] * kx + t * .9 - i * .55) + .4 * Math.sin(xs[j] * kx * 2.3 - t * .6 + i * .3));
        const glit = sunR * (.5 + 1.6 * f), tick = Math.floor(t * 3);
        row(xs, ys, j => Math.min(3, Math.floor(clamp(.35 + (ys[j + 1] - ys[j]) / dx * .9 + .35 * f, 0, 1) * 4)),
          j => { const dd = Math.abs(xs[j] - sunX); return dd < glit && ((j + tick + i * 3) % 5) < 3 - dd / glit * 2; });  // the glitter path
      }
      for (let j = 0; j < cols; j++) ys[j] = beach + (wy - beach) * (.85 + .15 * Math.sin(xs[j] * .011 + 1.3));
      row(xs, ys, () => 3);                              // the wash's edge, and its foam
      for (let j = 0; j < cols; j++) ys[j] += 2.4 + 1.2 * Math.sin(xs[j] * .05 + t);
      row(xs, ys, () => 1);
      for (let y = beach + 3; y < wy - 2; y += 4) { paths[0].moveTo(0, y); paths[0].lineTo(W, y); }  // water over sand
      finish(ctx, ink);
      // a sail far out, crossing in about four minutes, and two gulls
      const sail = W + 30 - ((t * W / 240) % (W + 60)), bob = Math.round(Math.sin(t * 1.3));
      ctx.fillStyle = ink; ctx.globalAlpha = .75;
      ctx.beginPath(); ctx.moveTo(sail, y0s - 1 + bob); ctx.lineTo(sail + 3, y0s - 13 + bob); ctx.lineTo(sail + 6.5, y0s - 1 + bob); ctx.closePath(); ctx.fill();
      ctx.fillRect(sail - 2, y0s - 1 + bob, 11, 1.5);
      ctx.globalAlpha = .7; ctx.strokeStyle = ink; ctx.lineWidth = 1; ctx.lineCap = 'round';
      ctx.lineWidth = 1.3;
      for (const [gx, gy, sp, ph] of [[.22, .46, 18, 0], [.27, .52, 15, 1.7]]) {
        const x = ((gx * W + t * sp) % (W + 80)) - 40, y = H * gy * .55 + 6 * Math.sin(t * .4 + ph);
        const flap = (Math.floor(t * 3 + ph) % 2) ? 3 : -1.5;
        ctx.beginPath(); ctx.moveTo(x - 10, y + flap * 1.6); ctx.quadraticCurveTo(x - 5, y - 3, x, y); ctx.quadraticCurveTo(x + 5, y - 3, x + 10, y + flap * 1.6); ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }

    function cut() {
      const [pc, px] = layer(); plate = pc;
      if (kind === 'shore') cutShore(px);
      else { cutDunes(px, 0); const [scv, sx] = layer(); cutDunes(sx, .3); shadow = scv; band = layer(); }
    }
    function draw(now) {
      ctx.clearRect(0, 0, W, H);
      const t = still() ? 38 : (now - t0) / 1000;   // a still frame with the caravan in view
      kind === 'shore' ? shore(t) : dunes(t);
    }
    function resize() {
      W = stage.clientWidth; H = stage.clientHeight; d = DPR();
      cv.width = Math.round(W * d); cv.height = Math.round(H * d); ctx.setTransform(d, 0, 0, d, 0, 0);
      cut(); draw(performance.now());
    }
    function loop() {
      clearTimeout(timer);
      if (!visible || still()) return;
      draw(performance.now());
      timer = setTimeout(() => requestAnimationFrame(loop), 1000 / 12);   // 12 frames a second
    }
    return {
      start(k) { kind = k; resize(); },
      show(v) { visible = v; if (v) loop(); else clearTimeout(timer); },
      resize, retheme() { cut(); draw(performance.now()); }
    };
  })();

  // ---------------------------------------------------------------- the tide
  const tide = (() => {
    const cv = stage.querySelector('canvas.tide');
    const gl = cv.getContext('webgl', { antialias: false, premultipliedAlpha: false, alpha: true });
    if (!gl) return null;
    const mask = document.createElement('canvas'), mctx = mask.getContext('2d');
    const trail = document.createElement('canvas'), tctx = trail.getContext('2d');
    const VS = 'attribute vec2 p;varying vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0.,1.);}';
    const FS = `precision mediump float;varying vec2 uv;
uniform sampler2D uMark,uTrail;uniform vec2 uRes;uniform float uTime,uFront,uWet,uDark;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*n(p);p*=2.03;a*=.5;}return v;}
void main(){
  vec2 px=uv*uRes;float asp=uRes.x/uRes.y;
  // sand: two tones and a fine grain
  vec3 dry=mix(vec3(.909,.886,.843),vec3(.851,.82,.761),fbm(px*.012));
  vec3 wetc=vec3(.69,.65,.59);vec3 foam=vec3(.97,.96,.94);vec3 sea=vec3(.74,.75,.72);
  if(uDark>.5){dry=mix(vec3(.22,.20,.18),vec3(.25,.23,.21),fbm(px*.012));wetc=vec3(.15,.14,.12);foam=vec3(.78,.74,.68);sea=vec3(.17,.17,.16);}
  float grain=(h(floor(px))-.5)*.035;
  // the wordmark pressed in: relief from the blurred mask's slope, lit from the upper left
  vec2 e=vec2(1.5)/uRes;
  float m=texture2D(uMark,uv).r;
  float gx=texture2D(uMark,uv+vec2(e.x,0)).r-texture2D(uMark,uv-vec2(e.x,0)).r;
  float gy=texture2D(uMark,uv+vec2(0,e.y)).r-texture2D(uMark,uv-vec2(0,e.y)).r;
  float relief=(gy-gx)*.9;float press=m*.07;
  // the water: a front with a noisy lip, rising from the bottom of the frame
  float front=uFront+.035*(fbm(vec2(uv.x*6.+uTime*.15,uTime*.1))-.5);
  float under=smoothstep(front+.004,front-.004,uv.y);
  float lip=exp(-pow((uv.y-front)/.012,2.))*step(.02,uFront);
  float caust=pow(fbm(vec2(uv.x*14.+uTime*.6,uv.y*22.-uTime*.4)),3.)*.35;
  // wet sand: where the last wash reached, drying back
  float wet=uWet*smoothstep(uWet*.9+.02,uWet*.9-.02,uv.y);
  float tr=texture2D(uTrail,uv).r;
  vec3 c=mix(dry,wetc,.55*wet+.35*tr*max(wet,.25));
  c=c*(1.-press)+relief*.25+grain;
  vec3 water=mix(c,sea+caust*.25,.55);
  c=mix(c,water,under*.85);
  c=mix(c,foam,lip*.8);
  gl_FragColor=vec4(c,1.);
}`;
    function sh(t, src) { const s = gl.createShader(t); gl.shaderSource(s, src); gl.compileShader(s); return s; }
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null;
    gl.useProgram(pr);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    const U = n => gl.getUniformLocation(pr, n);
    const tex = unit => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); return t; };
    const tMark = tex(0), tTrail = tex(1);
    gl.uniform1i(U('uMark'), 0); gl.uniform1i(U('uTrail'), 1);
    let W = 0, H = 0, scale = 1, visible = false, running = false, t0 = performance.now(), last = 0, trailDirty = true;
    const CYCLE = 11000, RISE = 3400, FALL = 5000, PEAK = .62;

    function resize() {
      W = stage.clientWidth; H = stage.clientHeight; scale = Math.min(DPR(), 1.25) * .75;
      cv.width = Math.round(W * scale); cv.height = Math.round(H * scale);
      gl.viewport(0, 0, cv.width, cv.height);
      // the pressed wordmark: mask drawn, then softened so its edges read as a slope in sand
      mask.width = cv.width; mask.height = cv.height;
      mctx.setTransform(1, 0, 0, 1, 0, 0); mctx.clearRect(0, 0, mask.width, mask.height);
      mctx.fillStyle = '#000'; mctx.fillRect(0, 0, mask.width, mask.height);
      mctx.filter = `blur(${Math.max(1.5, cv.width / 700)}px)`; mctx.fillStyle = '#fff';
      const mw = Math.min(cv.width * .7, 1000 * scale);
      drawMark(mctx, (cv.width - mw) / 2, cv.height * .12, mw);
      mctx.filter = 'none';
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tMark);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, mask);
      trail.width = Math.round(cv.width / 2); trail.height = Math.round(cv.height / 2);
      tctx.fillStyle = '#000'; tctx.fillRect(0, 0, trail.width, trail.height); trailDirty = true;
      gl.uniform2f(U('uRes'), cv.width, cv.height);
      frame(performance.now(), true);
    }
    // where the water is, 0 (bottom of the frame) to PEAK, through one wash
    function wash(ms) {
      const t = ms % CYCLE;
      if (t < RISE) return { front: PEAK * easeOut(t / RISE), wet: PEAK * easeOut(t / RISE), dry: 0 };
      if (t < RISE + FALL) { const k = easeIO((t - RISE) / FALL); return { front: PEAK * (1 - k), wet: PEAK, dry: 0 }; }
      const k = clamp((t - RISE - FALL) / 2600, 0, 1); return { front: 0, wet: PEAK * (1 - .55 * k), dry: k };
    }
    function frame(now, force) {
      if (!force && now - last < 33) return; last = now;
      const ms = reduce ? 5200 : now - t0, w = wash(ms);
      // the wash smooths away what the pointer drew wherever it reaches
      if (w.front > .02) { const y = trail.height * (1 - w.front); tctx.globalCompositeOperation = 'source-over'; tctx.fillStyle = 'rgba(0,0,0,.08)'; tctx.fillRect(0, y, trail.width, trail.height - y); trailDirty = true; }
      if (trailDirty) { gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tTrail); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, trail); trailDirty = false; }
      gl.uniform1f(U('uTime'), ms / 1000); gl.uniform1f(U('uFront'), w.front); gl.uniform1f(U('uWet'), w.wet); gl.uniform1f(U('uDark'), dark() ? 1 : 0);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    function loop(now) { if (!running) return; frame(now); if (visible && !root.classList.contains('paused')) requestAnimationFrame(loop); else running = false; }
    cv.addEventListener('pointermove', e => {
      const r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * trail.width, y = (e.clientY - r.top) / r.height * trail.height;
      tctx.fillStyle = 'rgba(255,255,255,.55)'; tctx.beginPath(); tctx.arc(x, y, Math.max(2, trail.width / 260), 0, Math.PI * 2); tctx.fill(); trailDirty = true;
    });
    return {
      start() { resize(); },
      show(v) { visible = v; if (v && !running && !reduce) { running = true; requestAnimationFrame(loop); } },
      resize, retheme() { frame(performance.now(), true); }
    };
  })();

  // which scene, kept in step with the versions panel, the theme and the pause button
  let scene = null, name = '', inView = false;
  function choose() {
    const want = ['dunes', 'shore', 'tide'].includes(root.dataset.footer) ? root.dataset.footer : 'dunes';
    const pick = want === 'tide' && tide ? tide : engrave;
    const label = pick === tide ? 'tide' : want === 'tide' ? 'dunes' : want;
    if (label === name) return;
    scene?.show(false);
    footer.dataset.scene = name = label; scene = pick;
    scene.start(label);
    scene.show(inView);
  }
  new IntersectionObserver(([e]) => { inView = e.isIntersecting; scene?.show(inView); }, { rootMargin: '120px 0px' }).observe(stage);
  addEventListener('resize', () => scene?.resize());
  addEventListener('tl:variant', choose);
  new MutationObserver(() => { scene?.retheme(); scene?.show(inView); }).observe(root, { attributes: true, attributeFilter: ['data-theme', 'class'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => scene?.retheme());
  choose();
})();
