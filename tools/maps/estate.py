"""Illustrated estate maps for hotel review pages (Thyme, Estelle Manor, Daylesford).

Each estate is described in metres from the main building (schematic, drawn from the
property's own layout, not to scale), turned into a region config at
tools/maps/regions/estate-<slug>.json and drawn with the same hand-sketched renderer as
the "Where it sits" maps. The section (#the-estate) goes after #where-it-sits.

    python3 tools/maps/estate.py            # all three
    python3 tools/maps/estate.py thyme-cotswolds
"""
import html, json, math, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import render as RM
from insert import CSS
R = os.path.abspath(os.path.join(D, '..', '..')) + '/'


def ll(lat0, lng0, x, y):
    return round(lat0 + y / 111320, 6), round(lng0 + x / (111320 * math.cos(math.radians(lat0))), 6)


def build(lat0, lng0, pin, places, parks=(), water=(), roads=(), mode='walk'):
    lm = []
    for name, x, y, icon in places:
        la, ln = ll(lat0, lng0, x, y)
        lm.append({'name': name, 'lat': la, 'lng': ln, 'icon': icon, 'importance': 1})
    def poly(pts): return [list(ll(lat0, lng0, x, y)) for x, y in pts]
    return {'region': 'estate', 'mode': mode,
            'hotels': {'pin': {'lat': lat0, 'lng': lng0, 'label': pin}},
            'water': [{'name': n, 'kind': 'river', 'width_m': w, 'line': poly(pts), **({} if lab else {'label': False})} for n, w, pts, lab in water],
            'parks': [{'name': n, 'polygon': poly(pts)} for n, pts in parks],
            'roads': [{'name': n, 'line': poly(pts), 'label': lab, 'major': False} for n, pts, lab in roads],
            'landmarks': lm, 'areas': []}


# x = metres east, y = metres north of the pin
ESTATES = {
    'thyme-cotswolds': dict(
        span=(760, 520), title='The estate, drawn', walk_note='From reception, on foot',
        deck='Thyme is a village within a village: the barns, houses, spa and the pub are all a short walk apart.',
        cfg=build(51.7213, -1.7118, 'Reception', [
            ('Ox Barn', -45, 10, 'village'), ('Tithe Barn', 70, 25, 'church'), ('Cookery school', 120, 5, 'village'),
            ('Garden Rooms', 135, -45, 'garden'), ('Courtyard &amp; The Dairy', 10, 55, 'village'), ('Farmhouse', 70, 150, 'village'),
            ('Pear Tree', 160, 175, 'village'), ('Lodge', -150, 120, 'village'), ('Cedar of Lebanon', -70, 115, 'garden'),
            ('Hollyhock', -215, 150, 'village'), ('Meadow Spa', -160, 30, 'fountain'), ('Pool &amp; Orchid House', -250, 45, 'beach'),
            ('Tennis', -300, 95, 'viewpoint'), ('The Swan', -330, 175, 'village'), ('Old Walls', -370, 25, 'village'),
            ('Orchard', -40, -120, 'garden'), ('Church', 215, 70, 'church')],
            parks=[('Kitchen gardens', [(-120, -60), (60, -60), (60, -170), (-120, -170)])],
            water=[('River Leach', 30, [(380, 260), (330, 120), (360, -20), (330, -200)], True)],
            roads=[('Southrop village', [(-420, 205), (-200, 210), (0, 215), (200, 225), (400, 240)], False)])),
    'estelle-manor-cotswolds': dict(
        span=(820, 640), title='The estate, drawn', walk_note='From the Manor House, on foot',
        deck='The Manor House sits in the middle of 85 acres: the walled garden and stables to the east, the cabins, houses and Eynsham Baths to the west.',
        cfg=build(51.8035, -1.4215, 'The Manor House', [
            ('Walled Garden', 200, 95, 'garden'), ('The Glasshouse', 205, 45, 'garden'), ('The Clubhouse', 105, 80, 'village'),
            ('The Muse', 130, 40, 'shop'), ('Stables', 200, -10, 'village'), ('Redwood Lodge', -70, -95, 'village'),
            ('Padel courts', -115, 45, 'viewpoint'), ('Fallow House', -235, 30, 'village'), ('Bluebell House', -160, 0, 'village'),
            ('Hollyhock', -170, -45, 'village'), ('The Farriers', -230, -60, 'village'), ('Woodland Cabins', -280, -80, 'village'),
            ('Eynsham Baths', -165, -120, 'column'), ('Archery', -150, 180, 'viewpoint'), ('Woodland loop', -70, 285, 'garden')],
            parks=[('Parkland', [(260, 320), (420, 320), (420, 150), (260, 150)]),
                   ('Woodland', [(-380, 240), (-120, 340), (-60, 220), (-300, 150)])],
            roads=[('North Drive', [(0, 340), (0, 120), (0, 40)], True)])),
    'daylesford-cotswolds': dict(
        span=(13500, 10500), title='Around Daylesford', walk_note='From the farm, by car',
        deck='The cottages are spread across Daylesford, Kingham, the farm and Oddington, a few minutes apart by car, with the pubs in between.',
        cfg=build(51.9356, -1.6575, 'Daylesford farm', [
            ('Daylesford village', 900, 250, 'village'), ('The Wild Rabbit, Kingham', 2080, -2490, 'village'),
            ('Kingham station', 1950, -3700, 'monument'), ('The Fox, Lower Oddington', -1950, -220, 'village'),
            ('Bledington', -1000, -3600, 'village'), ('Stow-on-the-Wold', -4400, -620, 'church')],
            roads=[('A436', [(-4400, -620), (-2000, -60), (0, 60), (2500, 500), (5500, 900)], True),
                   ('B4450', [(-4300, -900), (-2600, -2600), (-1000, -3600), (900, -3300), (2080, -2490)], True),
                   ('', [(0, 0), (700, -900), (1400, -1800), (2080, -2490)], False)], mode='drive')),
}


