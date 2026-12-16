"""Rebuild secondary, descriptive findings from the distributed data snapshots."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
e=Path(__file__).resolve().parent
d=e.parent/"data"
fig,ax=plt.subplots(figsize=(7.4,3.6),layout="constrained")
cases=pd.read_csv(d/"withdrawal_cases_table2.csv",dtype={"peak_COWS":str})
peak=pd.to_numeric(cases.peak_COWS,errors="coerce")
cases["exact_change"]=peak-cases.baseline_COWS
cases.to_csv(e/"withdrawal_change.csv",index=False)
assert len(cases)==9 and peak.isna().sum()==1 and cases.loc[peak.isna(),"peak_COWS"].item()==">30"
for _,r in cases.iterrows():
    lower=str(r.peak_COWS).startswith(">")
    y=float(str(r.peak_COWS).lstrip(">"))
    ax.plot([r["case"],r["case"]],[r.baseline_COWS,y],color="#8ca9ac")
    ax.scatter(r["case"],r.baseline_COWS,color="#147675")
    ax.scatter(r["case"],y,marker="^" if lower else "s",color="#ae5735")
ax.set(xlabel="Published withdrawal case",ylabel="Withdrawal score (COWS)",xticks=cases["case"],title="Baseline (circles) and peak (squares); triangle = lower bound")
msg=f"OUD treatment cohort: 9 precipitated withdrawal cases among 1,200 total participants; all 9 cases tested positive for fentanyl. Table 2: {peak.count()} exact paired COWS changes, range {cases.exact_change.min():.0f} to {cases.exact_change.max():.0f} points. Ninth baseline 29, peak >30; no exact change. Describe case severity, not predictors or comparative risk. Separate people/endpoint from respiratory experiment. https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2802898"
fig.savefig(e/"secondary.png",dpi=160);plt.close(fig)
(e/"secondary.txt").write_text(msg+"\n",encoding="utf-8")

