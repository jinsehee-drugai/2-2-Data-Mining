"""AOP·LINCS 재조회 (2026-12-12).

왜 다시 하나:
 1) 2026-12-10 조회(`aop_probe_20261210/fetch_aop.py` 6단계)는 호흡 핵심사건을
    제목 세 구절로만 찾았다 — "respiratory distress", "acute respiratory failure",
    "dysfunction of respiratory". "respiratory depression"·"hypoventilation" 등
    우리 주제의 표준 용어가 검색어에 없었다.
 2) LINCS 는 GSE92742(1기) 한 판본만 봤다. 2기 GSE70138 은 안 봤다.

실행: py -3.12 recheck.py
키 불필요. 결과는 RECEIPTS.json 과 raw/ 에 그대로 남긴다.
"""
import datetime, gzip, io, json, csv, pathlib, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / 'raw'
RAW.mkdir(exist_ok=True)
EP = 'https://aopwiki.rdf.bigcat-bioinformatics.org/sparql'
PRE = ('PREFIX aopo:<http://aopkb.org/aop_ontology#> '
       'PREFIX dc:<http://purl.org/dc/elements/1.1/> ')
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
                     'raw': f'raw/{tag}.json'})
    return rows


def one(rows, key):
    return rows[0][key]['value'] if rows else None


RESP = ['respiratory depression', 'hypoventilation', 'respiratory rate',
        'breathing', 'apnea', 'apnoea', 'ventilation', 'hypoxia',
        'respiratory failure', 'respiratory distress',
        'dysfunction of respiratory', 'asphyx', 'oxygen saturation',
        'minute volume']
out = {}

out['total_aops'] = one(sparql(
    PRE + 'SELECT (COUNT(DISTINCT ?a) AS ?n) WHERE {?a a aopo:AdverseOutcomePathway}',
    'total_aops'), 'n')

out['mu_agonism_aops'] = [
    {'aop': b['a']['value'].rsplit('/', 1)[-1], 'title': b['t']['value']}
    for b in sparql(
        PRE + 'SELECT ?a ?t WHERE {?a a aopo:AdverseOutcomePathway ; '
              'aopo:has_key_event <https://identifiers.org/aop.events/1425> ; '
              'dc:title ?t}', 'ke1425_aops')]

filt = ' || '.join('CONTAINS(LCASE(?et),"%s")' % t for t in RESP)
out['respiratory_key_event_search'] = {'terms': RESP, 'hits': [
    {'aop': b['a']['value'].rsplit('/', 1)[-1], 'aop_title': b['at']['value'],
     'key_event': b['et']['value']}
    for b in sparql(
        PRE + 'SELECT DISTINCT ?a ?at ?et WHERE {?e a aopo:KeyEvent ; dc:title ?et . '
              'FILTER(%s) ?a aopo:has_key_event ?e ; dc:title ?at . }' % filt,
        'respiratory_ke_broad')]}

out['respiratory_adverse_outcomes'] = [
    {'aop': b['a']['value'].rsplit('/', 1)[-1], 'aop_title': b['at']['value'],
     'adverse_outcome': b['et']['value']}
    for b in sparql(
        PRE + 'SELECT DISTINCT ?a ?at ?et WHERE {?a a aopo:AdverseOutcomePathway ; '
              'dc:title ?at ; aopo:has_adverse_outcome ?e . ?e dc:title ?et . '
              'FILTER(CONTAINS(LCASE(?et),"respirat") || CONTAINS(LCASE(?et),"breath") '
              '|| CONTAINS(LCASE(?et),"apnea") || CONTAINS(LCASE(?et),"hypox"))}',
        'respiratory_ao')]

out['key_events_containing_depression'] = [
    b['et']['value'] for b in sparql(
        PRE + 'SELECT DISTINCT ?et WHERE {?e a aopo:KeyEvent ; dc:title ?et . '
              'FILTER(CONTAINS(LCASE(?et),"depression"))}', 'ke_depression')]

# --- LINCS 2기 ---
URL2 = ('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE70nnn/GSE70138/suppl/'
        'GSE70138_Broad_LINCS_pert_info.txt.gz')
with urllib.request.urlopen(URL2, timeout=180) as r:
    status2, blob = r.status, r.read()
(RAW / 'GSE70138_pert_info.txt.gz').write_bytes(blob)
rows = list(csv.DictReader(
    io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(blob)), encoding='utf-8'),
    delimiter='\t'))
KEYS = {'IXQGCWUGDFDQMF-UHFFFAOYSA-N': 'buprenorphine (parent InChIKey 1st block RMRJXGBAOAMLHD)',
        'PJMPHNIQZUBGLI-UHFFFAOYSA-N': 'fentanyl'}
names = {'fentanyl': [], 'buprenorphine': []}
for row in rows:
    nm = (row.get('pert_iname') or '').casefold()
    ik = (row.get('inchi_key') or '')
    for want in names:
        if want in nm or ik.startswith('RMRJXGBAOAMLHD' if want == 'buprenorphine'
                                       else 'PJMPHNIQZUBGLI'):
            names[want].append({'pert_id': row.get('pert_id'),
                                'pert_iname': row.get('pert_iname'),
                                'inchi_key': ik})
out['lincs_phase2'] = {'url': URL2, 'http_status': status2,
                       'n_compounds': len(rows),
                       'matched_by_name_or_inchikey_prefix': names}
receipts.append({'tag': 'lincs_phase2_pert_info', 'endpoint': URL2,
                 'http_status': status2, 'n_rows': len(rows),
                 'query': 'pert_iname substring or InChIKey skeleton prefix',
                 'raw': 'raw/GSE70138_pert_info.txt.gz'})

payload = {'retrieved_utc': datetime.datetime.now(datetime.timezone.utc)
           .isoformat(timespec='seconds'),
           'purpose': __doc__.strip().splitlines()[0],
           'results': out, 'receipts': receipts}
(HERE / 'RECEIPTS.json').write_text(
    json.dumps(payload, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps({'aops': out['total_aops'],
                  'mu_aops': [x['aop'] for x in out['mu_agonism_aops']],
                  'resp_ke_aops': sorted({h['aop'] for h in
                                          out['respiratory_key_event_search']['hits']}, key=int),
                  'resp_ao_aops': sorted({h['aop'] for h in
                                          out['respiratory_adverse_outcomes']}, key=int),
                  'depression_kes': out['key_events_containing_depression'],
                  'lincs2_compounds': out['lincs_phase2']['n_compounds'],
                  'lincs2_hits': out['lincs_phase2']['matched_by_name_or_inchikey_prefix']},
                 ensure_ascii=False, indent=1))
