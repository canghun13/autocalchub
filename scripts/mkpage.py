"""Build a new blog or tool page from an existing page as template.
build(kind, slug, title_tag, desc, name, ld_desc, date, content, script='')
  kind: 'blog' or 'tool'.  title_tag without the ' | AutoCalcHub' suffix.
Afterwards run: python3 scripts/og/make_og.py <path>   (og card + meta + JSON-LD image)"""
import re,json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL={'blog':'blog/should-you-raise-your-car-insurance-deductible.html','tool':'tools/car-insurance-deductible-calculator.html'}
def _ld(o): return '  <script type="application/ld+json">\n'+'\n'.join('  '+l for l in json.dumps(o,indent=2,ensure_ascii=False).split('\n'))+'\n  </script>'
def build(kind,slug,title_tag,desc,name,ld_desc,date,content,script=''):
    t=open(os.path.join(ROOT,TPL[kind])).read()
    d='blog' if kind=='blog' else 'tools'
    url=f'https://autocalchub.com/{d}/{slug}.html'
    t=re.sub(r'<title>.*?</title>',lambda m:f'<title>{title_tag} | AutoCalcHub</title>',t,count=1,flags=re.S)
    t=re.sub(r'<meta name="description" content="[^"]*">',lambda m:f'<meta name="description" content="{desc}">',t,count=1)
    t=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{url}">',t,count=1)
    t=re.sub(r'\n[ \t]*<meta (property="og:[^"]*"|name="twitter:[^"]*")[^>]*>','',t)
    if kind=='blog':
        main={"@context":"https://schema.org","@type":"Article","headline":name,"url":url,"description":ld_desc,
              "author":{"@type":"Organization","name":"AutoCalcHub","url":"https://autocalchub.com"},
              "publisher":{"@type":"Organization","name":"AutoCalcHub","url":"https://autocalchub.com"},
              "datePublished":date,"mainEntityOfPage":{"@type":"WebPage","@id":url},"dateModified":date}
        crumb=("Blog","https://autocalchub.com/blog/")
    else:
        main={"@context":"https://schema.org","@type":"WebPage","name":name,"url":url,"description":ld_desc,
              "datePublished":date,"dateModified":date,"publisher":{"@type":"Organization","name":"AutoCalcHub","url":"https://autocalchub.com"}}
        crumb=("Tools","https://autocalchub.com/tools/")
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":"https://autocalchub.com/"},
        {"@type":"ListItem","position":2,"name":crumb[0],"item":crumb[1]},
        {"@type":"ListItem","position":3,"name":name,"item":url}]}
    blocks=list(re.finditer(r'  <script type="application/ld\+json">.*?</script>',t,re.S))
    assert len(blocks)==2,len(blocks)
    t=t[:blocks[0].start()]+_ld(main)+'\n'+_ld(bc)+t[blocks[1].end():]
    a=t.index('<!-- HEADER:END -->')+len('<!-- HEADER:END -->\n'); b=t.index('<!-- FOOTER:START -->')
    t=t[:a]+content.strip('\n')+'\n\n'+t[b:]
    i=t.index('<script src="../assets/js/components.js"></script>')+len('<script src="../assets/js/components.js"></script>')
    j=t.index('</body>')
    t=t[:i]+('\n<script>\n'+script.strip('\n')+'\n</script>\n' if script else '\n')+t[j:]
    out=os.path.join(ROOT,d,slug+'.html'); open(out,'w').write(t)
    words=len(re.sub(r'<[^>]+>',' ',content).split())
    print(out,'words',words)
    return out
