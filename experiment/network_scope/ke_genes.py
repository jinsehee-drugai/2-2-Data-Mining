import json, urllib.request, urllib.parse, pathlib
EP='https://aopwiki.rdf.bigcat-bioinformatics.org/sparql'
PRE=('PREFIX aopo:<http://aopkb.org/aop_ontology#> '
     'PREFIX dc:<http://purl.org/dc/elements/1.1/> '
     'PREFIX edam:<http://edamontology.org/> ')
pathlib.Path('raw_ke_genes').mkdir(exist_ok=True)
def ask(name,q):
    u=EP+'?'+urllib.parse.urlencode({'query':q,'format':'application/sparql-results+json'})
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/sparql-results+json'}),timeout=120)
    b=r.read(); pathlib.Path('raw_ke_genes/%s.json'%name).write_bytes(b)
    print('#',name,'HTTP',r.status)
    return json.loads(b)['results']['bindings']
KE=[1425,1426,1427,763,1429,1430,1428]
for k in KE:
    rows=ask('ke%d_objects'%k, PRE+'SELECT ?o ?t WHERE {<https://identifiers.org/aop.events/%d> edam:data_1025|aopo:has_biological_object ?o . OPTIONAL{?o dc:title ?t}}'%k)
    seen=set()
    out=[]
    for r in rows:
        v=r['o']['value']
        if v in seen: continue
        seen.add(v); out.append(v.rsplit('/',2)[-2]+'/'+v.rsplit('/',1)[-1] if '/' in v else v)
    print('  KE %-5d 등록 객체 %d건: %s'%(k,len(out),', '.join(out[:8]) if out else '없음'))
