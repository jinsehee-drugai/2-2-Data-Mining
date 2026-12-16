"""AOP network 조회 (2026-12-12).

왜: 교안 p.7 은 한 KE 가 여러 AOP 에 들어가면 그것이 AOP network 라고 한다.
우리 AOP 233·234 가 다른 AOP 와 사건을 공유하는지 확인한 기록이 없었다
(`녹음본_체크리스트_20261212.md` A2 = ❌).

실행: py -3.12 aop_network.py   키 불필요. 결과는 NETWORK_RECEIPTS.json 과 raw_network/ 로.
"""
import datetime, json, pathlib, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / 'raw_network'
RAW.mkdir(exist_ok=True)
EP = 'https://aopwiki.rdf.bigcat-bioinformatics.org/sparql'
PRE = ('PREFIX aopo:<http://aopkb.org/aop_ontology#> '
       'PREFIX dc:<http://purl.org/dc/elements/1.1/> ')
OURS = (233, 234)
receipts = []


def sparql(query, tag):
    url = EP + '?' + urllib.parse.urlencode(
        {'query': query, 'format': 'application/sparql-results+json'})
    with urllib.request.urlopen(url, timeout=120) as r:
        status, body = r.status, r.read()
    (RAW / (tag + '.json')).write_bytes(body)
    rows = json.loads(body)['results']['bindings']
    receipts.append({'tag': tag, 'endpoint': EP, 'http_status': status,
                     'n_rows': len(rows), 'query': query,
                     'raw': f'raw_network/{tag}.json'})
    return rows


out = {}
events = {}
for aop in OURS:
    rows = sparql(PRE + 'SELECT ?e ?t WHERE {<https://identifiers.org/aop/%d> '
                        'aopo:has_key_event ?e . ?e dc:title ?t}' % aop,
                  f'aop{aop}_events')
    events[aop] = {r['e']['value'].rsplit('/', 1)[-1]: r['t']['value'] for r in rows}
out['our_key_events'] = events

ids = sorted({k for v in events.values() for k in v}, key=int)
values = ' '.join(f'<https://identifiers.org/aop.events/{k}>' for k in ids)
exclude = ' && '.join(f'?a != <https://identifiers.org/aop/{a}>' for a in OURS)
rows = sparql(PRE + 'SELECT ?e ?et ?a ?at WHERE {VALUES ?e { %s } ?e dc:title ?et . '
                    '?a aopo:has_key_event ?e ; dc:title ?at . FILTER(%s) }'
              % (values, exclude), 'shared_events')
shared = {}
for r in rows:
    ke = r['e']['value'].rsplit('/', 1)[-1]
    shared.setdefault(ke, {'title': r['et']['value'], 'other_aops': {}})
    shared[ke]['other_aops'][r['a']['value'].rsplit('/', 1)[-1]] = r['at']['value']
out['shared_key_events'] = shared

neighbours = sorted({a for v in shared.values() for a in v['other_aops']}, key=int)
out['neighbours'] = {}
for aop in neighbours:
    ao = sparql(PRE + 'SELECT ?t WHERE {<https://identifiers.org/aop/%s> '
                      'aopo:has_adverse_outcome ?e . ?e dc:title ?t}' % aop,
                f'aop{aop}_ao')
    st = sparql(PRE + 'SELECT ?t WHERE {<https://identifiers.org/aop/%s> '
                      'aopo:has_stressor ?s . OPTIONAL{?s dc:title ?t}}' % aop,
                f'aop{aop}_stressor')
    out['neighbours'][aop] = {
        'adverse_outcomes': [x['t']['value'] for x in ao],
        'n_stressors': len(st),
        'stressors': [x.get('t', {}).get('value') for x in st]}

payload = {'retrieved_utc': datetime.datetime.now(datetime.timezone.utc)
           .isoformat(timespec='seconds'),
           'purpose': 'AOP network of AOP 233/234: which key events are shared, '
                      'with which pathways, and whether those carry stressors.',
           'results': out, 'receipts': receipts}
(HERE / 'NETWORK_RECEIPTS.json').write_text(
    json.dumps(payload, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps({'shared': {k: sorted(v['other_aops']) for k, v in shared.items()},
                  'neighbours': {k: v['adverse_outcomes'] + [f"stressors={v['n_stressors']}"]
                                 for k, v in out['neighbours'].items()}},
                 ensure_ascii=False, indent=1))
