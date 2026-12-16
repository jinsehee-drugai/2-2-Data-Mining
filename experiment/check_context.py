"""Offline reconstruction and validation of the bounded context extension.
Default is read-only. --build writes only context_extension outputs.
"""
from pathlib import Path
import argparse, csv, io, json, hashlib, itertools, re
import xml.etree.ElementTree as ET
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'/'context_extension'
O=ROOT/'experiment'/'context_extension'
GENES=['OPRM1','OGFR','VGF','CHRNB2','ADRA2C','GNB2','GRK2','GRK6']
def load(n): return json.loads((D/(n+'.json')).read_text(encoding='utf-8'))['body']
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def csvtext(rows):
    f=io.StringIO(newline=''); w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows); return f.getvalue()
def table(rows,fields):
    return '\n'.join(['| '+' | '.join(fields)+' |','| '+' | '.join(['---']*len(fields))+' |']+['| '+' | '.join(str(r[k]).replace('|','/') for k in fields)+' |' for r in rows])
def compute():
    ids=load('string_ids'); sm={r['preferredName']:r for r in ids}
    assert set(sm)==set(GENES) and all(r['ncbiTaxonId']==9606 for r in ids)
    maps={p:ET.fromstring(load('kegg_'+p)) for p in ['hsa04080','hsa05032']}
    cross=[]; membership=[]; functions=[]
    for g in GENES+['CYP3A4','CYP2C8']:
        results=load('uniprot_'+g)['results']; assert len(results)==1
        r=results[0]; assert r['organism']['taxonId']==9606 and r['genes'][0]['geneName']['value']==g
        x=r['uniProtKBCrossReferences']
        get=lambda db:';'.join(a['id'] for a in x if a['database']==db)
        cross.append(dict(gene=g,uniprot=r['primaryAccession'],ncbi_gene=get('GeneID'),kegg_gene=get('KEGG'),string_id=sm.get(g,{}).get('stringId','not queried'),reactome_pathway_xrefs=get('Reactome'),protein=r['proteinDescription']['recommendedName']['fullName']['value']))
        protein_ids=[v['value'] for a in x if a['database']=='Ensembl' for v in a.get('properties',[]) if v['key']=='ProteinId']
        cross[-1]['STRING_Ensembl_in_UniProt']=str(sm[g]['stringId'].split('.',1)[1] in [v.split('.')[0] for v in protein_ids]) if g in sm else 'not queried'
        for c in r.get('comments',[]):
            if c.get('commentType') in ['FUNCTION','PTM']:
                for tx in c.get('texts',[]):
                    functions.append(dict(gene=g,category=c['commentType'],molecule=c.get('molecule','entry-level'),text=tx['value'],evidence=json.dumps(tx.get('evidences',[]))))
        for p,tree in maps.items():
            entries=[e for e in tree.findall('entry') if get('KEGG') in e.get('name','').split()]
            membership.append(dict(gene=g,pathway=p,present=int(bool(entries)),entry_ids=';'.join(e.get('id') for e in entries),grouped_entry=int(any(len(e.get('name').split())>1 for e in entries)),entry_gene_ids=' || '.join(e.get('name') for e in entries)))
    raw={k:load('string_'+k) for k in ['functional','physical']}
    lookup={k:{tuple(sorted([r['preferredName_A'],r['preferredName_B']])):r for r in v} for k,v in raw.items()}
    for k,v in raw.items():
        assert len(lookup[k])==len(v)
        assert all({r['preferredName_A'],r['preferredName_B']}<=set(GENES) for r in v)
    edges=[]
    for a,b in itertools.combinations(sorted(GENES),2):
        for kind in raw:
            r=lookup[kind].get((a,b))
            edges.append(dict(gene_a=a,gene_b=b,network=kind,returned=int(r is not None),**{c:r[c] if r else '' for c in ['score','nscore','fscore','pscore','ascore','escore','dscore','tscore']}))
    direct=[]
    for g in GENES[1:]:
        key=tuple(sorted(['OPRM1',g])); f=lookup['functional'].get(key); p=lookup['physical'].get(key)
        direct.append(dict(partner=g,functional=f['score'] if f else 'not returned',physical=p['score'] if p else 'not returned',experiment=f['escore'] if f else 'NA',curated_DB=f['dscore'] if f else 'NA',text_mining=f['tscore'] if f else 'NA',coexpression=f['ascore'] if f else 'NA'))
    reactions=[]
    for rid in ['R-HSA-112042','R-HSA-167408','R-HSA-374298','R-HSA-211948']:
        r=load('reactome_'+rid)
        reactions.append(dict(id=rid,name=r['displayName'],species=r['speciesName'],inputs='; '.join(x['displayName'] for x in r.get('input',[])),outputs='; '.join(x['displayName'] for x in r.get('output',[])),catalyst='; '.join(x['displayName'] for x in r.get('catalystActivity',[])) or 'none recorded',pmids=';'.join(str(x['pubMedIdentifier']) for x in r.get('literatureReference',[]) if 'pubMedIdentifier' in x),scope='other-drug metabolism; NOT transferable' if rid=='R-HSA-211948' else 'general opioid signalling; NOT pair co-treatment'))
    searches=[]
    for file in sorted(D.glob('reactome_search_*.json')):
        q=file.stem.removeprefix('reactome_search_'); r=json.loads(file.read_text(encoding='utf-8')); b=r['body']
        es=[e for group in b.get('results',[]) for e in group.get('entries',[])]
        no=any('No entries found' in m for m in b.get('messages',[]))
        searches.append(dict(query=q,http_status=r['status'],returned_records=len(es),result='no entries for this query' if no else ('tokenized irrelevant hits; not exact identity evidence' if q in ['52485-79-7','437-38-7','nor-buprenorphine'] else 'context search; inspect record roles'),url=r['url']))
    # Independently check original raw-response facts that affect interpretation.
    beta=load('reactome_R-HSA-6814413')
    assert any('GNB2 ' in r['displayName'] for r in beta['hasCandidate'])
    assert not any('GNB2 ' in r['displayName'] for r in beta['hasMember'])
    assert load('reactome_R-HSA-60951')['referenceEntity']['identifier']=='P35372'
    assert len(raw['functional'])==13 and len(raw['physical'])==4
    assert next(x for x in direct if x['partner']=='VGF')['functional']=='not returned'
    assert next(x for x in direct if x['partner']=='GRK6')['experiment']==0
    # Mechanically recover the two source-paper table rows, retaining uncertainty as SEM.
    from bs4 import BeautifulSoup
    soup=BeautifulSoup(load('fulltext_PMC1751342_html'),'html.parser')
    assert 'Differential activation' in soup.title.get_text()
    assay=[]
    for tr in soup.find_all('tr'):
        cells=[' '.join(e.stripped_strings) for e in tr.find_all(['th','td'])]
        if cells and cells[0] in ['Fentanyl','Buprenorphine b'] and len(cells)==5:
            assay.append(dict(drug=cells[0].replace(' b',''),Gi1_max_pct_SEM=cells[1],Gi1_EC50_nM_SEM=cells[2],GoA_max_pct_SEM=cells[3],GoA_EC50_nM_SEM=cells[4],source='PMID16415903 Table1; single-drug assays; normalized to DAMGO'))
    assert len(assay)==2,assay
    sources=[dict(file=str(f.relative_to(ROOT)).replace('\\','/'),sha256=digest(f),url=(j:=json.loads(f.read_text(encoding='utf-8')))['url'],http_status=j['status'],retrieved_utc=j['retrieved_utc']) for f in sorted(D.glob('*.json'))]
    summary={'genes':len(GENES),'possible_pairs':28,'functional_returned':len(raw['functional']),'physical_returned':len(raw['physical']),'functional_not_returned':28-len(raw['functional']),'physical_not_returned':28-len(raw['physical']),'reactome_release':load('reactome_version'),'STRING_version':'12.5','direct_OPRM1_functional':sum(r['functional']!='not returned' for r in direct),'direct_OPRM1_physical':sum(r['physical']!='not returned' for r in direct),'score_request':0,'added_nodes':0}
    relations=[]
    selected={r['kegg_gene'] for r in cross if r['gene'] in GENES}
    for p,t in maps.items():
        es={e.get('id'):e for e in t.findall('entry')}
        for r in t.findall('relation'):
            ea,eb=es[r.get('entry1')],es[r.get('entry2')]
            if selected.intersection(ea.get('name','').split()) and selected.intersection(eb.get('name','').split()):
                relations.append(dict(pathway=p,from_entry=ea.get('id'),to_entry=eb.get('id'),from_genes=ea.get('name'),to_genes=eb.get('name'),type=r.get('type'),subtypes=';'.join(s.get('name') for s in r),limit='grouped map relation, not a measured pairwise edge'))
    rows={'id_crosswalk.csv':cross,'gene_functions.csv':functions,'kegg_membership.csv':membership,'kegg_relations.csv':relations,'string_all_pairs.csv':edges,'oprm1_links.csv':direct,'reactome_reactions.csv':reactions,'reactome_searches.csv':searches,'single_drug_assay.csv':assay,'source_manifest.csv':sources}
    de=pd.read_csv(ROOT/'experiment'/'oud_regional_de.csv.gz')
    selected_de=de.loc[de.symbol.isin(GENES)].copy()
    assert len(selected_de)==16
    assert all(selected_de.loc[(selected_de.symbol=='OPRM1'),'adjusted_FDR']>.05)
    assert set(selected_de.loc[(selected_de.region=='NAC')&(selected_de.adjusted_FDR<.05),'symbol'])==set(GENES[1:])
    assert all(r['STRING_Ensembl_in_UniProt']=='True' for r in cross if r['gene'] in GENES)
    rows['selected_expression.csv']=selected_de.to_dict('records')
    outputs={name:csvtext(data) for name,data in rows.items()}
    outputs['summary.json']=json.dumps(summary,indent=2)+'\n'
    outputs['tables.md']='# Context extension evidence tables\n\n## OPRM1 relationships\n'+table(direct,list(direct[0]))+'\n\n## Reactome reactions\n'+table(reactions,['id','name','pmids','scope'])+'\n\n## Separate single-drug assay, NOT co-treatment\n'+table(assay,list(assay[0]))+'\n\nSEM is not a 95% confidence interval. Maximal activation is relative to DAMGO in this reconstituted assay, not human ventilation.\n'
    return outputs,rows,summary
