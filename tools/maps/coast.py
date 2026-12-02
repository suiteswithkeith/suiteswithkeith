"""Clip GSHHS full-resolution shorelines (from basemap-data-hires) into region configs as cfg['coast']."""
import json, sys, numpy as np
from shapely.geometry import Polygon, box, MultiPolygon, GeometryCollection
D = '/tmp/claude-0/s/bm/mpl_toolkits/basemap_data/'
M = '/tmp/claude-0/-home-user-suiteswithkeith/9d44f747-8791-5d8b-9b66-f988e3f1b0ac/scratchpad/maps/'
meta = [l.split() for l in open(D + 'gshhsmeta_f.dat')]
raw = open(D + 'gshhs_f.dat', 'rb')

def bbox_of(cfg):
    pts = [(h['lat'], h['lng']) for h in cfg['hotels'].values()] + [(m['lat'], m['lng']) for m in cfg.get('landmarks', [])]
    la = [p[0] for p in pts]; lo = [p[1] for p in pts]
    pad_la = max(0.04, (max(la)-min(la))*0.6); pad_lo = max(0.06, (max(lo)-min(lo))*0.6)
    return (min(lo)-pad_lo, min(la)-pad_la, max(lo)+pad_lo, max(la)+pad_la)

def parts(g):
    if g.is_empty: return []
    if isinstance(g, Polygon): return [g]
    if isinstance(g, (MultiPolygon, GeometryCollection)): return [p for x in g.geoms for p in parts(x)]
    return []

def extract(bb):
    B = box(*bb); land, lake = [], []
    tol = (bb[2]-bb[0])/3000
    for l in meta:
        lev, npts, s, n, off, nb = int(l[0]), int(l[2]), float(l[3]), float(l[4]), int(l[5]), int(l[6])
        if n < bb[1] or s > bb[3]: continue
        raw.seek(off); a = np.frombuffer(raw.read(nb), dtype='<f4').reshape(-1, 2)
        lo = a[:, 0]; lo = np.where(lo > 180, lo-360, lo)
        if lo.max() < bb[0] or lo.min() > bb[2]: continue
        if len(a) < 4: continue
        try:
            P = Polygon(np.column_stack([lo, a[:, 1]])).buffer(0)
            g = P.intersection(B)
        except Exception as e:
            print('skip', e); continue
        for p in parts(g):
            p = p.simplify(tol)
            if p.is_empty or p.area < (tol*tol*4): continue
            ring = [(round(y, 5), round(x, 5)) for x, y in np.asarray(p.exterior.coords)]
            (land if lev in (1, 3) else lake).append(ring)
    return land, lake

if __name__ == '__main__':
    for name in sys.argv[1:]:
        p = M + f'out-{name}.json'; cfg = json.load(open(p))
        bb = bbox_of(cfg); land, lake = extract(bb)
        cfg['coast'] = {'land': land, 'lake': lake}
        json.dump(cfg, open(p, 'w'), indent=1, ensure_ascii=False)
        print(name, 'land', len(land), sum(len(r) for r in land), 'lake', len(lake), sum(len(r) for r in lake))
