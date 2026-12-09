"""Render a hand-sketched comparison map (SVG) for two hotels from a region config."""
import json, math, html, os, re
NE = '/tmp/claude-0/s/ne/'
W, H = 1000, 620
FS = 1.0
def set_canvas(w, h, fs):
    global W, H, FS
    W, H, FS = w, h, fs
INK = '#4a4436'; BRASS = '#836229'; PAPER = '#FBF8F1'
_ne = {}

def ne(name):
    if name not in _ne:
        p = NE + name + '.geojson'
        _ne[name] = json.load(open(p)) if os.path.exists(p) else {'features': []}
    return _ne[name]

def hav(a, b):
    R = 6371000; p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp = p2 - p1; dl = math.radians(b[1] - a[1])
    x = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(x))

class Proj:
    def __init__(self, pts, mode, min_span):
        lat0 = sum(p[0] for p in pts)/len(pts)
        self.k = math.cos(math.radians(lat0))
        xs = [p[1]*self.k for p in pts]; ys = [p[0] for p in pts]
        cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
        # spans in degrees-lat units; meters per deg lat ~111320
        span_x = max(max(xs)-min(xs), 1e-9); span_y = max(max(ys)-min(ys), 1e-9)
        ms = min_span/111320
        span_x = max(span_x*1.9, ms); span_y = max(span_y*1.9, ms*H/W)
        if span_x/span_y < W/H: span_x = span_y*W/H
        else: span_y = span_x*H/W
        self.x0, self.x1 = cx-span_x/2, cx+span_x/2
        self.y0, self.y1 = cy-span_y/2, cy+span_y/2
        self.mpp = span_x*111320/W   # meters per pixel
    def __call__(self, lat, lng):
        x = (lng*self.k - self.x0)/(self.x1-self.x0)*W
        y = (self.y1 - lat)/(self.y1-self.y0)*H
        return x, y
    def inside(self, lat, lng, m=0):
        x, y = self(lat, lng); return -m <= x <= W+m and -m <= y <= H+m
    def bbox(self):
        return (self.x0/self.k, self.y0, self.x1/self.k, self.y1)

def path(pts, P, close=False):
    s = ' '.join(('M' if i == 0 else 'L')+'%.1f %.1f' % P(a, b) for i, (a, b) in enumerate(pts))
    return s + (' Z' if close else '')

def smooth(pts, P):
    xy = [P(a, b) for a, b in pts]
    if len(xy) < 3: return 'M%.1f %.1f L%.1f %.1f' % (*xy[0], *xy[-1])
    d = 'M%.1f %.1f' % xy[0]
    for i in range(1, len(xy)-1):
        mx, my = (xy[i][0]+xy[i+1][0])/2, (xy[i][1]+xy[i+1][1])/2
        d += ' Q%.1f %.1f %.1f %.1f' % (xy[i][0], xy[i][1], mx, my)
    d += ' L%.1f %.1f' % xy[-1]
    return d

def ne_polys(name, bb):
    out = []
    for f in ne(name)['features']:
        g = f.get('geometry')
        if not g: continue
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']] if g['type'] == 'Polygon' else []
        for poly in polys:
            ring = poly[0]
            lo = [p[0] for p in ring]; la = [p[1] for p in ring]
            if max(lo) < bb[0]-0.5 or min(lo) > bb[2]+0.5 or max(la) < bb[1]-0.5 or min(la) > bb[3]+0.5: continue
            out.append([(p[1], p[0]) for p in ring])
    return out


def chaikin(ring, n=2):
    pts = ring[:-1] if ring[0] == ring[-1] else ring
    for _ in range(n):
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i+1) % len(pts)]
            out += [(a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75)]
        pts = out
    return pts

