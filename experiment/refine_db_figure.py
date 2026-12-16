"""Reconstruct OPRM1 channel display from stored full STRING pair records. Default read-only."""
from pathlib import Path
import argparse,io
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];O=R/'experiment/enhancement'
p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');build=p.parse_args().build
raw=pd.read_csv(R/'experiment/context_extension/string_all_pairs.csv')
partners=['OGFR','VGF','CHRNB2','ADRA2C','GNB2','GRK2','GRK6'];channels=['nscore','fscore','pscore','ascore','escore','dscore','tscore']
rows=[]
for partner in partners:
 for network in ['functional','physical']:
  q=raw[(raw.network==network)&(((raw.gene_a=='OPRM1')&(raw.gene_b==partner))|((raw.gene_b=='OPRM1')&(raw.gene_a==partner)))]
  assert len(q)==1
  r=q.iloc[0];ret=int(r.returned)
  assert ret in [0,1]
  if ret: assert all(0<=r[x]<=1 for x in ['score',*channels])
  else:assert r[['score',*channels]].isna().all()
  rows.append({'partner':partner,'network':network,'returned':ret,**{x:r[x] for x in ['score',*channels]}})
d=pd.DataFrame(rows);out=O/'oprm1_detail.csv'
if build:d.to_csv(out,index=False)
else:pd.testing.assert_frame_equal(pd.read_csv(out),d,check_dtype=False)
assert d.groupby('network').returned.sum().to_dict()=={'functional':6,'physical':2}
assert d[d.partner=='VGF'].returned.sum()==0
assert d[(d.partner.isin(['GRK2','GRK6']))&(d.network=='physical')].returned.sum()==0
assert d[(d.partner.isin(['OGFR','GNB2']))&(d.network=='physical')].escore.eq(0).all()
if build:
 plt.rcParams.update({'font.size':11,'savefig.dpi':180})
 fig,axes=plt.subplots(2,1,figsize=(9.5,10.5))
 fig.subplots_adjust(left=.13,right=.97,bottom=.18,top=.87,hspace=.65)
 labels=['Combined','Neighbor','Fusion','Co-occur','Coexpr','Experiment','Curated DB','Text mining']
 cmap=plt.colormaps['Blues'].copy();cmap.set_bad('#E1E1E1')
 for ax,net,panel in zip(axes,['functional','physical'],['A','B']):
  df=d[d.network==net].set_index('partner').loc[partners];mat=df[['score',*channels]].to_numpy(float)
  ax.imshow(np.ma.masked_invalid(mat),vmin=0,vmax=1,cmap=cmap,aspect='auto')
  for yy in range(7):
   for xx in range(8):
    val=mat[yy,xx];label='NR' if np.isnan(val) else ('0' if val==0 else f'{val:.3f}')
    ax.text(xx,yy,label,ha='center',va='center',fontsize=10,color='white' if np.isfinite(val) and val>.65 else '#222222')
  ax.axvline(.5,color='#B66A23',lw=2)
  ax.set(xticks=range(8),xticklabels=labels,yticks=range(7),yticklabels=partners,title=f'{panel}. {net.capitalize()} network: combined score | seven source channels')
  plt.setp(ax.get_xticklabels(),rotation=38,ha='right',fontsize=10)
 fig.suptitle('OPRM1 relationships and their evidence channels',fontsize=16,y=.98)
 fig.text(.5,.93,'STRING 12.5 | human 9606 | fixed eight-gene input\nrequired_score = 0 | add_nodes = 0',ha='center',fontsize=11)
 fig.text(.06,.045,'NR (gray): edge not returned. 0: no support in that channel of a returned edge.\nBlue intensity and numeric labels: scores from 0 to 1, not effect sizes, FDR or clinical risk.\nThe combined score (left of orange line) is not the sum of channel scores.\nPhysical-network evidence need not demonstrate direct binary binding.',fontsize=10,linespacing=1.6)
 fig.savefig(O/'oprm1_detail.png');plt.close(fig)
caption='''### OPRM1 network and channel evidence

![OPRM1 detailed STRING evidence](../experiment/enhancement/oprm1_detail.png)

Panels A and B separate functional associations from physical-subnetwork records for seven OPRM1 partners. The first column is the combined network score; the remaining columns retain all seven source channels: neighborhood, fusion, co-occurrence, coexpression, experiments, curated databases and text mining. NR marks an unreturned edge, whereas zero denotes no support in a channel of a returned edge. Both physical OPRM1 edges (OGFR and GNB2) have curated support and zero experimental-channel scores in this extract. GRK2 and GRK6 have no returned physical OPRM1 edge; VGF has neither type. Functional CHRNB2 support includes coexpression and text mining; ADRA2C has text-mining support only. Cell scores are not additive contributions to the combined score. The query scope and interpretive boundaries are specified in the STRING table and mechanistic-context section. Source: saved STRING 12.5 responses reconstructed by check_context.py; string_all_pairs.csv; oprm1_detail.csv. No new database query or independent experimental validation is implied.'''
f=O/'oprm1_detail.md'
if build:f.write_text(caption+'\n',encoding='utf-8')
else:assert f.read_text(encoding='utf-8')==caption+'\n'
print('PASS: 14 OPRM1/network rows; seven channels each; functional 6 returned, physical 2; zeros and missing edges distinguished.')
