"""Post hoc evidence enhancement. --build writes NEW derivatives; default verifies them read-only."""
from pathlib import Path
import argparse,json,hashlib,re,io
import numpy as np
import pandas as pd
from scipy.stats import t, false_discovery_control, spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
R=Path(__file__).resolve().parents[1]; O=R/'experiment/enhancement'; D=R/'data/enhancement'
build=argparse.ArgumentParser();build.add_argument('--build',action='store_true');BUILD=build.parse_args().build
GROUPS=['Healthy high','Healthy low','Tolerant']; GENES=['OPRM1','OGFR','VGF','CHRNB2','ADRA2C','GNB2','GRK2','GRK6']
def save(name,frame):
 p=O/name
 if BUILD:frame.to_csv(p,index=False)
 else:pd.testing.assert_frame_equal(pd.read_csv(p),pd.read_csv(io.StringIO(frame.to_csv(index=False))),check_dtype=False,rtol=1e-8,atol=1e-10)
def table(frame):
 vals=frame.fillna('').astype(str);cols=list(vals.columns)
 return '| '+' | '.join(cols)+' |\n| '+' | '.join(['---']*len(cols))+' |\n'+'\n'.join('| '+' | '.join(row)+' |' for row in vals.values)
def block(name,text):
 p=O/name
 if BUILD:p.write_text(text+'\n',encoding='utf-8')
 else:assert p.read_text(encoding='utf-8')==text+'\n',name
people=pd.read_csv(R/'experiment/stage04_people.csv'); stored=pd.read_csv(R/'experiment/group_results.csv')
rows=[]
for group in GROUPS:
 g=people[people.group.eq(group)];n=len(g)
 assert g['Subject Identifier for the Study'].is_unique and n in [5,8]
 dropP=100*(1-g.min_P/g.pre_P);dropB=100*(1-g.min_B/g.pre_B)
 assert np.allclose(dropP,g.drop_pct_P) and np.allclose(dropB,g.drop_pct_B)
 for metric,v,units in [('drop_difference_pp',dropP-dropB,'pp'),('minimum_difference_L_min',g.min_B-g.min_P,'L/min')]:
  assert np.allclose(v,g[metric]);mean=v.mean();se=v.std(ddof=1)/np.sqrt(n)
  low,high=mean+np.array([-1,1])*t.ppf(.975,n-1)*se
  ref=stored[(stored.group==group)&(stored.metric==metric)].iloc[0]
  assert np.allclose([mean,low,high],[ref['mean'],ref.low,ref.high])
  rows.append(dict(group=group,metric=metric,n=n,mean=mean,low=low,high=high,p=2*t.sf(abs(mean/se),n-1),units=units))
resp=pd.DataFrame(rows);p=resp.p.to_numpy();order=np.argsort(p)
holm=np.empty(6);holm[order]=np.minimum(1,np.maximum.accumulate(p[order]*np.arange(6,0,-1)))
resp['Holm_p_six']=holm;resp['BH_q_six']=false_discovery_control(p)
assert (holm>=p-1e-14).all();save('respiratory_multiplicity.csv',resp)
pretty=resp[['group','metric','n','p','Holm_p_six','BH_q_six']].copy()
pretty['metric']=pretty.metric.map({'drop_difference_pp':'Additional drop: placebo - buprenorphine','minimum_difference_L_min':'Minimum: buprenorphine - placebo'})
for c in ['p','Holm_p_six','BH_q_six']:pretty[c]=pretty[c].map(lambda x:f'{x:.5g}')
block('multiplicity.md','### Exploratory multiplicity sensitivity\n\n'+table(pretty)+'\n\nPost hoc family: six first-challenge paired tests (three groups by two outcomes). Holm controls family-wise error; BH controls false discovery rate under its assumptions. Both use the same two-sided paired t p-values. These are supplementary checks, not preregistered primary endpoints. The original 95% t intervals remain nominal, not simultaneous or adjusted intervals. The earlier BH file covered only three drop tests and is not used as six-test correction. Baseline contrasts are descriptive and outside this defined family. Source: ADZV-derived stage04_people.csv and group_results.csv; PMID 35085249.')
de=pd.read_csv(R/'experiment/oud_regional_de.csv.gz'); summaries=[]
for region,g in de.groupby('region'):
 for model in ['adjusted','unadjusted']:assert np.allclose(false_discovery_control(g[model+'_p']),g[model+'_FDR'])
 a=g.adjusted_FDR<.05;u=g.unadjusted_FDR<.05
 summaries.append(dict(region=region,tested=len(g),adjusted_hits=int(a.sum()),diagnosis_only_hits=int(u.sum()),shared_hits=int((a&u).sum()),adjusted_only=int((a&~u).sum()),diagnosis_only_only=int((~a&u).sum()),coefficient_spearman=spearmanr(g.adjusted_log2FC,g.unadjusted_log2FC).statistic))
