import re,glob,collections,sys
files=sorted(glob.glob('*-vs-*.html'))+sys.argv[1:]
issues=collections.defaultdict(list)
def bg(cls):
    if 'hero' in cls.split(): return 'photo'
    if 'band' in cls or 'on-shadow' in cls: return 'dark'
    if 'inquire' in cls: return 'inquire'
    return 'light'
for f in files:
    h=open(f).read()
    body=h[h.find('</nav>'):h.find('<footer')]
    blocks=[]
    for m in re.finditer(r'<(section|header)\s([^>]*)>',body):
        a=m.group(2); c=re.search(r'class="([^"]*)"',a); st=re.search(r'style="([^"]*)"',a)
        blocks.append((m.group(1),c.group(1) if c else '',st.group(1) if st else ''))
    # keep only top-level-ish: sections/headers whose class includes section or hero
    blocks=[b for b in blocks if re.search(r'\b(section|hero)\b',b[1])]
    for i,(t,c,s) in enumerate(blocks):
        if i==0: continue
        p=blocks[i-1]
        pt0=re.search(r'padding-top:\s*0',s); pb0=re.search(r'padding-bottom:\s*0',p[2])
        if bg(c)!=bg(p[1]):
            if pt0: issues[f].append(f'pt0 after {bg(p[1])}: {c} {s[:40]}')
            if pb0: issues[f].append(f'pb0 before {bg(c)}: {p[1]} {p[2][:40]}')
        else:
            if pt0 and pb0: issues[f].append(f'both 0 between {p[1]} and {c}')
print(len(files),'files,',len(issues),'with issues')
kinds=collections.Counter(re.sub(r':.*','',x) for v in issues.values() for x in v)
print(kinds)
for f,v in list(issues.items())[:12]: print(f,v)