def clip_roads(roads, coast):
    try:
        from shapely.geometry import Polygon, LineString
        from shapely.ops import unary_union
    except Exception:
        return roads
    land = unary_union([Polygon([(b, a) for a, b in r]).buffer(0) for r in coast.get('land', []) if len(r) > 3])
    lakes = [Polygon([(b, a) for a, b in r]).buffer(0) for r in coast.get('lake', []) if len(r) > 3]
    if lakes: land = land.difference(unary_union(lakes))
    land = land.buffer(0.0006)
    out = []
    for r in roads:
        if r.get('kind') == 'ferry' or len(r['line']) < 2: out.append(r); continue
        g = LineString([(b, a) for a, b in r['line']]).intersection(land)
        geoms = getattr(g, 'geoms', [g])
        first = True
        for x in geoms:
            if x.geom_type != 'LineString' or x.length < 0.002: continue
            q = dict(r); q['line'] = [(y, xx) for xx, y in x.coords]; q['label'] = r.get('label') and first; first = False
            out.append(q)
    return out


def snap_to_land(lat, lng, coast):
    try:
        from shapely.geometry import Polygon, Point
        from shapely.ops import unary_union, nearest_points
    except Exception:
        return lat, lng
    land = unary_union([Polygon([(b, a) for a, b in r]).buffer(0) for r in coast.get('land', []) if len(r) > 3])
    lakes = [Polygon([(b, a) for a, b in r]).buffer(0) for r in coast.get('lake', []) if len(r) > 3]
    if lakes: land = land.difference(unary_union(lakes))
    pt = Point(lng, lat)
    if land.is_empty or land.contains(pt): return lat, lng
    inner = land.buffer(-0.00025)
    tgt = inner if not inner.is_empty else land
    q = nearest_points(tgt, pt)[0]
    if q.distance(pt) > 0.004: return lat, lng
    return q.y, q.x

def esc(t): return html.escape(html.unescape(t), quote=True)