sumf=pd.DataFrame(summaries);save('oud_model_summary.csv',sumf)
sel=de[de.symbol.isin(GENES)].copy();assert len(sel)==16
sel=sel[['region','symbol','ensembl','adjusted_log2FC','adjusted_FDR','unadjusted_log2FC','unadjusted_FDR']].rename(columns={'adjusted_log2FC':'adjusted_log2pCPM_coefficient','unadjusted_log2FC':'diagnosis_only_log2pCPM_coefficient','unadjusted_FDR':'diagnosis_only_FDR'})
sel['sign_agrees']=np.sign(sel.adjusted_log2pCPM_coefficient)==np.sign(sel.diagnosis_only_log2pCPM_coefficient)
save('oud_selected_sensitivity.csv',sel)
show=sel[(sel.region=='NAC')|(sel.symbol=='OPRM1')].copy().sort_values(['region','symbol'])
show=show[['region','symbol','adjusted_log2pCPM_coefficient','adjusted_FDR','diagnosis_only_log2pCPM_coefficient','diagnosis_only_FDR']]
for c in show.columns[2:]:show[c]=show[c].map(lambda x:f'{x:.5f}')
block('oud_sensitivity.md','### OUD model sensitivity and effect-scale definition\n\n'+table(sumf.drop(columns='coefficient_spearman'))+'\n\n'+table(show)+'\n\nBoth models use the same expressed genes within each region. Main model: diagnosis plus age, sex, recorded race, PMI, brain pH, recorded rpf_rin and storage months. Sensitivity model: diagnosis alone. HC3 standard errors and two-sided t approximations are used, with BH separately over all tested genes in each region and model. Differences between models show covariate sensitivity; they do not identify which covariate caused a difference or establish causal confounding control. Selection of these eight genes was based on the earlier adjusted pathway results, not an independent validation set.\n\nThe effect is the OUD-minus-control regression coefficient for log2(1+CPM). Legacy CSV columns named adjusted_log2FC/unadjusted_log2FC contain these coefficients; they are not count-model log2 fold changes or log2 ratios of arithmetic mean expression. Exponentiating a coefficient does not produce a raw-expression fold change. No DESeq2/edgeR/limma-voom robustness analysis was performed here. OUD and overdose death remain inseparable. Source: GSE174409; check_oud_expression.py; full regional fit CSV; PMID 34380600.')
roles={
'OPRM1':('Mu-opioid receptor; G-protein signalling','Drug target; no adjusted regional BH hit'),
'OGFR':('Opioid growth factor receptor; growth regulation','Not interchangeable with OPRM1; curated physical-network support is not direct binding'),
'VGF':('Secreted precursor processed into neuropeptides','Many annotations by similarity; no OPRM1 STRING edge returned'),
'CHRNB2':('Neuronal nicotinic acetylcholine receptor subunit','Different transmitter system; not a newly demonstrated drug target'),
'ADRA2C':('Catecholamine GPCR; Gi/o signalling','OPRM1 edge is low-score text-mining support only'),
'GNB2':('G-protein beta signalling subunit','Candidate, not member, in inspected Reactome beta-subunit entity'),
'GRK2':('Activated-GPCR phosphorylation and desensitization','Grouped KEGG relation; no physical OPRM1 edge returned'),
'GRK6':('GPCR phosphorylation and signal regulation','Generic function does not establish drug-specific activation')}
cross=pd.read_csv(R/'experiment/context_extension/id_crosswalk.csv');func=pd.read_csv(R/'experiment/context_extension/gene_functions.csv'); mem=pd.read_csv(R/'experiment/context_extension/kegg_membership.csv')
assert set(GENES)<=set(func.gene)
functions=[]
for gene in GENES:
 c=cross[cross.gene==gene].iloc[0];s=sel[(sel.symbol==gene)&(sel.region=='NAC')].iloc[0]
 functions.append({'Gene / human protein':gene+' / '+c.uniprot,'NAC coefficient':f'{s.adjusted_log2pCPM_coefficient:+.5f}','BH FDR':f'{s.adjusted_FDR:.5f}','Function context':roles[gene][0],'Evidence boundary':roles[gene][1]})
