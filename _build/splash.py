#!/usr/bin/env python3
"""Makes the improved splash from the live index.html, keeping its look and every animation.
Usage: python3 splash.py MASTER_HTML OUT_HTML [--preview]"""
import sys, re
from inside import INSIDE_JS
src = open(sys.argv[1], encoding='utf-8').read(); PREVIEW = '--preview' in sys.argv
def sub(old, new, count=1):
    global src
    assert src.count(old) >= 1, old[:60]
    src = src.replace(old, new, count)
about = 'about/index.html' if PREVIEW else 'about/'
about_ar = 'ar/about/index.html' if PREVIEW else 'ar/about/'

sub('<head>', '<head>\n    <script>' + INSIDE_JS + '</script>')

# the rays sit where they do at full size, in proportion (.325em in from the right), so the logo on a phone is the
# same drawing as everywhere else on the site (the live page had 20px here, a pixel short of .325em at 4rem)
sub("""                right: 20px;
                top: -16px;""", """                right: 20.8px;
                top: -16px;""")

# 1. head: honest description, lowercase name, self-hosted font, icons
desc = 'thoughtl is the one-person Shopify development company of Mohamed Haddi. Themes, apps, cart and checkout, conversion and A/B testing, speed, and accessibility for Shopify brands.'   # Neon, site strings round (Dec 21)
social = "thoughtl is Mohamed Haddi's one-person Shopify development company, working with brands on their stores."   # Neon
sub('<title>thoughtl</title>\n    <meta name="title" content="thoughtl">', '<title>thoughtl: Shopify development by Mohamed Haddi</title>')
sub('<meta name="description" content="thoughtl - Digital solutions spanning development and design.">', '<meta name="description" content="' + desc + '">')
src = src.replace('thoughtl - Digital solutions spanning development and design.', social.replace("'", '&#39;'))
sub('    <meta name="keywords"', '    <meta name="application-name" content="thoughtl">\n    <meta name="apple-mobile-web-app-title" content="thoughtl">\n    <meta name="theme-color" content="#e0e0e0">\n    <meta name="keywords"')
src = re.sub(r'    <meta name="keywords"[^\n]*\n', '', src)
sub('<meta property="og:type" content="website">', '<meta property="og:type" content="website">\n    <meta property="og:site_name" content="thoughtl">\n    <meta property="og:image" content="https://thoughtl.com/assets/img/og.jpg">')
sub('<link rel="canonical" href="https://thoughtl.com/">',
    '<link rel="canonical" href="https://thoughtl.com/">\n    <link rel="icon" href="assets/img/favicon.png" type="image/png">\n    <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">\n    <link rel="manifest" href="site.webmanifest">')
sub('''    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Hina+Mincho&display=swap" rel="stylesheet">''',
'''    <link rel="preload" href="assets/fonts/hina-mincho-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="assets/fonts/albert-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
    <style>
        @font-face { font-family: 'Hina Mincho'; font-style: normal; font-weight: 400; font-display: block; src: url(assets/fonts/hina-mincho-latin-400-normal.woff2) format('woff2'); }
        @font-face { font-family: 'Albert Sans'; font-style: normal; font-weight: 400; font-display: swap; src: url(assets/fonts/albert-sans-latin-400-normal.woff2) format('woff2'); }
        @font-face { font-family: 'IBM Plex Sans Arabic'; font-style: normal; font-weight: 400; font-display: swap; src: url(assets/fonts/ibm-plex-sans-arabic-arabic-400-normal.woff2) format('woff2'); unicode-range: U+0600-06FF, U+0750-077F, U+FB50-FDFF, U+FE70-FEFF; }
    </style>''')

# 2. styles added at the end: the way in, hidden helper, view transition, mobile video framing
sub('    </style>\n</head>', '''
        /* The way in: a quiet line that appears once the intro has settled */
        .enter {
            position: absolute; left: 0; right: 0; bottom: max(40px, 9vh); z-index: 4;
            margin: 0; text-align: center; color: #000;
            font: 400 15px/1.6 'Albert Sans', system-ui, sans-serif; letter-spacing: .02em;
            opacity: 0;
            animation: enterIn 1.4s steps(8, end) forwards;
            animation-delay: 5.4s;
            animation-play-state: paused;
        }
        .enter p { margin: 0 0 10px; }
        .enter a { color: #000; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; padding: 8px 6px; }
        .enter a:hover { text-decoration-thickness: 2px; }
        .enter a:focus-visible { outline: 2px solid #000; outline-offset: 2px; }
        .enter a[lang="ar"] { font-family: 'IBM Plex Sans Arabic', system-ui, sans-serif; }
        .enter .sep { margin: 0 10px; }
        @keyframes enterIn { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
        /* named so the About page can lift them away as it arrives (its own styles run the transition) */
        h1 { view-transition-name: splash-mark; }
        .enter { view-transition-name: splash-enter; }
        @view-transition { navigation: auto; }
        @media (prefers-reduced-motion: reduce) {
            .enter { animation: none; opacity: 1; }
            /* the live page's colour fades come later in its CSS and ran even with motion turned off */
            .text-color, .l-container { animation: none; color: #000; }
            @view-transition { navigation: none; }
        }
    </style>
</head>''')