def plot(rows):
    d=rows['oprm1_links.csv']; labels=[r['partner'] for r in d]; y=np.arange(len(d))
    fig,(a,b)=plt.subplots(1,2,figsize=(12,5.7),gridspec_kw={'width_ratios':[1.1,1]})
    for offset,key,color,label in [(-.13,'functional','#2166ac','Functional'),(.13,'physical','#d95f02','Physical subnetwork')]:
        for i,r in enumerate(d):
            if isinstance(r[key],float): a.scatter(r[key],i+offset,color=color,s=55); a.text(r[key]+.02,i+offset,f'{r[key]:.3f}',va='center',fontsize=9)
            else: a.scatter(-.04,i+offset,marker='x',color=color,s=40)
        a.scatter([],[],color=color,label=label)
    a.set(yticks=y,yticklabels=labels,xlim=(-.10,1.14),xlabel='STRING score (not effect size)',title='A. OPRM1 links: fixed input set'); a.invert_yaxis()
    handles,legends=a.get_legend_handles_labels(); fig.legend(handles,legends,loc='upper center',bbox_to_anchor=(.30,.93),ncol=2,fontsize=9,frameon=False)
    a.axvline(0,color='.8',lw=.5)
    mat=np.array([[float(r[k]) if r[k]!='NA' else np.nan for k in ['experiment','curated_DB','text_mining','coexpression']] for r in d])
    cm=plt.get_cmap('Blues').copy(); cm.set_bad('#dddddd')
    b.imshow(mat,vmin=0,vmax=1,cmap=cm,aspect='auto')
    for i in range(7):
        for j in range(4): b.text(j,i,'NA' if np.isnan(mat[i,j]) else f'{mat[i,j]:.3f}',ha='center',va='center',color='white' if mat[i,j]>.65 else 'black',fontsize=9)
    b.set(yticks=y,yticklabels=labels,xticks=range(4),xticklabels=['Experiment','Curated DB','Text mining','Coexpression'],title='B. Functional-network evidence channels')
    b.tick_params(axis='x',rotation=20)
    fig.suptitle('OPRM1 and seven genes selected from the prior OUD pathway analysis',fontsize=13)
    fig.text(.06,.03,'Cross = no returned edge at score request 0; not proof of no biological relationship.\nPhysical scores may be database-derived; they do not establish direct binding. No co-treatment measured.',fontsize=10)
    fig.subplots_adjust(bottom=.22,top=.80,wspace=.35)
    return fig
