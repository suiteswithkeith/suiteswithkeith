"""Insert a one-hotel 'Where it sits' illustrated map into hotel review pages.

usage: python3 tools/maps/single.py paris [london ...]          # every hotel in those region configs
       python3 tools/maps/single.py paris:mandarin-oriental-lutetia-paris   # one hotel

Uses the same region configs and hand-sketched style as the comparison maps
(tools/maps/regions/out-*.json, render.py with single=True). Rerunnable: an
existing #where-it-sits section is replaced. The map goes after the photo grid
(and the video row, if the page has one).
"""
import html, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import render as RM
from insert import CSS, names_for, strip
R = os.path.abspath(os.path.join(D, '..', '..')) + '/'

def walk_min(m): return max(2, round(m * 1.3 / 80))

def section(cfg, slug, name):
    cfg['coastal'] = cfg.get('coastal', False)
    mode = cfg.get('mode', 'walk')
    span = (4300, 2500) if mode == 'walk' else (None, None)
    RM.set_canvas(1000, 620, 1.0); svg, _, near = RM.render(cfg, slug, slug, {slug: name}, single=True, span=span[0])
    RM.set_canvas(600, 760, 1.55); svg_m, _, _ = RM.render(cfg, slug, slug, {slug: name}, single=True, span=span[1])
    RM.set_canvas(1000, 620, 1.0)
    lim = 1900 if mode == 'walk' else 9000
    picks = [(d, n) for d, n in near if d < lim][:5]
    if mode == 'walk':
        items = ''.join(f'<li><b>{html.escape(html.unescape(n))}</b><span>{walk_min(d)} min</span></li>' for d, n in picks)
        deck = 'Where it sits, and what&rsquo;s an easy walk from the door.'
        lead = 'On foot'
    else:
        items = ''.join(f'<li><b>{html.escape(html.unescape(n))}</b></li>' for d, n in picks)
        deck = 'Where it sits, and what&rsquo;s nearby.'
        lead = 'Nearby'
    walks = f'<div class="wm-times"><p>{lead}</p><ul>{items}</ul></div>' if picks else ''
    css = CSS + '<style>.wm-times{margin:22px 0 0}.wm-times>p{margin:0 0 6px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--brass,#836229)}.wm-times ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr;column-gap:40px}@media(min-width:760px){.wm-times ul{grid-template-columns:1fr 1fr}}.wm-times li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:9px 0;border-top:1px solid rgba(131,98,41,.18);font-size:.98rem;line-height:1.35}.wm-times b{font-weight:400}.wm-times span{color:var(--ash,#6b675c);font-size:.88rem;text-align:right;white-space:nowrap}</style>'
    return (css + f'<section class="section" id="where-it-sits" style="padding-top:0; scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Where it sits</span>'
            f'<h2 class="display-l">The neighborhood</h2><p class="deck" style="margin-top:14px;">{deck}</p></div><div class="wm-card">{svg}{svg_m}{walks}</div>'
            f'<p class="body-2" style="margin-top:10px; font-size:.8rem; color:var(--ash);">Illustrated map, not to scale. Walking times are approximate.</p></div></section> ')

def strip_old(s):
    i = s.find('id="where-it-sits"')
    if i < 0: return s
    a = s.rfind('<style>.wm-card', 0, i); b = s.find('</section>', i) + 10
    return s[:a] + s[b:].lstrip()

def insert(page, sec):
    s = strip_old(page.read_text())
    m = re.search(r'<div class="photos" style="margin-top:44px;">.*?</div> </div> </section>', s, re.S)
    if not m: return False
    end = m.end()
    v = re.match(r'\s*<section class="section" style="padding-top:0;"> <div class="container"> <style>\.swk-vids.*?</section>', s[end:], re.S)
    if v: end += v.end()
    page.write_text(s[:end] + '  ' + sec + s[end:].lstrip())
    return True

if __name__ == '__main__':
    done, skipped = [], []
    for arg in sys.argv[1:]:
        region, _, only = arg.partition(':')
        cfg = json.load(open(D + f'regions/out-{region}.json'))
        for slug in ([only] if only else list(cfg['hotels'])):
            page = __import__('pathlib').Path(R + f'hotels/{slug}.html')
            if not page.exists(): skipped.append(slug); continue
            name = names_for(cfg, slug)
            (done if insert(page, section(json.loads(json.dumps(cfg)), slug, name)) else skipped).append(slug)
    print('maps added:', done); print('skipped:', skipped)