def section(slug):
    e = ESTATES[slug]
    cfg = json.loads(json.dumps(e['cfg']))
    json.dump(cfg, open(D + f'regions/estate-{slug}.json', 'w'), indent=1, ensure_ascii=False)
    cfg['coastal'] = False
    pin = cfg['hotels']['pin']['label']
    RM.set_canvas(1000, 620, 1.0); svg, _, near = RM.render(cfg, 'pin', 'pin', {'pin': pin}, single=True, span=e['span'][0])
    RM.set_canvas(600, 760, 1.55); svg_m, _, _ = RM.render(cfg, 'pin', 'pin', {'pin': pin}, single=True, span=e['span'][1])
    RM.set_canvas(1000, 620, 1.0)
    if cfg['mode'] == 'walk':
        items = ' &middot; '.join(f'<i>{html.escape(html.unescape(n))} <span>{max(1, round(d * 1.3 / 80))} min</span></i>' for d, n in near[:8])
    else:
        items = ' &middot; '.join(f'<i>{html.escape(html.unescape(n))} <span>{max(2, round(d * 1.4 / 700))} min drive</span></i>' for d, n in near[:6])
    css = CSS + '<style>.wm-walks{margin:18px 0 0;line-height:1.7;font-size:.98rem}.wm-walks b{font-weight:400;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--brass,#836229);margin-right:6px}.wm-walks i{font-style:normal;white-space:nowrap}.wm-walks span{color:var(--ash,#6b675c);font-size:.88rem}</style>'
    return (css + f'<section class="section" id="the-estate" style="padding-top:0; scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Getting around</span>'
            f'<h2 class="display-l">{e["title"]}</h2><p class="deck" style="margin-top:14px;">{e["deck"]}</p></div><div class="wm-card">{svg}{svg_m}'
            f'<p class="wm-walks"><b>{e["walk_note"]}:</b> {items}</p></div>'
            '<p class="body-2" style="margin-top:10px; font-size:.8rem; color:var(--ash);">My own illustrated map, not to scale. Times are approximate.</p></div></section> ')


def insert(slug):
    p = R + f'hotels/{slug}.html'
    s = open(p).read()
    i = s.find('id="the-estate"')
    if i >= 0:
        a = s.rfind('<style>.wm-card', 0, i); b = s.find('</section>', i) + 10
        s = s[:a] + s[b:].lstrip()
    j = s.find('id="where-it-sits"'); end = s.find('</section>', j) + 10
    s = s[:end] + ' ' + section(slug) + s[end:]
    open(p, 'w').write(s)
    print('estate map:', slug)


if __name__ == '__main__':
    for slug in (sys.argv[1:] or list(ESTATES)):
        insert(slug)