def main():
    args=argparse.ArgumentParser(); args.add_argument('--build',action='store_true'); a=args.parse_args()
    outputs,rows,summary=compute()
    if a.build: O.mkdir(exist_ok=True)
    for n,s in outputs.items():
        if a.build: (O/n).write_text(s,encoding='utf-8',newline='')
        else: assert (O/n).read_text(encoding='utf-8').replace('\r\n','\n')==s.replace('\r\n','\n'),n
    if a.build:
        fig=plot(rows); fig.savefig(O/'oprm1_evidence.png',dpi=180); fig.savefig(O/'oprm1_evidence.svg'); plt.close(fig)
    else: assert (O/'oprm1_evidence.png').is_file()
    print(json.dumps(summary,indent=2)); print(table(rows['oprm1_links.csv'],list(rows['oprm1_links.csv'][0])))
    print('GNB2 is a candidate, not the confirmed member, in Reactome R-HSA-6814413.')
    if (O/'protected_originals.json').exists():
        protected=json.loads((O/'protected_originals.json').read_text(encoding='utf-8'))
        assert all(digest(ROOT/p)==h for p,h in protected.items()),'Original artifact changed'
        print(f'Original artifacts: {len(protected)} SHA-256 values unchanged.')
    print('PASS: offline source-derived tables match saved outputs. Semantic interpretation still requires review.')
if __name__=='__main__': main()
