"""Lead with Keith's own photos on the Tuscany guide, borghi, Florence, villas and
comparison pages (Dec 2026). Safe to rerun: pages already swapped are left alone.
Run from the repo root after an Astro rebuild writes the press photos back, then
run tools/build_glance.py.
"""
import re,subprocess,html
N={ # new src: (alt, object-position or None)
 '/images/tuscany/borgo-san-felice-film/fiat-palazzo.jpg':('A red Fiat 500 parked outside a stone palazzo in the borgo at Borgo San Felice','50% 72%'),
 '/images/tuscany/borgo-san-felice-film/villa-loggia.jpg':('A villa with an arched loggia and climbing vines at Borgo San Felice',None),
 '/images/tuscany/borgo-san-felice-film/piazza-pine.jpg':('The piazza at Borgo San Felice, a church facade and an umbrella pine',None),
 '/images/tuscany/borgo-pignano-film/villa-golden-hour.jpg':('Borgo Pignano&rsquo;s ivy-covered stone villa at golden hour, the hills beyond',None),
 '/images/tuscany/borgo-pignano-film/chapel-view.jpg':('The chapel and cypresses seen over the rooftops at Borgo Pignano',None),
 '/images/tuscany/borgo-pignano-film/sunset-hills.jpg':('Sunset over the hills around Volterra, seen from Borgo Pignano',None),
 '/images/tuscany/il-borro-garden-view-film.jpg':('The formal gardens at Il Borro looking out over the borgo and the Valdarno hills',None),
 '/images/tuscany/il-borro-chapel-door-film.jpg':('A small whitewashed chapel with a carved door in the Il Borro village',None),
 '/images/hotels/como-castello-del-nero/clock-tower-lawn.jpg':('The clock tower and lawn tables at COMO Castello del Nero',None),
 '/images/hotels/castello-di-casole/chapel-lawn.jpg':('The stone chapel and bell tower above the lawn at Belmond Castello di Casole','50% 40%'),
 '/video/four-seasons-firenze-hero-poster.jpg':('A canopy bed in a suite at Four Seasons Hotel Firenze','50% 55%'),
 '/images/florence/collegio-olive-grove-view.jpg':('Olive groves and Fiesole villas seen between the wings of Collegio alla Querce',None),
 '/images/florence/collegio-facade-golden-hour.jpg':('The shuttered facade of Collegio alla Querce in evening light',None),
 '/images/hotels/villa-san-michele/loggia-florence-view.jpg':('Florence and the Arno valley through an arch of the loggia at Belmond Villa San Michele',None),
 '/images/hotels/villa-san-michele/lawn-duomo-view.jpg':('The lawn terrace at Belmond Villa San Michele, with the Duomo and Florence below',None),
}
SF,SF2,SF3='/images/tuscany/borgo-san-felice-film/fiat-palazzo.jpg','/images/tuscany/borgo-san-felice-film/villa-loggia.jpg','/images/tuscany/borgo-san-felice-film/piazza-pine.jpg'
BP,BP2,BP3='/images/tuscany/borgo-pignano-film/villa-golden-hour.jpg','/images/tuscany/borgo-pignano-film/chapel-view.jpg','/images/tuscany/borgo-pignano-film/sunset-hills.jpg'
IB,IB2='/images/tuscany/il-borro-garden-view-film.jpg','/images/tuscany/il-borro-chapel-door-film.jpg'
FS='/video/four-seasons-firenze-hero-poster.jpg'
CQ,CQ2='/images/florence/collegio-olive-grove-view.jpg','/images/florence/collegio-facade-golden-hour.jpg'
VS,VS2='/images/hotels/villa-san-michele/loggia-florence-view.jpg','/images/hotels/villa-san-michele/lawn-duomo-view.jpg'
M={ # old: candidates
 '/images/tuscany/borgo-san-felice-chapel-pines.jpg':[SF,SF2,SF3],
 '/images/tuscany/borgo-san-felice-vineyard-aerial.jpg':[SF2,SF,SF3],
 '/images/tuscany/borgo-pignano-pool.jpg':[BP,BP2,BP3],
 '/images/tuscany/borgo-pignano-pool-wide.jpg':[BP,BP3],
 '/images/tuscany/borgo-pignano-aerial.jpg':[BP2,BP3],
 '/images/tuscany/il-borro-borgo-aerial.jpg':[IB,IB2],
 '/images/tuscany/il-borro-village-lane.jpg':[IB,IB2],
 '/images/tuscany/il-borro-borgo-golden-hour.jpg':[IB,IB2],
 '/images/destinations/como-castello.jpg':['/images/hotels/como-castello-del-nero/clock-tower-lawn.jpg'],
 '/images/destinations/castello-di-casole.jpg':['/images/hotels/castello-di-casole/chapel-lawn.jpg'],
 '/images/destinations/fs-florence.jpg':[VS],
 '/images/hotels/fs-firenze-courtyard.jpg':[FS],
 '/images/hotels/fs-firenze-garden.jpg':[FS],
 '/images/florence/collegio-gardens.jpg':[CQ,CQ2],
 '/images/destinations/villa-san-michele.jpg':[VS2,VS],
}
EXTRA={'borgo-pignano-vs-il-borro.html':{'/images/tuscany/borgo-pignano-terrace.jpg':[BP]}}
REPEAT={'tuscany-borghi.html'}  # pages that show the same lead photo twice on purpose
PAGES=['tuscany.html','tuscany-borghi.html','florence.html','guides/florence.html','borgo-pignano-villas-tuscany.html','borgo-san-felice-vs-borgo-pignano.html','four-seasons-firenze-vs-villa-san-michele.html','collegio-alla-querce-vs-villa-san-michele.html','borgo-pignano-vs-il-borro.html','four-seasons-firenze-vs-collegio-alla-querce.html','borgo-san-felice-vs-il-borro.html']
def dims(p):
    o=subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight',p.lstrip('/')],capture_output=True,text=True).stdout
    return re.findall(r'pixel\w+: (\d+)',o)
