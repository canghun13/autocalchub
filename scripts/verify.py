"""Site checks. Run from repo root: python3 scripts/verify.py"""
import re,json,os,glob,html,collections,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pages=[p for p in glob.glob('*.html')+glob.glob('blog/*.html')+glob.glob('tools/*.html')+glob.glob('glossary/*.html')]
sm=open('sitemap.xml').read(); locs=re.findall(r'<loc>https://autocalchub\.com/([^<]*)</loc>',sm)
smfiles=set((l if l and not l.endswith('/') else l+'index.html') for l in locs)
err=[]; titles=collections.defaultdict(list); inbound=collections.Counter()
VOID={'br','img','input','meta','link','hr','source','wbr','area','col','embed','param','track'}
for p in pages:
    t=open(p).read()
    if p!='404.html':
        c=re.search(r'<link rel="canonical" href="https://autocalchub\.com/([^"]*)">',t)
        if not c: err.append(f'{p}: no canonical')
        else:
            cp=c.group(1) if c.group(1) and not c.group(1).endswith('/') else c.group(1)+'index.html'
            if cp!=p: err.append(f'{p}: canonical mismatch {c.group(1)}')
        if p not in smfiles: err.append(f'{p}: not in sitemap')
    for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        try: json.loads(s)
        except Exception as e: err.append(f'{p}: bad JSON-LD {e}')
    m=re.search(r'<title>(.*?)</title>',t,re.S)
    if m: titles[m.group(1).strip()].append(p)
    body=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->','',t,flags=re.S)
    st=[]
    for tag in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9-]*)[^>]*?(/?)>',body):
        cl,name,sc=tag.group(1),tag.group(2).lower(),tag.group(3)
        if '-' in name: err.append(f'{p}: custom tag <{name}>')
        if name in VOID or sc: continue
        if name in('p','li','td','th','tr','option','thead','tbody','dt','dd','html','head','body','optgroup'): continue
        if not cl: st.append(name)
        else:
            if st and st[-1]==name: st.pop()
            else: err.append(f'{p}: tag mismatch </{name}> (open {st[-1] if st else None})'); break
    if st: err.append(f'{p}: unclosed {st[-3:]}')
    d=os.path.dirname(p)
    for h in re.findall(r'href="([^"#?]*)',t):
        if not h or h.startswith(('http','mailto:','tel:','//','javascript')): continue
        tgt=os.path.normpath(os.path.join(d,h)) if not h.startswith('/') else h.lstrip('/')
        if h.endswith('/') or tgt in('.',''): tgt=os.path.join(tgt,'index.html') if tgt not in('.','') else 'index.html'
        if not os.path.exists(tgt): err.append(f'{p}: broken link {h}')
        elif tgt!=p: inbound[os.path.normpath(tgt)]+=1
for t,ps in titles.items():
    if len(ps)>1: err.append(f'duplicate title {t}: {ps}')
for f in smfiles:
    if not os.path.exists(f): err.append(f'sitemap file missing {f}')
for p in pages:
    if p not in('404.html','index.html') and inbound[p]==0: err.append(f'orphan {p}')
print('files',len(pages),'sitemap',len(locs))
print('\n'.join(err) if err else 'ALL PASS')
print('count blog',len([p for p in pages if p.startswith('blog/') and not p.endswith('index.html')]),'tools',len([p for p in pages if p.startswith('tools/') and not p.endswith('index.html')]))
