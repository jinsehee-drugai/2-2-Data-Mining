"""Exploratory BH correction for one defined family: first-challenge drop contrasts in three strata."""
from pathlib import Path
import pandas as pd
from scipy.stats import ttest_1samp,false_discovery_control
p=Path(__file__).resolve().parent
people=pd.read_csv(p/"people.csv")
rows=[]
for group,frame in people.groupby("group"):
    v=frame.drop_difference_pp
    rows.append(dict(group=group,n=len(v),mean_pp=v.mean(),min_pp=v.min(),max_pp=v.max(),positive=(v>0).sum(),paired_p=ttest_1samp(v,0).pvalue))
s=pd.DataFrame(rows);s["BH_q_three_strata"]=false_discovery_control(s.paired_p)
s.to_csv(p/"exploratory_BH.csv",index=False)

