#!/usr/bin/env python3
"""Build the illustrated Passalacqua estate map (an original drawing, not the hotel's art)
and write it to tools/snippets/passalacqua-estate-map.html.

The snippet (scoped .pm-* CSS + inline SVG + legend) is pasted into
grand-hotel-tremezzo-vs-passalacqua.html and hotels/passalacqua-lake-como.html
between <!--pm-map--> and <!--/pm-map--> markers. Rerun, then
`python3 tools/passalacqua_estate_map.py --inject` to refresh both pages.

Layout follows the estate from the lake up: dock and lakeside garden, the
lower fountain, tennis court / outdoor cinema / Casa al Lago, olive grove and
gardens, the outdoor gym, pool and Italian garden, the Villa, then the Palazz
and spa at the top, with the tunnel from the spa down to the gardens.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/tools/snippets/passalacqua-estate-map.html'
PAGES = ['grand-hotel-tremezzo-vs-passalacqua.html', 'hotels/passalacqua-lake-como.html']

W, H = 900, 1010
BOT, TOP = 760, 70            # terrace polygon: bottom y and top y
BL, TL = 110, 300             # left edge x at bottom / top (mirrored on the right)
INK, ROSE, GRASS, TREE, DARK = '#2E3A4A', '#B98A86', '#E3E8D4', '#7E9A78', '#5F7A5C'
CLAY, WATER, BRASS, PAPER = '#C98F66', '#AFC9D6', '#836229', '#FBF8F1'


def lx(y):
    return BL + (BOT - y) * (TL - BL) / (BOT - TOP)


def rx(y):
    return W - lx(y)


def tree(x, y, r=11, c=TREE):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{DARK}" stroke-width="1"/>'
            f'<circle cx="{x - r * .3:.1f}" cy="{y - r * .3:.1f}" r="{r * .45:.1f}" fill="#9DB596" opacity=".7"/>')


def cypress(x, y, h=34):
    return f'<ellipse cx="{x}" cy="{y}" rx="6" ry="{h / 2}" fill="{DARK}" stroke="#46604a" stroke-width="1"/>'


def label(x, y, t, size=15, anchor='middle', italic=True, color=INK, weight=400):
    st = 'italic' if italic else 'normal'
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-style="{st}" '
            f'font-weight="{weight}" fill="{color}" class="pm-disp">{t}</text>')


def building(x, y, w, h, roof='#C98F8F', wall='#F1E3D6', windows=6):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{x - 6} {y} L{x + w * .12} {y - 14} L{x + w * .88} {y - 14} L{x + w + 6} {y} Z" '
         f'fill="{roof}" stroke="{INK}" stroke-width="1.4"/>']
    gap = w / (windows + 1)
    for i in range(windows):
        wx = x + gap * (i + 1) - 4
        s.append(f'<rect x="{wx:.1f}" y="{y + h * .28:.1f}" width="8" height="{h * .4:.1f}" fill="{INK}" opacity=".55"/>')
    return ''.join(s)


def pin(x, y, n):
    return (f'<g class="pm-pin"><circle cx="{x}" cy="{y}" r="17" fill="{BRASS}" stroke="{PAPER}" stroke-width="3"/>'
            f'<text x="{x}" y="{y + 5.5}" font-size="16" text-anchor="middle" fill="{PAPER}" class="pm-num">{n}</text></g>')


def svg():
    p = []
    p.append(f'<svg class="pm-svg" viewBox="0 0 {W} {H}" width="100%" role="img" '
             f'aria-label="Illustrated map of the Passalacqua estate, from the Palazz and the Villa at the top of the terraced gardens down to Casa al Lago and the dock on Lake Como">')
    p.append('<defs><filter id="pm-rough"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="7"/>'
             '<feDisplacementMap in="SourceGraphic" scale="3"/></filter>'
             '<filter id="pm-wash"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="3" seed="3" result="t"/>'
             '<feColorMatrix in="t" type="matrix" values="0 0 0 0 .55  0 0 0 0 .72  0 0 0 0 .82  0 0 0 .35 0" result="c"/>'
             '<feComposite in="c" in2="SourceGraphic" operator="in" result="m"/><feBlend in="SourceGraphic" in2="m" mode="multiply"/></filter></defs>')
    p.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # Lake
    p.append(f'<path d="M0 845 C 150 828, 300 856, 450 840 S 760 826, {W} 848 L{W} {H} L0 {H} Z" fill="{WATER}" filter="url(#pm-wash)"/>')
    p.append(f'<path d="M0 845 C 150 828, 300 856, 450 840 S 760 826, {W} 848" fill="none" stroke="#6f93a6" stroke-width="2" filter="url(#pm-rough)"/>')
    for (x, y) in [(120, 900), (250, 950), (640, 905), (760, 960), (330, 985), (560, 975)]:
        p.append(f'<path d="M{x} {y} q 14 -6 28 0 t 28 0" fill="none" stroke="#6f93a6" stroke-width="1.4" opacity=".7"/>')
    # Dock + boats
    p.append(f'<rect x="438" y="836" width="24" height="112" fill="#B98A86" stroke="{INK}" stroke-width="1.2"/>')
    for i in range(7):
        p.append(f'<line x1="438" x2="462" y1="{846 + i * 15}" y2="{846 + i * 15}" stroke="{INK}" stroke-width=".6" opacity=".6"/>')
    for bx, by in [(405, 900), (492, 912)]:
        p.append(f'<path d="M{bx} {by - 24} q 9 -14 18 0 l 0 40 q -9 8 -18 0 Z" fill="#E9D9BF" stroke="{INK}" stroke-width="1.2"/>')
    p.append(label(712, 935, 'Lago di Como', 26))
    p.append(label(450, 990, 'The dock', 14))

    # Lakeside garden strip and lower wall
    p.append(f'<path d="M60 {BOT + 12} L{W - 60} {BOT + 12} L{W - 30} 838 L30 842 Z" fill="{GRASS}" stroke="{ROSE}" stroke-width="1.5" filter="url(#pm-rough)"/>')
    for x in range(70, W - 60, 36):
        p.append(tree(x + (9 if (x // 36) % 2 else 0), 800 + (6 if (x // 36) % 3 == 0 else 0), 10))
    p.append(f'<rect x="96" y="{BOT}" width="{W - 192}" height="10" fill="{ROSE}" stroke="{INK}" stroke-width="1"/>')

    # Terraces
    poly = f'M{BL} {BOT} L{TL} {TOP} L{W - TL} {TOP} L{W - BL} {BOT} Z'
    p.append(f'<path d="{poly}" fill="{GRASS}" stroke="{ROSE}" stroke-width="2" filter="url(#pm-rough)"/>')
    for y in (170, 285, 380, 455, 535, 660):
        p.append(f'<line x1="{lx(y):.1f}" x2="{rx(y):.1f}" y1="{y}" y2="{y}" stroke="{ROSE}" stroke-width="3" opacity=".75"/>')
    # Central stair
    p.append(f'<path d="M450 {BOT} L450 300" stroke="#E8D9C2" stroke-width="12"/>'
             f'<path d="M450 {BOT} L450 300" stroke="{INK}" stroke-width=".6" stroke-dasharray="2 5" opacity=".6"/>')
    # Cypress along the edges
    for y in range(140, BOT - 20, 58):
        p.append(cypress(lx(y) + 16, y))
        p.append(cypress(rx(y) - 16, y + 18))

    # Top: Palazz + spa
    p.append(building(352, 92, 196, 50, roof='#C98F8F', windows=7))
    p.append(f'<rect x="312" y="104" width="40" height="38" fill="#E7D3C3" stroke="{INK}" stroke-width="1.4"/>')
    p.append(label(450, 64, 'The Palazz', 22))
    p.append(label(332, 98, 'Spa', 14))

    # Villa
    p.append(building(342, 200, 216, 66, roof='#D6A79A', wall='#F6EDE1', windows=8))
    p.append(f'<rect x="436" y="240" width="28" height="26" fill="{INK}" opacity=".5"/>')
    p.append(label(450, 290, 'The Villa', 24))
    # Bar, a small pavilion left of the villa
    p.append(f'<rect x="576" y="238" width="36" height="24" fill="#F1E3D6" stroke="{INK}" stroke-width="1.2"/>')
    p.append(label(594, 230, 'Bar', 13))

    # Pool + Italian garden
    p.append(f'<ellipse cx="365" cy="332" rx="44" ry="18" fill="{WATER}" stroke="{INK}" stroke-width="1.3"/>')
    p.append(label(365, 337, 'Pool', 13))
    for i, (x, y) in enumerate([(520, 318), (556, 318), (538, 344), (574, 344)]):
        p.append(f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{DARK}" stroke-width="2"/>')
    p.append(label(548, 372, 'Italian garden', 13))

    # Rose garden / fruit garden
    for x in range(262, 330, 16):
        for y in (402, 420):
            p.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#D9A3A7" stroke="#9a6a6e" stroke-width=".8"/>')
    p.append(label(298, 444, 'Rose garden', 13))
    for x in range(560, 640, 22):
        p.append(tree(x, 410, 8, '#93AE84'))
    p.append(label(600, 444, 'Ancient fruit garden', 13))

    # Outdoor gym (magnolias), bocce, veggie garden
    p.append(tree(256, 490, 14, '#A8BE98'))
    p.append(tree(284, 500, 12, '#A8BE98'))
    p.append(f'<rect x="300" y="482" width="44" height="26" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    p.append(label(298, 528, 'Outdoor gym', 13))
    p.append(f'<rect x="548" y="478" width="70" height="14" fill="#E8D9C2" stroke="{INK}" stroke-width="1"/>')
    p.append(label(583, 474, 'Bocce', 12))
    for i in range(5):
        p.append(f'<line x1="{548 + i * 14}" x2="{548 + i * 14}" y1="500" y2="522" stroke="{DARK}" stroke-width="5" opacity=".75"/>')
    p.append(label(612, 528, 'Kitchen garden', 12, anchor='start'))

    # Olive grove
    for x, y in [(372, 560), (400, 578), (346, 586), (500, 566), (528, 584), (482, 592)]:
        p.append(tree(x, y, 10, '#A2B08E'))
    p.append(label(450, 620, 'Olive grove', 13))

    # Tennis court, outdoor cinema, Casa al Lago
    p.append(f'<rect x="196" y="604" width="128" height="58" fill="{CLAY}" stroke="{INK}" stroke-width="1.3"/>'
             f'<rect x="206" y="612" width="108" height="42" fill="none" stroke="#fff" stroke-width="1.6"/>'
             f'<line x1="260" x2="260" y1="612" y2="654" stroke="#fff" stroke-width="1.6"/>')
    p.append(label(260, 682, 'Tennis court', 13))
    p.append(f'<rect x="412" y="640" width="76" height="8" fill="{INK}" opacity=".75"/>')
    for x in range(418, 486, 12):
        p.append(f'<circle cx="{x}" cy="{664}" r="3" fill="{INK}" opacity=".5"/>')
    p.append(label(450, 690, 'Outdoor cinema', 13))
    p.append(building(586, 612, 96, 44, roof='#C98F8F', windows=4))
    p.append(label(634, 682, 'Casa al Lago', 18))

    # Lower fountain
    p.append(f'<path d="M405 {BOT - 4} A 45 34 0 0 1 495 {BOT - 4} Z" fill="{WATER}" stroke="{INK}" stroke-width="1.2"/>')
    p.append(f'<circle cx="450" cy="{BOT - 16}" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')

    # The tunnel: spa down to the gardens by the outdoor gym
    p.append(f'<path id="pm-tunnel" d="M330 144 C 262 210, 250 380, 262 470" fill="none" stroke="{BRASS}" '
             f'stroke-width="2.6" stroke-dasharray="7 6"/>')
    p.append(f'<text font-size="14" font-style="italic" fill="{BRASS}" class="pm-disp" dy="-7">'
             f'<textPath href="#pm-tunnel" startOffset="22%">the tunnel</textPath></text>')

    # Pins: 1 Villa, 2 Palazz, 3 Casa al Lago
    p.append(pin(450, 174, 1))
    p.append(pin(572, 92, 2))
    p.append(pin(704, 616, 3))

    p.append(label(32, 40, 'Moltrasio', 15, anchor='start', color='#6b675c'))
    p.append(label(W - 32, 40, 'not to scale', 13, anchor='end', color='#6b675c'))
    p.append('</svg>')
    return ''.join(p)


CSS = ('<style>.pm-card{background:#FBF8F1;border:1px solid rgba(131,98,41,.25);padding:clamp(8px,1.6vw,14px);'
       'box-shadow:0 18px 40px -30px rgba(40,30,10,.45);max-width:620px;margin:0 auto}'
       '.pm-svg{display:block;width:100%;height:auto}.pm-svg text{font-family:var(--body,Georgia,serif)}'
       '.pm-svg .pm-disp{font-family:var(--display,Georgia,serif)}.pm-svg .pm-num{font-family:var(--body,Georgia,serif)}'
       '.pm-legend{display:grid;gap:10px;margin-top:16px}.pm-legend p{margin:0;line-height:1.5;font-size:.95rem}'
       '.pm-n{display:inline-flex;width:24px;height:24px;border-radius:50%;background:#836229;color:#FBF8F1;font-size:12px;'
       'align-items:center;justify-content:center;margin-right:8px;vertical-align:1px}'
       '.pm-sub{display:block;color:var(--ash,#6b675c);font-size:.86rem;margin-top:2px;padding-left:32px}</style>')

LEGEND = ('<div class="pm-legend">'
          '<p><span class="pm-n">1</span><b>The Villa</b> &middot; 12 rooms and suites<span class="pm-sub">The 18th-century main house, above the gardens</span></p>'
          '<p><span class="pm-n">2</span><b>The Palazz</b> &middot; 8 rooms<span class="pm-sub">Behind the Villa, beside the spa and the tunnel</span></p>'
          '<p><span class="pm-n">3</span><b>Casa al Lago</b> &middot; 4 rooms<span class="pm-sub">Down by the water, with front-row lake views</span></p>'
          '</div>')


def snippet():
    return (f'<!--pm-map-->{CSS}<div class="pm-card">{svg()}{LEGEND}</div>'
            '<p class="body-2" style="margin-top:10px; font-size:.8rem; color:var(--ash);">My illustrated map of the estate, not to scale.</p><!--/pm-map-->')


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    s = snippet()
    open(OUT, 'w').write(s)
    print('wrote', OUT, len(s))
    if '--inject' in sys.argv:
        for f in PAGES:
            path = f'{ROOT}/{f}'
            h = open(path).read()
            new, n = re.subn(r'<!--pm-map-->.*?<!--/pm-map-->', lambda m: s, h, flags=re.S)
            assert n == 1, (f, n)
            open(path, 'w').write(new)
            print('injected', f)