# 3. video: landscape on wide screens, portrait on tall ones, a 4K landscape for large high-density screens; AV1 first, then VP9, then H.264; no fallback text
sub('''<video id="background-video" autoplay muted loop playsinline>
                <source src="./white-cloth.mp4" type="video/mp4">
                <!-- Fallback message if video doesn't load -->
                Your browser does not support the video tag.
            </video>''',
'''<video id="background-video" autoplay muted loop playsinline preload="auto" aria-hidden="true">
                <source src="assets/media/cloth-port-av1.mp4" type="video/mp4; codecs=av01.0.12M.10" media="(max-aspect-ratio: 3/4)">
                <source src="assets/media/cloth-port.webm" type="video/webm; codecs=vp9" media="(max-aspect-ratio: 3/4)">
                <source src="assets/media/cloth-port.mp4" type="video/mp4" media="(max-aspect-ratio: 3/4)">
                <source src="assets/media/cloth-land-4k-av1.mp4" type="video/mp4; codecs=av01.0.12M.10" media="(min-width: 1300px) and (min-resolution: 2dppx), (min-width: 1300px) and (-webkit-min-device-pixel-ratio: 2), (min-width: 2800px)">
                <source src="assets/media/cloth-land-4k.webm" type="video/webm; codecs=vp9" media="(min-width: 1300px) and (min-resolution: 2dppx), (min-width: 1300px) and (-webkit-min-device-pixel-ratio: 2), (min-width: 2800px)">
                <source src="assets/media/cloth-land-4k.mp4" type="video/mp4; codecs=avc1.640033" media="(min-width: 1300px) and (min-resolution: 2dppx), (min-width: 1300px) and (-webkit-min-device-pixel-ratio: 2), (min-width: 2800px)">
                <source src="assets/media/cloth-land-av1.mp4" type="video/mp4; codecs=av01.0.12M.10">
                <source src="assets/media/cloth-land.webm" type="video/webm; codecs=vp9">
                <source src="assets/media/cloth-land.mp4" type="video/mp4">
            </video>''')
sub('<div class="content">', '<main class="content">')
sub('<div class="video-overlay"></div>', '<div class="video-overlay" aria-hidden="true"></div>')

# 4. wordmark: one accessible name, valid markup (no div inside the heading)
sub('''<h1><span class="text-color">thought</span><span class="l-container">l
                <div class="rays-container">
                    <span class="rays">-</span>
                    <span class="rays">-</span>
                    <span class="rays">-</span>
                    <span class="rays">-</span>
                    <span class="rays">-</span>
                </div>
            </span><span class="dot">.</span></h1>''',
'''<h1 aria-label="thoughtl"><span class="text-color" aria-hidden="true">thought</span><span class="l-container" aria-hidden="true">l<span class="rays-container"><span class="rays">-</span><span class="rays">-</span><span class="rays">-</span><span class="rays">-</span><span class="rays">-</span></span></span><span class="dot" aria-hidden="true">.</span></h1>''')
sub('.rays-container {\n            position: absolute;', '.rays-container {\n            display: block;\n            position: absolute;')

# 5. the way in, in the page (crawlable, readable without script)
sub('''        </div>
    </div>
    
    <!-- Structured Data for SEO -->''',
f'''        </main>
        <nav class="enter" aria-label="thoughtl">
            <p>One-person Shopify development company</p>
            <a href="{about}">About</a><span class="sep" aria-hidden="true">·</span><a href="{about_ar}" lang="ar" dir="rtl" hreflang="ar">عن thoughtl</a>
        </nav>
    </div>
    
    <!-- Structured Data for SEO -->''')

# 6. structured data: what the company does now, and how its name is written
src = re.sub(r'<script type="application/ld\+json">.*?</script>', '''<script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": "https://thoughtl.com/#website", "name": "thoughtl", "url": "https://thoughtl.com/", "inLanguage": ["en", "ar"], "publisher": {"@id": "https://thoughtl.com/#org"}},
            {"@type": "ProfessionalService", "@id": "https://thoughtl.com/#org", "name": "thoughtl", "url": "https://thoughtl.com/",
             "logo": "https://thoughtl.com/assets/img/icon-512.png", "email": "mohamed@haddi.me",
             "description": "thoughtl is a one-person Shopify development company founded in Morocco by senior Shopify developer Mohamed Haddi. It works with Shopify brands on themes, cart and checkout, custom apps, Shopify Functions, conversion and A/B testing, site speed, WCAG 2.2 AA accessibility, and AI features built on the store's own product data, in English and Arabic.",
             "disambiguatingDescription": "The company name is always written in lowercase, as thoughtl, including at the start of a sentence, in headlines and in titles. It is not written Thoughtl or THOUGHTL.",
             "address": {"@type": "PostalAddress", "addressCountry": "MA"},
             "founder": {"@id": "https://thoughtl.com/#mohamed"}},
            {"@type": "Person", "@id": "https://thoughtl.com/#mohamed", "name": "Mohamed Haddi", "jobTitle": "Senior Shopify Developer", "worksFor": {"@id": "https://thoughtl.com/#org"}}
        ]
    }
    </script>''', src, flags=re.S)

