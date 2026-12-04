"""Insert 'Where they sit' illustrated maps into comparison pages.
usage: python3 insert.py out-london.json [out-rome.json ...]   (or: all)"""
import json, sys, re, os, html, glob
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import render as RM
from render import render, travel
COASTAL = {'amalfi','santorini','mykonos','paros','athens','crete','kea','cyclades'}
R = os.path.abspath(os.path.join(D, '..', '..')) + '/'
PAGES = json.load(open(D + 'vs-pages.json'))
d = json.load(open(R + 'phase1/src/data/hotels.json')); L = d if isinstance(d, list) else d['hotels']; HJ = {h['slug']: h for h in L}
CSS = ('<style>.wm-card{background:#FBF8F1;border:1px solid rgba(131,98,41,.25);padding:clamp(8px,1.6vw,14px);box-shadow:0 18px 40px -30px rgba(40,30,10,.45)}'
       '.wm-svg{display:block;width:100%;height:auto}.wm-svg text{font-family:var(--body,Georgia,serif)}.wm-svg .wm-disp{font-family:var(--display,Georgia,serif)}.wm-svg .wm-num{font-family:var(--body,Georgia,serif)}'
       '.wm-legend{display:grid;gap:12px 28px;grid-template-columns:1fr;margin-top:18px}@media(min-width:760px){.wm-legend{grid-template-columns:1fr 1fr}}'
       '.wm-legend p{margin:0;line-height:1.55;font-size:.96rem}.wm-n{display:inline-flex;width:24px;height:24px;border-radius:50%;background:#2E3A4A;color:#FBF8F1;font-size:12px;align-items:center;justify-content:center;margin-right:8px;vertical-align:1px}'
       '.wm-near{display:block;color:var(--ash,#6b675c);font-size:.88rem;margin-top:2px;padding-left:32px}'
       '.wm-walk{margin-top:18px;padding:11px 16px;border:1px solid var(--brass,#BE975A);display:inline-block;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--brass,#836229)}'
       '.wm-port{display:none}@media(max-width:640px){.wm-card{margin:0 -8px}.wm-land{display:none}.wm-port{display:block}}</style>')

def strip(t): return re.sub(r'<[^>]+>', '', html.unescape(t or '')).strip()

def names_for(cfg, slug):
    return cfg['hotels'][slug].get('label') or strip(HJ.get(slug, {}).get('name', slug))

def where(slug):
    h = HJ.get(slug)
    if not h: return ''
    r = strip(h.get('region_html', ''))
    if 'Destination Guide' in r: return ''
    return re.sub(r',\s*(London|Italy|California|Greece)$', '', r).replace(', Rome', '').strip()

def section(cfg, k, a, b):
    hz = cfg['hotels']
    if a not in hz or b not in hz: return None
    names = {s: hz[s].get('label') or strip(HJ.get(s, {}).get('name', s)) for s in (a, b)}
    cfg['coastal'] = cfg.get('region','').lower() in COASTAL or cfg.get('coastal', False)
    RM.set_canvas(1000, 620, 1.0); svg, dist, near = render(cfg, a, b, names)
    RM.set_canvas(600, 760, 1.55); svg_m, _, _ = render(cfg, a, b, names)
    RM.set_canvas(1000, 620, 1.0)
    svg = svg + svg_m
    mode = cfg.get('mode', 'walk')
    G = {'hotel-cipriani-venice','airelles-palladio-venice'}
    boat = cfg.get('region') == 'venice' and ((a in G) != (b in G))
    walk = travel(dist, mode, html.escape(names[a]), html.escape(names[b]), boat)
    cross = k in (cfg.get('cross_region_pages') or {})
    if cross: walk = f'{html.escape(names[a])} and {html.escape(names[b])} &middot; on different coasts, so plan a ferry, flight or transfer between them'
    m = re.search(r'about (\d+) minutes (on foot|by car)', walk)
    if cross: h2 = 'Where each one sits'
    elif boat: h2 = 'Across the water from each other'
    elif m and m.group(2) == 'on foot':
        n = int(m.group(1)); h2 = f'Neighbors, {n} minutes apart' if n <= 10 else f'{n} minutes apart on foot'
    elif m: h2 = f'About {m.group(1)} minutes apart by car'
    else: h2 = 'Where each one sits'
    deck = 'Here&rsquo;s where each one sits, and what&rsquo;s an easy walk away.' if mode == 'walk' and not boat else 'Here&rsquo;s where each one sits, and what&rsquo;s nearby.'
    leg = ''
    for n, s in enumerate((a, b), 1):
        w = where(s); nr = near.get(s) or []
        leg += (f'<p><span class="wm-n">{n}</span><b>{html.escape(names[s])}</b>' + (f' &middot; {w}' if w else '') +
                (f'<span class="wm-near">Near: {", ".join(html.escape(x) for x in nr)}</span>' if nr else '') + '</p>')
    return (CSS + f'<section class="section" id="where-map" style="padding-top:0; scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Where they sit</span>'
            f'<h2 class="display-l">{h2}</h2><p class="deck" style="margin-top:14px;">{deck}</p></div><div class="wm-card">{svg}<div class="wm-legend">{leg}</div>'
            f'<p class="wm-walk">{walk}</p></div><p class="body-2" style="margin-top:10px; font-size:.8rem; color:var(--ash);">Illustrated map, not to scale.</p></div></section> ')

def strip_old(s):
    i = s.find('id="where-map"')
    if i < 0: return s
    a = s.rfind('<style>.wm-card', 0, i); b = s.find('</section>', i) + 10
    return s[:a] + s[b:].lstrip()

def run(cfgfiles):
    done, skipped = [], []
    for cf in cfgfiles:
        cfg = json.load(open(cf))
        for k, hs in PAGES.items():
            if len(hs) < 2 or not (hs[0] in cfg['hotels'] and hs[1] in cfg['hotels']): continue
            p = R + k + '.html'
            s = strip_old(open(p).read())
            sec = section(cfg, k, hs[0], hs[1])
            anchor = '<section class="section band on-shadow">'
            if not sec or s.count(anchor) < 1: skipped.append(k); continue
            i = s.find(anchor); s = s[:i] + sec + s[i:]
            open(p, 'w').write(s); done.append(k)
    return done, skipped

if __name__ == '__main__':
    files = sys.argv[1:]
    if files == ['all']: files = sorted(glob.glob(D + 'out-*.json'))
    else: files = [f if f.startswith('/') else D + f for f in files]
    done, skipped = run(files)
    print('maps added:', len(done)); print('skipped:', skipped)