# ---- icons (drawn around 0,0, ~28px) ----
S = f'stroke="{INK}" stroke-width="1.3" fill="#F3E6D4" stroke-linejoin="round"'
ICON = {
 'church': f'<path d="M-8 12v-12l8-8 8 8v12z" {S}/><path d="M0-8v-9M-4-14h8" stroke="{INK}" stroke-width="1.4"/><path d="M-2 12v-6h4v6" {S}/>',
 'dome': f'<path d="M-11 12v-6h22v6z" {S}/><path d="M-8 6a8 8 0 0 1 16 0z" {S}/><path d="M0-2v-6" stroke="{INK}" stroke-width="1.4"/>',
 'column': f'<path d="M-2-14h4v24h-4z" {S}/><path d="M-6 10h12v3h-12z" {S}/><circle cx="0" cy="-16" r="2.5" {S}/>',
 'arch': f'<path d="M-12 12v-20h24v20h-7v-9a5 5 0 0 0-10 0v9z" {S}/>',
 'tower': f'<path d="M-5 13v-22h10v22z" {S}/><path d="M-5-9l5-7 5 7" {S}/><circle cx="0" cy="-3" r="2.4" fill="none" stroke="{INK}"/>',
 'wheel': f'<circle r="12" fill="none" stroke="{INK}" stroke-width="1.4"/><path d="M-12 0h24M0-12v24M-8.5-8.5l17 17M-8.5 8.5l17-17" stroke="{INK}" stroke-width=".7"/><path d="M-5 14l5-14 5 14" fill="none" stroke="{INK}"/>',
 'palace': f'<path d="M-13 11v-12h26v12z" {S}/><path d="M-13-1l13-7 13 7" {S}/><path d="M-9 4h3M-2 4h4M6 4h3" stroke="{INK}"/>',
 'museum': f'<path d="M-12 11h24M-10 9v-10M-4 9v-10M4 9v-10M10 9v-10" stroke="{INK}" stroke-width="1.4"/><path d="M-13-2l13-8 13 8z" {S}/>',
 'theater': f'<path d="M-9-10q9-6 18 0v12q-9 10-18 0z" fill="#C8412E" opacity=".85" stroke="#7a2a1e"/><circle cx="-3" cy="-4" r="1.6" fill="{PAPER}"/><circle cx="3" cy="-4" r="1.6" fill="{PAPER}"/><path d="M-3 2q3 3 6 0" stroke="{PAPER}" fill="none"/>',
 'market': f'<path d="M-12 10v-10h24v10z" {S}/><path d="M-13 0l13-9 13 9" {S}/><path d="M-6 10v-6h4v6M2 10v-6h4v6" stroke="{INK}" fill="none"/>',
 'fountain': f'<ellipse cx="0" cy="8" rx="12" ry="4" {S}/><path d="M0 8v-10" stroke="{INK}" stroke-width="1.5"/><path d="M-6-4q6-8 12 0" fill="none" stroke="#6f93a6" stroke-width="1.4"/>',
 'steps': f'<path d="M-12 12h24v-4h-4v-4h-4v-4h-4v-4h-4v-4h-8z" {S}/>',
 'shop': f'<path d="M-9-4h18l-2 16h-14z" {S}/><path d="M-4-4a4 4 0 0 1 8 0" fill="none" stroke="{INK}" stroke-width="1.3"/>',
 'monument': f'<path d="M-3 12l1-24h4l1 24z" {S}/><path d="M-8 12h16" stroke="{INK}" stroke-width="1.4"/>',
 'bridge': f'<path d="M-14 6h28M-14 6q14-14 28 0" fill="none" stroke="{INK}" stroke-width="1.5"/>',
 'vineyard': f'<g fill="#7A4B6A" stroke="{INK}" stroke-width=".6"><circle cx="-4" cy="-2" r="3"/><circle cx="2" cy="-2" r="3"/><circle cx="-1" cy="3" r="3"/><circle cx="5" cy="3" r="3"/><circle cx="2" cy="8" r="3"/></g><path d="M0-6q2-6 8-6" fill="none" stroke="#5c7044" stroke-width="1.5"/>',
 'beach': f'<path d="M-12 10q12-6 24 0" fill="#E9D2AE" stroke="{INK}"/><path d="M0 8v-18" stroke="{INK}" stroke-width="1.3"/><path d="M-10-8q10-10 20 0z" fill="#C8412E" opacity=".8" stroke="{INK}"/>',
 'harbor': f'<path d="M-12 4h24l-4 7h-16z" {S}/><path d="M0 4v-16M0-12l8 12h-8" fill="#FBF8F1" stroke="{INK}"/>',
 'windmill': f'<path d="M-6 12l2-14h8l2 14z" {S}/><path d="M0-2l-11-9M0-2l11-9M0-2l-9 11M0-2l9 11" stroke="{INK}" stroke-width="1.3"/>',
 'mountain': f'<path d="M-14 11l9-17 5 8 4-6 10 15z" fill="#E7E0D2" stroke="{INK}"/><path d="M-8-1l3-5 3 4" fill="#fff" stroke="{INK}" stroke-width=".7"/>',
 'castle': f'<path d="M-11 12v-16h4v4h4v-4h6v4h4v-4h4v16z" {S}/><path d="M-2 12v-6h4v6" stroke="{INK}" fill="none"/>',
 'ruin': f'<path d="M-11 12h22M-8 12v-14M-2 12v-18M4 12v-10M10 12v-14" stroke="{INK}" stroke-width="2"/><path d="M-10-4h8" stroke="{INK}" stroke-width="2"/>',
 'garden': f'<circle cx="-4" cy="-2" r="6" fill="#B9C99A" stroke="#5c7044"/><circle cx="5" cy="0" r="5" fill="#C9D6B0" stroke="#5c7044"/><path d="M-4 4v8M5 5v7" stroke="#5c7044" stroke-width="1.4"/>',
 'village': f'<path d="M-12 12v-8h8v8zM-4 12v-12h9v12zM5 12v-7h8v7z" fill="#FBF8F1" stroke="{INK}"/><path d="M-4 0l4.5-5 4.5 5" fill="none" stroke="{INK}"/>',
 'viewpoint': f'<circle r="9" fill="none" stroke="{INK}" stroke-width="1.3"/><circle r="3" fill="{BRASS}"/><path d="M0-14v5M0 9v5M-14 0h5M9 0h5" stroke="{INK}"/>',
 'eiffel': f'<path d="M-10 13l8-26h4l8 26h-5q-5-9-10 0z" {S}/><path d="M-6 1h12M-3-7h6M0-13v-5" stroke="{INK}" stroke-width="1.2"/>',
 'lighthouse': f'<path d="M-4 12l1-18h6l1 18z" {S}/><path d="M-5-6h10l-2-5h-6z" fill="#C8412E" stroke="{INK}"/>',
}