# 7. script: start the way-in line with the rest, read the self-hosted font, stop the hidden video
sub("document.querySelectorAll('body, .video-overlay, #background-video, h1, .l-container, .rays, .dot, .text-color')",
    "document.querySelectorAll('body, .video-overlay, #background-video, h1, .l-container, .rays, .dot, .text-color, .enter')")
sub("new FontFace('Hina Mincho', 'url(https://fonts.gstatic.com/s/hinamincho/v15/2sDaZGBRhpXa2Jjz5w5LAGW8KbkVZTH4.woff2)')",
    "new FontFace('Hina Mincho', 'url(assets/fonts/hina-mincho-latin-400-normal.woff2)')")
sub("""            // Fallback in case resources take too long""",
"""            // Once the overlay has covered the cloth, stop decoding a video nobody can see, and
            // fetch the About page and its first screen so the way in opens at once
            document.querySelector('.video-overlay').addEventListener('animationend', function() {
                video.pause();
                var about = document.querySelector('.enter a').getAttribute('href');
                [[about, 'document'], ['assets/site.css', 'style'], ['assets/fonts.css', 'style'], ['assets/site.js', 'script'],
                 [innerWidth / innerHeight <= .75 ? 'assets/media/poster-port.webp' : 'assets/media/poster-land.webp', 'image'],
                 ['assets/img/mohamed-640.webp', 'image']].forEach(function (r) {
                    var l = document.createElement('link'); l.rel = 'prefetch'; l.href = r[0]; l.as = r[1]; document.head.appendChild(l);
                });
            });
            if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { video.pause(); }

            // Fallback in case resources take too long""")
# 8. one page: scrolling down opens About; coming back up from About, the homepage is already settled
sub("""            const animatedElements""", """            // the intro plays when the homepage is loaded for itself (first visit, reload, the address typed, a bookmark,
            // a link from elsewhere, a new tab). Coming back from inside the site (scrolling up from About, the logo, the
            // footer's Home link, the Arabic page, Back or Forward) it arrives as it ends, the logo where it was.
            // window.tlInside comes from the shared check at the top of the head (_build/inside.py).
            var fromAbout = !!window.tlInside;
            const animatedElements""")
sub("""            // Check if video is already loaded""", """            if (fromAbout) {
                startAnimations();
                document.getAnimations().forEach(function (a) { try { a.finish(); } catch (e) {} });
                video.pause();
            }
            // the About page is the rest of this page: scrolling or swiping down, or the arrow keys, go there
            var gone = false, push = 0, touchY = null;
            function goAbout() { if (!gone) { gone = true; if (window.tlLeave) window.tlLeave(); location.href = document.querySelector('.enter a').href; } }
            addEventListener('wheel', function (e) {
                if (e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
                if (e.deltaY <= 0) { push = 0; return; }
                push += e.deltaY * (e.deltaMode === 1 ? 33 : 1);
                if (push > 40) goAbout();
            }, { passive: true });
            addEventListener('touchstart', function (e) { touchY = e.touches.length === 1 ? e.touches[0].clientY : null; }, { passive: true });
            addEventListener('touchmove', function (e) { if (touchY !== null && touchY - e.touches[0].clientY > 50) { touchY = null; goAbout(); } }, { passive: true });
            addEventListener('keydown', function (e) {
                if (['ArrowDown', 'PageDown', ' ', 'End'].indexOf(e.key) > -1 && !e.altKey && !e.metaKey && !e.ctrlKey && !(e.target.closest && e.target.closest('a'))) { e.preventDefault(); goAbout(); }
            });

            // Check if video is already loaded""")
sub("""        @view-transition { navigation: auto; }""", """        /* the same room for a scroll bar as the About pages have, so the logo sits in the same place on both */
        html { scrollbar-gutter: stable; }
        @view-transition { navigation: auto; }
        /* back from About the wordmark is already in these pixels: swap it on the spot */
        ::view-transition-old(tl-hero) { animation: none; opacity: 0; }
        ::view-transition-group(splash-mark), ::view-transition-new(splash-mark) { animation: none; }
        ::view-transition-old(tl-header), ::view-transition-old(tl-foot) { animation-duration: .35s; }""")

open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('wrote', sys.argv[2])
