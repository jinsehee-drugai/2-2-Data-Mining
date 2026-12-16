"""Bounded public-source acquisition. Explicit online command; never used by offline check."""
from pathlib import Path
import json, hashlib, datetime, time, argparse
import requests
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'/'context_extension'
GENES=['OPRM1','OGFR','VGF','CHRNB2','ADRA2C','GNB2','GRK2','GRK6']
def fetch(name,url,params=None):
    D.mkdir(exist_ok=True)
    path=D/(name+'.json')
    if path.exists(): return json.loads(path.read_text(encoding='utf-8'))
    now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    r=requests.get(url,params=params,timeout=45)
    try: body=r.json()
    except ValueError: body=r.text
    record={'retrieved_utc':now,'url':r.url,'status':r.status_code,'body':body}
    path.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    print(name,r.status_code,flush=True)
    time.sleep(.25)
    return record
def main():
    fetch('reactome_version','https://reactome.org/ContentService/data/database/version')
    for q in ['OPRM1','opioid','buprenorphine','buprenorphin','fentanyl','norbuprenorphine','norfentanyl','CYP3A4','CYP2C8']:
        fetch('reactome_search_'+q,'https://reactome.org/ContentService/search/query',{'query':q,'species':'Homo sapiens','cluster':'true','rows':100})
    m=fetch('string_ids','https://version-12-5.string-db.org/api/json/get_string_ids',{'identifiers':'\r'.join(GENES),'species':9606,'limit':1,'echo_query':1})['body']
    assert {x['preferredName'] for x in m}==set(GENES)
    for kind in ['functional','physical']:
        fetch('string_'+kind,'https://version-12-5.string-db.org/api/json/network',{'identifiers':'\r'.join(x['stringId'] for x in m),'species':9606,'required_score':0,'add_nodes':0,'network_type':kind,'caller_identity':'course_context_review'})
    for g in GENES+['CYP3A4','CYP2C8']:
        fetch('uniprot_'+g,'https://rest.uniprot.org/uniprotkb/search',{'query':f'gene_exact:{g} AND organism_id:9606 AND reviewed:true','format':'json','size':25})
    for p in ['hsa04080','hsa05032']:
        fetch('kegg_'+p,'https://rest.kegg.jp/get/'+p+'/kgml')
    for q in ['52485-79-7','437-38-7','nor-buprenorphine']:
        fetch('reactome_search_'+q,'https://reactome.org/ContentService/search/query',{'query':q,'species':'Homo sapiens','cluster':'true','rows':100})
    for i in ['R-HSA-112042','R-HSA-167408','R-HSA-374298','R-HSA-111885','R-HSA-211948','R-HSA-60951','R-HSA-167443','R-HSA-167418','111868','213172','R-HSA-3229233','R-HSA-167434','R-HSA-111933','R-HSA-6814413','R-HSA-167442']:
        fetch('reactome_'+i,'https://reactome.org/ContentService/data/query/'+i)
    for pmid in ['7905839','10215864','11786497','16415903','15365656','15743975','8886601','9311623']:
        fetch('paper_'+pmid,'https://www.ebi.ac.uk/europepmc/webservices/rest/search',{'query':'EXT_ID:'+pmid+' AND SRC:MED','format':'json','resultType':'core'})
    fetch('fulltext_PMC1751342','https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1751342/fullTextXML')
    fetch('fulltext_PMC1751342_html','https://pmc.ncbi.nlm.nih.gov/articles/PMC1751342/')
    print('ACQUISITION COMPLETE')
if __name__=='__main__': main()