def icon(name):
    return ICON.get(name, ICON['monument'])

FONT_W = 0.52  # rough average glyph width factor

def text_w(t, size): return len(html.unescape(t))*size*FONT_W

class Labels:
    def __init__(self): self.rects = []
    def free(self, r):
        x0, y0, x1, y1 = r
        if x0 < 6 or y0 < 6 or x1 > W-6 or y1 > H-6: return False
        return all(x1 < a or x0 > c or y1 < b or y0 > d for a, b, c, d in self.rects)
    def add(self, r): self.rects.append(r)

def render(cfg, a, b, names=None, single=False, span=None):
    """single=True: one hotel (a), centred, no route; span = metres across the map."""
    hz = cfg['hotels']
    A, B = hz[a], hz[b]
    if cfg.get('coast') and cfg['coast'].get('land'):
        A = dict(A); B = dict(B)
        A['lat'], A['lng'] = snap_to_land(A['lat'], A['lng'], cfg['coast'])
        B['lat'], B['lng'] = snap_to_land(B['lat'], B['lng'], cfg['coast'])
    pa, pb = (A['lat'], A['lng']), (B['lat'], B['lng'])
    dist = hav(pa, pb)
    mode = cfg.get('mode', 'walk')
    min_span = {'walk': 1500, 'drive': 9000, 'boat': 1800}.get(mode, 1500)
    if mode == 'walk' and dist > 3500: min_span = 3000
    if single: min_span = span or {'walk': 2400, 'drive': 12000, 'boat': 2400}.get(mode, 2400)
    P = Proj(([tuple(cfg['center'])] if cfg.get('center') else [pa]) if single else [pa, pb], mode, min_span)
    bb = P.bbox()
    o = []
    o.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    coast = cfg.get('coast')
    coastal = bool(coast) or cfg.get('coastal', False)
    lands = coast['land'] if coast else (ne_polys('ne_10m_land', bb) + ne_polys('ne_10m_minor_islands', bb) if coastal else [])
    if coastal:
        o.append(f'<rect width="{W}" height="{H}" fill="#AFC9D6" filter="url(#wm-wash)"/>')
        for ring in lands:
            o.append(f'<path d="{path(chaikin(ring) if coast else ring, P, True)}" fill="{PAPER}" stroke="#6f93a6" stroke-width="2" filter="url(#wm-rough)"/>')
    for lake in (coast['lake'] if coast else ne_polys('ne_10m_lakes_europe', bb) + ne_polys('ne_10m_lakes', bb)):
        o.append(f'<path d="{path(chaikin(lake) if coast else lake, P, True)}" fill="#AFC9D6" stroke="#6f93a6" stroke-width="1.6" filter="url(#wm-rough)"/>')
    for w in cfg.get('water', []):
        if coast and (w.get('kind') == 'island' or w.get('name') == 'Giudecca Canal'): continue
        if w.get('kind') in ('polygon_land', 'island'):
            o.append(f'<path d="{path(w["polygon"], P, True)}" fill="{PAPER}" stroke="#6f93a6" stroke-width="1.6" filter="url(#wm-rough)"/>')
        elif w.get('kind') == 'lagoon':
            o.append(f'<path d="{path(w["polygon"], P, True)}" fill="#AFC9D6" stroke="#6f93a6" stroke-width="1.4" filter="url(#wm-rough)"/>')
        elif 'line' in w:
            px = max(5, w.get('width_m', 80)/P.mpp)
            d = smooth(w['line'], P)
            o.append(f'<path d="{d}" stroke="#6f93a6" stroke-width="{px+3:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#wm-rough)"/>')
            o.append(f'<path d="{d}" stroke="#AFC9D6" stroke-width="{px:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        elif 'polygon' in w:
            o.append(f'<path d="{path(w["polygon"], P, True)}" fill="#AFC9D6" stroke="#6f93a6" stroke-width="1.6" filter="url(#wm-rough)"/>')
    for pk in cfg.get('parks', []):
        o.append(f'<path d="{path(pk["polygon"], P, True)}" fill="#C9D6B0" stroke="#8aa070" stroke-width="1.2" filter="url(#wm-rough)" opacity=".9"/>')
    roads = clip_roads(cfg.get('roads', []), coast) if coast and coast.get('land') else cfg.get('roads', [])
    for r in roads:
        if r.get('kind') == 'ferry':
            o.append(f'<path d="{smooth(r["line"], P)}" stroke="#46697c" stroke-width="1.6" fill="none" stroke-dasharray="6 6"/>'); continue
        wpx = 11 if r.get('major') else 6
        if mode == 'drive': wpx = 6 if r.get('major') else 3.5
        d = smooth(r['line'], P)
        o.append(f'<path d="{d}" stroke="#d9c9a4" stroke-width="{wpx}" fill="none" stroke-linecap="round" filter="url(#wm-rough)"/>')
        if r.get('major'):
            o.append(f'<path d="{d}" stroke="#8a7a5a" stroke-width=".9" fill="none" stroke-dasharray="2 6"/>')
    L = Labels()
    # hotel pins (reserve space first)
    pins = []
    for n, (slug, h) in enumerate([(a, A)] if single else [(a, A), (b, B)], 1):
        x, y = P(h['lat'], h['lng']); pins.append((n, x, y, (names or {}).get(slug, h.get('label', slug))))
        L.add((x-24*FS, y-24*FS, x+24*FS, y+24*FS))
    # hotel labels
    hl = []
    for n, x, y, name in pins:
        size = round(24*FS); tw = text_w(name, size)
        other = pins[0] if single else (pins[1] if n == 1 else pins[0])
        g = 30*FS
        cands = [(x-tw/2, y+g, x+tw/2, y+g+size), (x-tw/2, y-g-size, x+tw/2, y-g),
                 (x+g, y-size/2, x+g+tw, y+size/2), (x-g-tw, y-size/2, x-g, y+size/2)]
        if other[2] > y: cands = [cands[1], cands[0], cands[2], cands[3]]
        cands = [c for c in cands if c[0] > 8 and c[2] < W-8 and c[1] > 8 and c[3] < H-8] or cands
        r = next((c for c in cands if L.free(c)), cands[0])
        tw2 = tw*1.12
        cxm = min(max((r[0]+r[2])/2, tw2/2+10), W-tw2/2-10)
        r = (cxm-tw/2, r[1], cxm+tw/2, r[3])
        L.add((r[0]-4, r[1]-4, r[2]+4, r[3]+4)); hl.append((n, r, name, size))
    # route
    (_, x1, y1, _), (_, x2, y2, _) = (pins[0], pins[0]) if single else pins
    mx, my = (x1+x2)/2, (y1+y2)/2
    dx, dy = x2-x1, y2-y1; ln = math.hypot(dx, dy) or 1
    cx, cy = mx - dy/ln*min(40, ln*.12), my + dx/ln*min(40, ln*.12)
    route = f'M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}'
    # landmarks
    lm = sorted([m for m in cfg.get('landmarks', []) if P.inside(m['lat'], m['lng'], -20)], key=(lambda m: hav(pa, (m['lat'], m['lng']))) if single else (lambda m: m.get('importance', 2)))
    near = {a: []} if single else {a: [], b: []}
    lo = []
    for m in lm[:int(16/FS)]:
        x, y = P(m['lat'], m['lng'])
        ir = (x-15*FS, y-17*FS, x+15*FS, y+15*FS)
        if not L.free(ir): continue
        size = round(13*FS); tw = text_w(m['name'], size); q = 17*FS
        cands = [(x+q, y-size/2-2, x+q+tw, y+size/2), (x-q-tw, y-size/2-2, x-q, y+size/2), (x-tw/2, y+q+1, x+tw/2, y+q+1+size), (x-tw/2, y-q-3-size, x+tw/2, y-q-3)]
        r = next((c for c in cands if L.free(c)), None)
        if r is None and m.get('importance', 2) > 1: continue
        L.add(ir)
        lo.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({FS})" filter="url(#wm-rough)">{icon(m.get("icon"))}</g>')
        if r:
            L.add(r); lo.append(f'<text x="{r[0]:.1f}" y="{r[3]-2:.1f}" font-size="{size}" fill="{INK}">{esc(m["name"])}</text>')
        for s, p in (((a, pa),) if single else ((a, pa), (b, pb))):
            dd = hav(p, (m['lat'], m['lng']))
            near[s].append((dd, m['name']))
    # park labels (single-hotel maps only, so comparison maps stay as they were)
    pl = []
    if single:
        for pk in cfg.get('parks', []):
            pts = pk['polygon']; la = sum(q[0] for q in pts)/len(pts); ln_ = sum(q[1] for q in pts)/len(pts)
            if not P.inside(la, ln_, -30): continue
            x, y = P(la, ln_); size = round(14*FS); t = pk['name']; tw = text_w(t, size)
            r = (x-tw/2, y-size/2, x+tw/2, y+size/2)
            if L.free(r):
                L.add(r); pl.append(f'<text x="{x:.1f}" y="{y+size/3:.1f}" text-anchor="middle" font-size="{size}" font-style="italic" fill="#4f6a37">{esc(t)}</text>')
    # area labels
    al = []
    for ar in cfg.get('areas', []):
        if not P.inside(ar['lat'], ar['lng'], -10): continue
        x, y = P(ar['lat'], ar['lng']); t = html.unescape(ar['name']).upper(); size = round(13*FS)
        tw = len(t)*size*0.62 + len(t)*4
        r = (x-tw/2, y-size, x+tw/2, y+2)
        if not L.free(r): continue
        L.add(r); al.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{size}" letter-spacing="4" fill="#8a7a5a" opacity=".85">{esc(t)}</text>')
    # water labels
    wl = []
    for w in cfg.get('water', []):
        if w.get('kind') == 'sea_label' and P.inside(w['lat'], w['lng'], -10):
            x, y = P(w['lat'], w['lng']); t = w['name']; size = round(22*FS); tw = text_w(t, size)
            r = (x-tw/2, y-size, x+tw/2, y+4)
            if L.free(r): L.add(r); wl.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{size}" font-style="italic" fill="#46697c">{esc(t)}</text>')
        elif 'line' in w and w.get('kind') == 'river' and w.get('label', True):
            pts = [q for q in w['line'] if P.inside(q[0], q[1], -40)]
            if len(pts) >= 2:
                i = len(pts)//2; p1, p2 = P(*pts[max(0, i-1)]), P(*pts[min(len(pts)-1, i)])
                ang = math.degrees(math.atan2(p2[1]-p1[1], p2[0]-p1[0]))
                if ang > 90: ang -= 180
                if ang < -90: ang += 180
                x, y = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
                size = round((20 if w.get('width_m', 80)/P.mpp > 14 else 14)*FS)
                if L.free((x-60, y-12, x+60, y+12)):
                    L.add((x-60, y-12, x+60, y+12))
                    wl.append(f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle" font-size="{size}" font-style="italic" fill="#46697c" transform="rotate({ang:.1f} {x:.1f} {y:.1f})">{esc(w["name"])}</text>')
    # road labels
    rl = []
    for r in roads:
        if not r.get('label') or r.get('kind') == 'ferry': continue
        pts = [q for q in r['line'] if P.inside(q[0], q[1], -5)]
        if len(pts) < 2: continue
        best = None
        for i in range(len(pts)-1):
            p1, p2 = P(*pts[i]), P(*pts[i+1]); seg = math.hypot(p2[0]-p1[0], p2[1]-p1[1])
            if best is None or seg > best[0]: best = (seg, p1, p2)
        seg, p1, p2 = best
        t = html.unescape(r['name']).upper(); size = round(11*FS); tw = len(t)*size*0.62+len(t)*2.5
        if seg < tw*0.9: continue
        ang = math.degrees(math.atan2(p2[1]-p1[1], p2[0]-p1[0]))
        if ang > 90: ang -= 180
        if ang < -90: ang += 180
        x, y = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
        box = (x-tw/2*abs(math.cos(math.radians(ang)))-6, y-10, x+tw/2*abs(math.cos(math.radians(ang)))+6, y+10)
        if not L.free(box): continue
        L.add(box)
        rl.append(f'<text x="{x:.1f}" y="{y-7:.1f}" text-anchor="middle" font-size="{size}" letter-spacing="2.5" fill="#6b5a3a" transform="rotate({ang:.1f} {x:.1f} {y:.1f})">{esc(t)}</text>')
    o += wl + rl + al + pl + lo
    if not single: o.append(f'<path d="{route}" stroke="{BRASS}" stroke-width="2.4" fill="none" stroke-dasharray="1 9" stroke-linecap="round"/>')
    for n, x, y, name in pins:
        if single:
            o.append(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{30*FS:.0f}" fill="{BRASS}" opacity=".18"/><circle r="{17*FS:.0f}" fill="#2E3A4A" stroke="{PAPER}" stroke-width="3"/><path d="M{-7*FS:.1f} {4*FS:.1f}v{-6*FS:.1f}l{7*FS:.1f} {-6*FS:.1f} {7*FS:.1f} {6*FS:.1f}v{6*FS:.1f}z" fill="{PAPER}"/></g>')
        else:
            o.append(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{21*FS:.0f}" fill="#2E3A4A" stroke="{PAPER}" stroke-width="3"/><text y="{6*FS:.0f}" text-anchor="middle" font-size="{17*FS:.0f}" fill="{PAPER}" font-weight="700" class="wm-num">{n}</text></g>')
    for n, r, name, size in hl:
        o.append(f'<text x="{(r[0]+r[2])/2:.1f}" y="{r[3]-3:.1f}" text-anchor="middle" font-size="{size}" fill="#1f1d19" class="wm-disp" paint-order="stroke" stroke="{PAPER}" stroke-width="5">{esc(name)}</text>')
    # compass
    o.append(f'<g transform="translate({W-48*FS} {H-52*FS}) scale({FS})"><circle r="20" fill="{PAPER}" stroke="#8a7a5a"/><path d="M0 -16 L5 0 L0 16 L-5 0z" fill="{BRASS}"/><text y="-25" text-anchor="middle" font-size="12" fill="{BRASS}">N</text></g>')
    defs = ('<defs><filter id="wm-rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter>'
            '<filter id="wm-wash"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="3" seed="9" result="t"/><feColorMatrix in="t" type="matrix" values="0 0 0 0 .55  0 0 0 0 .72  0 0 0 0 .82  0 0 0 .35 0" result="c"/><feComposite in="c" in2="SourceGraphic" operator="in" result="m"/><feBlend in="SourceGraphic" in2="m" mode="multiply"/></filter></defs>')
    svg = f'<svg class="wm-svg {"wm-port" if H > W else "wm-land"}" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Illustrated map showing {esc(pins[0][3]) if single else esc(pins[0][3]) + ' and ' + esc(pins[1][3])}">{defs}{"".join(o)}</svg>'
    if single:
        return svg, 0, sorted(near[a])
    nearest = {s: [n for d, n in sorted(v) if d < (900 if mode == 'walk' else 6000)][:3] for s, v in near.items()}
    return svg, dist, nearest

def travel(dist, mode, a_name, b_name, venice_boat=False):
    if venice_boat:
        return f'{a_name} to {b_name} &middot; a few minutes by water taxi'
    if mode == 'walk':
        mins = max(2, round(dist*1.3/80))
        if mins <= 35: return f'{a_name} to {b_name} &middot; about {mins} minutes on foot'
        return f'{a_name} to {b_name} &middot; about {max(10, round(dist*1.4/250))} minutes by car'
    mins = max(5, round(dist*1.35/(45000/60)/5)*5)
    return f'{a_name} to {b_name} &middot; about {mins} minutes by car'
