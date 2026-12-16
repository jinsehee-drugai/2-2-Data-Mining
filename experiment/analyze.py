"""Offline analysis of one candidate; inputs are sibling data files."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
here=Path(__file__).resolve().parent
data=here.parent/"data"
links=pd.read_csv(data/"target_pathways.csv")
identity=pd.read_csv(data/"identity.csv")
assert len(identity)==2 and identity.CID.is_unique
edges=links.merge(identity[["drug","CID","IDS","InChIKey"]],on=["drug","CID"],validate="many_to_one")
edges.to_csv(here/"linked.csv",index=False)
path_labels={"hsa04080":"Neuroactive ligand–receptor","hsa04727":"GABAergic synapse","hsa05032":"Morphine addiction map"}
fig,ax=plt.subplots(figsize=(7,2.8),layout="constrained")
for i,(drug,group) in enumerate(edges.groupby("drug")):
    ax.text(0,i,drug.capitalize(),va="center")
    ax.text(.32,i,group.gene.iloc[0]+"\n"+group.uniprot.iloc[0],va="center")
    ax.text(.61,i,"\n".join(path_labels[p] for p in group.pathway),va="center")
    for x in [.24,.53]:ax.annotate("",(x+.06,i),(x,i),arrowprops={"arrowstyle":"->","color":"#467a78"})
ax.set(xlim=(-.02,1.04),ylim=(1.6,-.55));ax.axis("off")
ax.set_title("Selected human targets and curated pathway memberships",loc="left")
fig.savefig(here/"pathways.png",dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4),layout="constrained")
df=pd.read_excel(data/"adzv.xlsx")
arm="By-Treatment Analysis Group 2"
df=df[(df.iloc[:,1]=="Y") & (df["Parameter Code"]=="FNVENT10") & df["Analysis Timepoint"].str.startswith("2 ",na=False)].copy()
df["group"]=np.where(df["Study Part"]=="PART B","Tolerant",df[arm].str[-1].map({"L":"Healthy low","H":"Healthy high"}))
df["arm"]=np.where(df[arm].str.startswith("PLA"),"P","B")
keys=["group","Subject Identifier for the Study"]
wide=df.pivot(index=keys,columns="arm",values=["Baseline Value","Analysis Value"]).dropna()
drop=100*(1-wide["Analysis Value"]/wide["Baseline Value"])
delta=(drop.P-drop.B).rename("drop_difference_pp")
post=(wide["Analysis Value"].B-wide["Analysis Value"].P).rename("minimum_difference_L_min")
people=pd.concat([delta,post],axis=1).reset_index()
people.to_csv(here/"people.csv",index=False)
stats=[]
for i,(group,r) in enumerate(people.groupby("group")):
    for metric in [delta.name,post.name]:
        v=r[metric];lo,hi=t.interval(.95,len(v)-1,loc=v.mean(),scale=v.sem())
        stats.append(dict(group=group,metric=metric,n=len(v),mean=v.mean(),low=lo,high=hi))
    ax.scatter(np.linspace(i-.10,i+.10,len(r)),r[delta.name],color="#18776d")
    ax.scatter(i,r[delta.name].mean(),marker="_",s=360,color="black")
s=pd.DataFrame(stats);s.to_csv(here/"group_results.csv",index=False)
assert np.allclose(s[s.metric==delta.name]["mean"],[25.66,6.31,29.92],atol=.02)
ax.set(xticks=range(3),xticklabels=sorted(people.group.unique()),ylabel="Smaller additional drop on buprenorphine (pp)")
ax.axhline(0,color="gray",lw=.8);ax.set_title("First fentanyl challenge • one point per paired participant")
result="PMID 35085249. Values are paired summaries from derived records, not waveforms. Positive pp means smaller additional decrease. Baselines differ; order fixed in tolerant group. Do not infer final safety or identify receptor competition. PMID 35316224 reuses this cohort.\n"+s.round(2).to_csv(index=False)
fig.savefig(here/"endpoint.png",dpi=170);plt.close(fig)
(here/"results.txt").write_text(result+"\n",encoding="utf-8")

