// Preview only, removed before going live: switch between the versions on the real page.
{
  const root = document.documentElement, ar = root.lang === 'ar';
  const getRaw = k => { try { return localStorage.getItem(k); } catch { return null; } };
  // a value saved from an earlier round of versions falls back to the first one
  const get = k => { const v = getRaw(k), g = groups.find(x => 'v-' + x[0] === k); return g && !g[1].includes(v) ? null : v; };
  const groups = [
    ['ctitle', ['one', 'two']],
    ['footer', ['dunes', 'coast', 'rider', 'atlas', 'oasis']]
  ];
  const set = (k, v) => { try { localStorage.setItem(k, v); } catch {} };
  const L = ar
    ? { title:'جرّب النسخ', note:'معاينة فقط', header:'شريط الرأس عند التمرير', contact:'بطاقة التواصل', footer:'التذييل', ctitle:'عنوان بطاقة التواصل', one:'سطر واحد حيث يتسع', two:'سطران كما كان', sky:'سماء الأفق', font:'خط النص العربي',
        hide:'يختفي نزولًا ويعود صعودًا', solid:'شريط ثابت', glass:'شريط زجاجي', frosted:'شريط زجاجي بلا حد', veil:'شريط فاتح كما كان', moving:'القماش يتحرك داكنًا', quiet:'صورة القماش خافتة', plain:'لون الليل فقط', window:'قماش الصفحة نفسه، داكنًا داخل البطاقة',
        dunes:'كثبان محفورة وقافلة بعيدة', coast:'الأطلسي من فوق، صورة', rider:'فارس على جرف فوق الشاطئ', atlas:'الأطلس بقلم الرصاص', oasis:'واحة بحبر أزرق' }
    : { title:'Try versions', note:'Preview only', header:'Header bar once you scroll', contact:'Contact card', footer:'Footer', ctitle:'Contact card heading', one:'One line where it fits', two:'Two lines, as before', sky:'Horizon sky', font:'Arabic body font',
        hide:'Steps away going down, back going up', solid:'Solid bar', glass:'Frosted bar', frosted:'Frosted, no border', veil:'Light bar, as before', moving:'The cloth moving, dark', quiet:'A faint still of the cloth', plain:'The night colour alone', window:'The page’s own cloth, dark inside the card',
        dunes:'Engraved dunes, a far caravan', coast:'The Atlantic from above, a photo', rider:'A rider on a cliff above the shore', atlas:'The Atlas in pencil', oasis:'An oasis in blue ink' };
  const fontsAr = ['IBM Plex Sans Arabic', 'Readex Pro', 'Noto Kufi Arabic', 'Noto Naskh Arabic', 'Almarai'];
  const apply = (g, v) => {
    if (g === 'font') root.style.setProperty('--body-ar', `"${v}", system-ui, sans-serif`);
    else if (v === 'auto') delete root.dataset[g]; else root.dataset[g] = v;
  };
  for (const [g, opts] of groups) apply(g, get('v-' + g) || opts[0]);
  if (ar && get('tryfont-ar')) apply('font', get('tryfont-ar'));
  dispatchEvent(new Event('tl:variant'));
  const field = (g, opts, label) => `<fieldset><legend>${L[g]}</legend>${opts.map((o, i) => {
    const cur = g === 'font' ? (get('tryfont-ar') || fontsAr[0]) : (get('v-' + g) || groups.find(x => x[0] === g)[1][0]);
    return `<label><input type="radio" name="v-${g}" value="${o}" ${cur === o ? 'checked' : ''}> <span${g === 'font' ? ` style="font-family:'${o}'"` : ''}>${label(o)}</span></label>`;
  }).join('')}</fieldset>`;
  const d = document.createElement('details');
  d.className = 'tryfont';
  d.innerHTML = `<summary>${L.title}</summary><div class="scroll"><p class="label" style="margin:4px 14px 0">${L.note}</p>${groups.map(([g, o]) => field(g, o, x => L[x])).join('')}${ar ? field('font', fontsAr, x => x) : ''}</div>`;
  d.addEventListener('change', e => {
    const g = e.target.name.slice(2), v = e.target.value;
    if (g === 'font') set('tryfont-ar', v); else set('v-' + g, v);
    apply(g, v);
    dispatchEvent(new Event('tl:variant'));
  });
  document.body.appendChild(d);
}