fun=pd.DataFrame(functions);save('gene_functions_evidence.csv',fun)
block('gene_functions.md','### Functions of the target and selected OUD pathway genes\n\n'+table(fun)+'\n\nCoefficients are adjusted log2(1+CPM) group differences, not measured protein changes. Functions summarize saved human UniProt annotations, with accession keys to gene_functions.csv and id_crosswalk.csv; original evidence qualifiers and paper identifiers remain there. These are contextual roles, not proof of neurotoxicity or effects of this drug pair. STRING source channels and Reactome member/candidate roles remain distinct. Source: experiment/context_extension/gene_functions.csv, id_crosswalk.csv and data/context_extension/EVIDENCE.md; GSE174409.')
assay=pd.read_csv(R/'experiment/context_extension/single_drug_assay.csv');assert len(assay)==2
save('assay_source_rows.csv',assay)
a=assay[['drug','Gi1_max_pct_SEM','GoA_max_pct_SEM']].copy();a.columns=['Named drug','G-alpha-i1 maximal activation (% DAMGO), mean ± SEM','G-alpha-oA maximal activation (% DAMGO), mean ± SEM']
a.iloc[:,2]=a.iloc[:,2].str.replace(' **','',regex=False)
block('assay.md','### Single-drug receptor function: a separate assay\n\n'+table(a)+'\n\nHuman MOR expressed in HEK293-cell membranes with reconstituted G proteins; each drug was tested individually. Values are maximal activation relative to DAMGO, with SEM, not 95% confidence intervals, Ki values or human respiratory effects. This table omits EC50 columns and the original inferential asterisk because no source hypothesis test is interpreted here; complete transcription including those fields is preserved in assay_source_rows.csv. Do not rank clinical potency or infer a combined response. Named-drug assay evidence does not resolve the withheld ChEMBL stereochemical join. Source: Saidak et al., PMID 16415903, Table 1; saved original PMC HTML, reconstructed by check_context.py.')
# Trace every new derivative to local source and derivation.
trace=[['respiratory_multiplicity.csv','stage04_people.csv: pre_P,pre_B,min_P,min_B; group_results.csv','Drop=100*(1-min/pre); paired t; Holm/BH over six tests','pp; L/min; p/q','Moss PMID35085249; ADZV'],['oud_model_summary.csv; oud_selected_sensitivity.csv','oud_regional_de.csv.gz: region,symbol,adjusted/unadjusted_log2FC,p,FDR','Recompute BH over all genes; compare model hit sets','log2(1+CPM) coefficient; FDR','GSE174409; Seney PMID34380600'],['gene_functions_evidence.csv','context_extension/gene_functions.csv,id_crosswalk.csv; selected_sensitivity','Join by human gene symbol/accession; qualified manual role summary','coefficient; FDR; contextual roles','Saved UniProt/STRING/Reactome receipts'],['assay_source_rows.csv','context_extension/single_drug_assay.csv; saved PMC HTML','Source transcription reconstructed by check_context.py; no pooling','% DAMGO; SEM','Saidak PMID16415903 Table1'],['individual_contrasts.png','stage04_people.csv: ID,group,drop_difference_pp,minimum_difference_L_min','One point per participant; zero reference lines','pp x L/min','Moss cohort; complete pairs'],['database_links.png','identity.csv, structure.csv, context_extension/id_crosswalk.csv,EVIDENCE.md','Typed schematic, NOT a measured causal network','identifiers and evidence types','Stored database receipts']]
save('lineage.csv',pd.DataFrame(trace,columns=['Output','Input columns','Calculation / mapping','Units','Original source']))
if BUILD:
 plt.rcParams.update({'font.size':10,'savefig.dpi':180})
 fig,axes=plt.subplots(1,3,figsize=(12,4.7),sharex=True,sharey=True,layout='constrained')
 for ax,group,color in zip(axes,GROUPS,['#176B8B','#B56827','#5762A6']):
  g=people[people.group==group];ax.axhline(0,color='.45',lw=.8);ax.axvline(0,color='.45',lw=.8)
  ax.scatter(g.drop_difference_pp,g.minimum_difference_L_min,color=color,s=45)
  for _,r in g.iterrows():ax.annotate(str(int(r['Subject Identifier for the Study'])),(r.drop_difference_pp,r.minimum_difference_L_min),xytext=(4,4),textcoords='offset points',fontsize=8)
  n=int(((g.drop_difference_pp>0)&(g.minimum_difference_L_min<0)).sum());assert n=={'Healthy high':5,'Healthy low':3,'Tolerant':4}[group]
  ax.set_title(f'{group}: {len(g)} pairs\nSmaller drop + lower minimum: {n}/{len(g)}');ax.set(xlim=(-17,46),ylim=(-12,15));ax.grid(alpha=.15)
 axes[0].set_ylabel('Minimum: buprenorphine minus placebo (L/min)')
 fig.supxlabel('Additional drop: placebo minus buprenorphine (percentage points)')
 fig.suptitle('Individual paired contrasts: right = smaller drop; down = lower minimum on buprenorphine',fontsize=12)
 fig.savefig(O/'individual_contrasts.png');plt.close(fig)
 fig,ax=plt.subplots(figsize=(12,7));ax.set(xlim=(0,12),ylim=(0,7));ax.axis('off')
 boxes={'f':(1.7,5.9,'Fentanyl\nPubChem 3345'),'b':(1.7,3.9,'Buprenorphine\nPubChem 644073'),'c':(1.7,1.9,'CHEMBL511142\nDirect Ki join WITHHELD'),'p':(5.8,5.9,'PDB 8EF5 / ligand 7V7\nFull ligand key matches'),'r':(5.8,3.9,'Human OPRM1\nUniProt P35372 / Gene 4988'),'k':(10,5.9,'KEGG membership\nhsa04080 / hsa05032'),'g':(10,3.9,'Reactome G-protein context\nGNB2: candidate'),'s':(10,1.9,'STRING selected gene links\nFunctional ≠ direct binding'),'o':(5.8,1.9,'Separate OUD donor RNA\nOPRM1: no adjusted BH hit')}
 for x,y,label in boxes.values():ax.text(x,y,label,ha='center',va='center',fontsize=10,bbox=dict(boxstyle='round,pad=.5',fc='#EDF3F6',ec='#728A96'))
 def edge(a,b,label,color='#356778',style='-'):
  x,y,_=boxes[a];u,v,_=boxes[b];dx,dy=u-x,v-y;frac=min(1.2/abs(dx) if dx else 99,.34/abs(dy) if dy else 99);ax.add_patch(FancyArrowPatch((x+dx*frac,y+dy*frac),(u-dx*frac,v-dy*frac),arrowstyle='-',shrinkA=0,shrinkB=0,lw=1.5,color=color,linestyle=style));ax.text((x+u)/2,(y+v)/2+.18,label,ha='center',fontsize=8,color=color,bbox=dict(fc='white',ec='none',pad=1))
 edge('f','p','structure key');edge('p','r','protein accession');edge('b','r','named-drug literature',style='--');edge('b','c','one stereocentre differs','#B34335',':');edge('r','k','curated membership',style='--');edge('r','g','curated reaction',style='--');edge('o','s','gene / protein IDs',style='--');edge('r','o','same gene, different cohort',style=':')
 ax.set_title('Evidence linkage across databases and separate experiments',fontsize=15,pad=15)
 ax.text(6,.5,'Solid: structure/accession match. Dashed: literature or contextual mapping. Dotted: mismatch or cohort boundary.\nLines are evidence links, not drug effects or causal arrows. No donor-to-respiratory-person mapping.',ha='center',fontsize=10)
 fig.tight_layout();fig.savefig(O/'database_links.png');plt.close(fig)
