import json, urllib.request, urllib.parse, pathlib
EP='https://aopwiki.rdf.bigcat-bioinformatics.org/sparql'
PRE=('PREFIX aopo:<http://aopkb.org/aop_ontology#> '
     'PREFIX dc:<http://purl.org/dc/elements/1.1/> ')
def ask(name,q):
    u=EP+'?'+urllib.parse.urlencode({'query':q,'format':'application/sparql-results+json'})
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/sparql-results+json'}),timeout=120)
    b=r.read(); pathlib.Path('raw_order/%s.json'%name).write_bytes(b)
    print('#',name,'HTTP',r.status)
    return json.loads(b)['results']['bindings']
for aop in (233,234):
    print('===== AOP',aop)
    for role,pred in (('MIE','has_molecular_initiating_event'),('KE','has_key_event'),('AO','has_adverse_outcome')):
        rows=ask('aop%d_%s'%(aop,role), PRE+'SELECT ?e ?t WHERE {<https://identifiers.org/aop/%d> aopo:%s ?e . ?e dc:title ?t}'%(aop,pred))
        for r in rows:
            print('  %-3s %-6s %s'%(role, r['e']['value'].rsplit('/',1)[-1], r['t']['value'][:70]))
    rows=ask('aop%d_kers'%aop, PRE+'SELECT ?u ?d WHERE {<https://identifiers.org/aop/%d> aopo:has_key_event_relationship ?r . ?r aopo:has_upstream_key_event ?u ; aopo:has_downstream_key_event ?d}'%aop)
    print('  KER %d건:'%len(rows), ', '.join('%s->%s'%(r['u']['value'].rsplit('/',1)[-1],r['d']['value'].rsplit('/',1)[-1]) for r in rows))
