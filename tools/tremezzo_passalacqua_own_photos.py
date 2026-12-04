import re,glob,sys,json
T='/images/lake-como/grand-hotel-tremezzo/'; P='/images/proposals/lake-como/passalacqua/'; N='/images/tennis/'
NEW={T+'facade-wide.jpg':("The facade of Grand Hotel Tremezzo above its lakefront terrace of orange and white umbrellas",1600,1229),
T+'facade-from-pool.jpg':("The facade and lakefront terrace of Grand Hotel Tremezzo, seen from the floating pool",1203,1600),
T+'floating-pool-film.jpg':("The floating pool at Grand Hotel Tremezzo, looking across Lake Como",1220,1600),
T+'speedboat-film.jpg':("A vintage wooden speedboat at the Grand Hotel Tremezzo dock, the mountains of Lake Como behind",1600,1225),
T+'clay-court-film.jpg':("The clay tennis court in the gardens of Grand Hotel Tremezzo, the mountains behind",1222,1600),
P+'garden-car-film.jpg':("A vintage orange beach car on the terrace steps in the gardens of Passalacqua, the lake beyond",1600,1240),
P+'pool-garden-film.jpg':("The garden pool at Passalacqua under the cedars, with white fringed umbrellas",1600,1203),
P+'pool-film.jpg':("The pool at Passalacqua with fringed umbrellas and the mountains behind",1232,1600),
P+'tennis-court.jpg':("The clay tennis court at Passalacqua above Lake Como and Moltrasio",1236,1600),
N+'passalacqua-court-film.jpg':("The clay tennis court at Passalacqua",1279,1600)}
CAND={T+'garden-pool.jpg':[T+'facade-wide.jpg',T+'facade-from-pool.jpg',T+'floating-pool-film.jpg',T+'speedboat-film.jpg'],
T+'facade-night.jpg':[T+'facade-from-pool.jpg',T+'facade-wide.jpg'],
T+'floating-pool.jpg':[T+'floating-pool-film.jpg',T+'facade-from-pool.jpg',T+'facade-wide.jpg'],
T+'boat-dock.jpg':[T+'speedboat-film.jpg'],
T+'clay-court.jpg':[T+'clay-court-film.jpg'],
P+'garden-lake.jpg':[P+'garden-car-film.jpg',P+'pool-garden-film.jpg'],
P+'garden.jpg':[P+'pool-garden-film.jpg',P+'garden-car-film.jpg',P+'tennis-court.jpg'],
P+'pool-aerial.jpg':[P+'pool-film.jpg',P+'pool-garden-film.jpg',P+'tennis-court.jpg'],
P+'pool.jpg':[P+'pool-film.jpg',P+'pool-garden-film.jpg',P+'tennis-court.jpg',N+'passalacqua-court-film.jpg'],
N+'passalacqua.jpg':[N+'passalacqua-court-film.jpg']}
OVR={'lake-como-edition-vs-passalacqua':{P+'pool.jpg':P+'tennis-court.jpg',P+'garden.jpg':P+'pool-garden-film.jpg'},'grand-hotel-tremezzo-vs-villa-d-este':{T+'floating-pool.jpg':T+'facade-wide.jpg',T+'garden-pool.jpg':T+'floating-pool-film.jpg',T+'facade-night.jpg':T+'facade-from-pool.jpg'}}
ORDER=[T+'floating-pool.jpg',T+'boat-dock.jpg',T+'clay-court.jpg',T+'garden-pool.jpg',T+'facade-night.jpg',P+'garden-lake.jpg',N+'passalacqua.jpg',P+'pool-aerial.jpg',P+'pool.jpg',P+'garden.jpg']
def norm(s): return s
def page_map(s,slug):
    # paths may appear without leading slash (sample proposal) -> compare on tail
    used={n for n in NEW if n[1:] in s}
    m=dict(OVR.get(slug,{})); used|=set(m.values()); flags=[]
    for o in ORDER:
        if o[1:] not in s or o in m: continue
        for c in CAND[o]:
            if c not in used: m[o]=c; used.add(c); break
        else: flags.append(o)
    return m,flags
def apply(s,m):
    olds=sorted(m,key=len,reverse=True)
    rx=re.compile('|'.join(re.escape(o[1:]) for o in olds))
    out=[];pos=0
    for mt in list(rx.finditer(s)):
        o='/'+mt.group(0); n=m[o]; alt,w,h=NEW[n]
        a=s.rfind('<',pos,mt.start()); 
        if a!=-1 and s[a:a+4]=='<img' and '>' not in s[a:mt.start()]:
            b=s.find('>',mt.end()); tag=s[a:b+1]
            tag=tag.replace(mt.group(0),n[1:])
            def altsub(x):
                old=x.group(1)
                if old.strip()=='' or re.fullmatch(r'(Grand Hotel Tremezzo|Passalacqua)(, Lake Como)?',old): return x.group(0)
                return 'alt="%s"'%alt
            tag=re.sub(r'alt="([^"]*)"',altsub,tag,1)
            tag=re.sub(r'(\swidth=")\d+(")',r'\g<1>%d\2'%w,tag,1); tag=re.sub(r'(\sheight=")\d+(")',r'\g<1>%d\2'%h,tag,1)
            out.append(s[pos:a]); out.append(tag); pos=b+1
        else:
            out.append(s[pos:mt.start()]); out.append(n[1:]); pos=mt.end()
            # JSON-style neighbours
            nxt=s[pos:pos+500]; cut=nxt.find('/images/'); nxt2=nxt if cut==-1 else nxt[:cut]
            r=nxt2
            r=re.sub(r'("alt":\s*")((?:[^"\\]|\\.)+)(")',lambda x:x.group(1)+alt+x.group(3),r,1)
            r=re.sub(r'("w":\s*)\d+',r'\g<1>%d'%w,r,1); r=re.sub(r'("h":\s*)\d+',r'\g<1>%d'%h,r,1)
            if r!=nxt2: out.append(r); pos+=len(nxt2)
    out.append(s[pos:]); return ''.join(out)
if __name__=='__main__':
    dry='--dry' in sys.argv
    maps={}
    for f in sorted(glob.glob('*.html')+glob.glob('hotels/*.html')):
        s=open(f).read(); slug=f.split('/')[-1][:-5]
        m,flags=page_map(s,slug)
        if not m and not flags: continue
        maps[slug]=m
        print(f, {k.split('/')[-1]:v.split('/')[-1] for k,v in m.items()}, 'FLAG' if flags else '', [x.split('/')[-1] for x in flags])
        if not dry and m: open(f,'w').write(apply(s,m))
    json.dump(maps,open('/private/tmp/claude-501/s/105256281100/scratchpad/tools/maps.json','w'),indent=1)
