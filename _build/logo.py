#!/usr/bin/env python3
"""Builds the thoughtl wordmark as SVG from Hina Mincho's own outlines, with the rays placed
the way the homepage and his logo files have them: five of the font's own hyphens, turned 0 to 180 degrees in
45-degree steps about one point above the l. The homepage sets them as text ("-" in Hina Mincho at the wordmark's size,
rotated about 160% 75% of its box); the point and the hyphen's place were measured there (Dec 21) and are copied here.
Units are font units (1000 per em), baseline at y=0, y grows downwards."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import json, sys, pathlib

FONT = pathlib.Path(__file__).resolve().parent.parent / 'assets/fonts/hina-mincho-latin-400-normal.woff2'
f = TTFont(str(FONT)); gs = f.getGlyphSet(); cmap = f.getBestCmap(); hmtx = f['hmtx']

# the glyphs are placed as a browser sets "thoughtl." in this font: with the font's own kerning (HarfBuzz), not
# with bare advance widths. Without it the "h" sat 30 units further from the "o" than the homepage's live text, so
# the start of the word stood a few pixels left of the homepage's on the way into About.
def shaped(text):
    import io, uharfbuzz as hb
    t = TTFont(str(FONT)); t.flavor = None; buf = io.BytesIO(); t.save(buf)
    font = hb.Font(hb.Face(buf.getvalue())); b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(font, b)
    return [(p.x_advance, p.x_offset) for p in b.glyph_positions]
POS = shaped('thoughtl.')

def glyphs(text, x0=0, start=0):
    pen = SVGPathPen(gs); x = x0
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]; adv, off = POS[start + i]
        gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x + off, 0)))  # flip y
        x += adv
    return pen.getCommands(), x

thought, x_l = glyphs('thought')
ell, x_dot = glyphs('l', x_l, 7)
dot, x_end = glyphs('.', x_dot, 8)
# the frame keeps the size it had when the rays were drawn as strokes (centre 105 units into the l, 674 above the
# baseline, radius 490, stroke 49), so the logo's box, and every place that positions it, stays as it was
CX, CY, R1, R2, SW = x_l + 105, -674, 287, 490, 49
# the rays: the hyphen glyph, its pen 534.69 units left of and 187.5 units below the point it turns about, which is
# 100.51 units right of the l's pen and 662.5 units above the baseline (homepage at 80px: 8.04px and 53px)
OX, OY, HX, HY = x_l + 100.51, -662.5, -534.69, 187.5
_hp = SVGPathPen(gs); gs[cmap[ord('-')]].draw(TransformPen(_hp, (1, 0, 0, -1, HX, HY))); HYPHEN = _hp.getCommands()
# the period's outline box, for the falling dot
pb = [int(v) for v in (40, 0, 125, 85)]
DOTX, DOTY = x_dot + (pb[0] + pb[2]) / 2, 0
LEFT, TOP, RIGHT, BOTTOM = 0, CY - R2 - SW, CX + R2 + SW / 2 + 6, 240
VB = f'{LEFT} {TOP:.0f} {RIGHT - LEFT:.0f} {BOTTOM - TOP:.0f}'

def svg(cls='mark', label='thoughtl', halo=False):
    rays = []
    for i, a in enumerate((0, 45, 90, 135, 180)):
        h = f'<path class="halo" d="{HYPHEN}"/>' if halo else ''
        rays.append(f'<g class="ray" style="--r:{a}deg;--i:{i}">{h}<path class="core" d="{HYPHEN}"/></g>')
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="{VB}" {aria} focusable="false" overflow="visible">'
            f'<path class="word" d="{thought} {ell}"/>'
            f'<svg x="{OX:.1f}" y="{OY}" overflow="visible" class="rays">{"".join(rays)}</svg>'
            f'<svg x="{DOTX:.1f}" y="{DOTY}" overflow="visible"><g class="dot"><path transform="translate({-DOTX:.1f},0)" d="{dot}"/></g></svg>'
            f'</svg>')

# The logo as live text, set exactly as the homepage sets it (the same spans, the same hyphen rays turned about
# 160% 75% of their box, the same kerning breaks at the inline-blocks), inside a box the size of the SVG frame above
# with its baseline 1.213em down. A browser then draws it the way it draws the homepage's text, so it has the same
# weight on every screen: macOS, for one, thickens text slightly when it renders it and doesn't thicken an SVG fill.
def html(cls='mark', label='thoughtl'):
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    rays = ''.join(f'<span class="ray" style="--r:{a}deg;--i:{i}">-</span>' for i, a in enumerate((0, 45, 90, 135, 180)))
    return (f'<span class="{cls}" {aria}><span class="word"><span class="t">thought</span>'
            f'<span class="l">l<span class="rays">{rays}</span></span><span class="dot">.</span></span></span>')

META = dict(viewBox=VB, width_em=(RIGHT - LEFT) / 1000, height_em=(BOTTOM - TOP) / 1000, baseline_em=BOTTOM / 1000)
if __name__ == '__main__':
    print(json.dumps(META))
    pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/mark.svg').write_text(
        svg().replace('<svg class="mark"', '<svg xmlns="http://www.w3.org/2000/svg" class="mark" style="--s:1" width="1000"'))
