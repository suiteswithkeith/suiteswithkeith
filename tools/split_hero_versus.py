import re,sys,json,glob
PK=json.load(open('tools/versus-hero/pagekeys.json'))
picks={}
for g in ['paris','london','greece','wine']:
    try: picks[g]=json.load(open(f'tools/versus-hero/picks_{g}.json'))
    except FileNotFoundError: pass
only=sys.argv[1:]  # groups to apply
done=[];skipped=[]
def tag(p):
    return f'<img src="{p["src"]}" alt="{p["alt"]}" width="{p["w"]}" height="{p["h"]}" fetchpriority="high" style="width:100%; height:100%; object-fit:cover; display:block; object-position:{p["pos"]};">'
for f,v in PK.items():
    g=v['group']; g2='wine' if g=='tuscany' else g
    if g not in only: continue
    pk=picks.get(g2,{})
    ps=[pk.get(n) for n in v['names']]
    if len(ps)!=2 or None in ps or any(p.get('skip') for p in ps): skipped.append((f,v['names'])); continue
    L=ps[0].get('left',ps[0]); R=ps[1]
    if L['src']==R['src']: skipped.append((f,'same photo')); continue
    h=open(f).read()
    i=h.find('<header class="section"'); j=h.find('</header>',i)+9
    if i<0: skipped.append((f,'no section header')); continue
    hd=h[i:j]
    inner=hd[hd.find('<div class="container">')+len('<div class="container">'):hd.rfind('</div>')]
    inner=re.sub(r'\s*\breveal\b','',inner).replace(' class=""','')
    inner=inner.replace('class="display-xl vs-h1"','class="display-xl vs-h1" style="max-width:18ch;"',1)
    inner=re.sub(r'(<h1[^>]*>.*?<em style="font-style:italic; )color:var\(--brass\);',r'\1color:inherit;',inner,count=1,flags=re.S)
    inner=re.sub(r'<p class="deck" style="[^"]*">','<p class="sub" style="max-width:50ch;">',inner)
    inner=re.sub(r'<p class="stamp" style="[^"]*">','<p class="stamp" style="margin-top:20px;">',inner)
    inner=inner.replace('color:var(--brass); text-decoration:none','color:var(--brass-lit); text-decoration:none')
    if 'class="sub"' not in inner: skipped.append((f,'no deck')); continue
    new=('<header class="hero" style="min-height:min(82svh,760px);">\n<div class="hero-img" style="display:grid; grid-template-columns:repeat(2,1fr); grid-template-rows:minmax(0,1fr); gap:2px;">'
         +tag(L)+tag(R)+'</div>\n<div class="container">'+inner.rstrip()+'\n</div>\n</header>')
    open(f,'w').write(h[:i]+new+h[j:]); done.append(f)
print('done',len(done)); print('skipped',skipped)