for pg in PAGES:
    s=open(pg).read()
    parts=re.split(r'(<!--glance-->.*?<!--/glance-->)',s,flags=re.S)
    outside=''.join(p for p in parts if not p.startswith('<!--glance-->'))
    m=dict(M); m.update(EXTRA.get(pg,{}))
    chosen={}; log=[]
    # first-only rule for FS: only the first FS press photo on a page becomes the poster
    def pick(old):
        if old in chosen: return chosen[old] if pg in REPEAT else None
        for c in m[old]:
            if c not in outside and c not in chosen.values():
                chosen[old]=c; return c
        chosen[old]=None; return None
    def fix(tag):
        t=tag.group(0); src=re.search(r'src="([^"]+)"',t)
        if not src or src.group(1) not in m: return t
        new=pick(src.group(1))
        if not new: return t
        alt,pos=N[new]; w,h=dims(new)
        t=t.replace(src.group(0),f'src="{new}"')
        if re.search(r'alt="[^"]+"',t): t=re.sub(r'alt="[^"]*"',f'alt="{alt}"',t)
        t=re.sub(r'width="\d+"',f'width="{w}"',t); t=re.sub(r'height="\d+"',f'height="{h}"',t)
        if pos and 'object-position' not in t:
            if 'style="' in t: t=t.replace('style="',f'style="object-position:{pos}; ',1)
            else: t=t.replace('<img ',f'<img style="object-position:{pos};" ',1)
        log.append(f'   {src.group(1)} -> {new}')
        return t
    for i,p in enumerate(parts):
        if p.startswith('<!--glance-->'): continue
        p=re.sub(r'<img[^>]*>',fix,p)
        # head/meta/JSON-LD/preload absolute or root URLs
        for old,new in chosen.items():
            if new:
                p=p.replace(f'"img": "{old}"',f'"img": "{new}"')  # map pin thumbnails
                p=p.replace('https://suiteswithkeith.com'+old,'https://suiteswithkeith.com'+new)
                p=re.sub(r'(<link rel="preload" as="image" href=")'+re.escape(old)+'"',r'\1'+new+'"',p)
        parts[i]=p
    open(pg,'w').write(''.join(parts))
    print(pg); print('\n'.join(log))
    left=[o for o in m if o in ''.join(x for x in parts if not x.startswith('<!--glance-->'))]
    if left: print('   STILL PRESENT:',left)