block('individual_figure.md','### Individual contrasts on two different scales\n\n![Individual paired contrasts](../experiment/enhancement/individual_contrasts.png)\n\nEach labelled point is one of 18 complete pairs, grouped by pretreatment level/tolerance. Horizontal: placebo minus buprenorphine additional drop (pp). Vertical: buprenorphine minus placebo minimum ventilation (L/min). Lower-right points have a smaller percentage drop but lower absolute minimum on buprenorphine: 5/5, 3/5 and 4/8. Tolerant minima were higher in 4, lower in 4, tied in 0. Points are individual observations, not group-mean confidence intervals; zero lines are reference values, not clinical safety thresholds. Visit variation does not identify stable individual sensitivity. Source: stage04_people.csv; PMID 35085249.')
block('database_figure.md','### Traceable evidence links\n\n![Database evidence links](../experiment/enhancement/database_links.png)\n\nThe schematic distinguishes structure/accession matches, literature or curated context, and unresolved identity/cohort boundaries. The mismatch applies to CID 644073 versus CHEMBL511142, not buprenorphine versus the fentanyl ligand. The same gene label across databases does not link individual brain donors to respiratory participants. GNB2 is a Reactome candidate. Detailed STRING channel values, unreturned links and query conditions remain in the accompanying tables. Sources: identity.csv, structure.csv, context_extension/id_crosswalk.csv and EVIDENCE.md. This is an evidence map, not proof of pathway activation or coadministration mechanism.')
print(resp[['group','metric','p','Holm_p_six','BH_q_six']].to_string(index=False));print(sumf.to_string(index=False));print(show.to_string(index=False))
print('BUILD complete' if BUILD else 'PASS: enhanced numerical tables, source transcriptions and captions reproduced; not independent scientific approval.')
