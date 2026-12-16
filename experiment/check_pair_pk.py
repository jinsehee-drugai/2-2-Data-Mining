"""Offline exploratory paired comparison of first-challenge fentanyl partial AUC."""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

root = Path(__file__).resolve().parents[1]
args = argparse.ArgumentParser()
args.add_argument("--save", action="store_true", help="Regenerate the two derived CSV files.")
save = args.parse_args().save
pc = pd.read_excel(root / "data/adpc.xlsx")
pp = pd.read_excel(root / "data/adpp.xlsx")
subject = "Subject Identifier for the Study"
arm = "By-Treatment Analysis Group"
minute = "Expected Time Point"
dose = "Fentanyl Dose at the time point (mg)"
value = "Analysis Value"
times = [122, 125, 130, 135, 140, 150]
first = pc.loc[pc["Parameter Code"].eq("FENTANYL") & pc[minute].isin(times)].copy()
first["visit"] = np.where(first[arm].eq("PLAFEN"), "placebo", "buprenorphine")
assert set(first[arm].unique()) <= {"PLAFEN","BUPFENL","BUPFENM","BUPFENH"}
visits = []
for (part, who, visit), group in first.groupby(["Study Part", subject, "visit"]):
    group = group.sort_values(minute)
    complete = group[minute].tolist() == times and group[value].notna().all()
    assert group[dose].nunique() == 1
    auc = np.trapezoid(group[value], group[minute]) if complete else np.nan
    visits.append((part, who, visit, group["PK Evaluable Population Flag"].eq("Y").all(), group[dose].iloc[0], auc))
v = pd.DataFrame(visits, columns=["part","id","visit","evaluable","dose","auc"])
wide = v.pivot(index=["part","id"], columns="visit", values=["evaluable","dose","auc"])
audit = wide["auc"].copy()
audit.columns = ["pAUC_" + c for c in audit.columns]
audit["status"] = "included"
audit.loc[wide["dose"].nunique(axis=1) > 1,"status"] = "unequal_recorded_dose"
audit.loc[wide["auc"].isna().any(axis=1),"status"] = "missing_visit_or_incomplete_window"
audit.loc[wide["evaluable"].eq(False).any(axis=1),"status"] = "PK_not_evaluable"
results = []
for part, group in audit.query("status == 'included'").groupby(level="part"):
    log_ratio = np.log(group.pAUC_buprenorphine.astype(float) / group.pAUC_placebo.astype(float))
    lo, hi = stats.t.interval(.95, len(group)-1, loc=log_ratio.mean(), scale=stats.sem(log_ratio))
    results.append((part,len(group),group.pAUC_placebo.mean(),group.pAUC_buprenorphine.mean(),np.exp(log_ratio.mean()),np.exp(lo),np.exp(hi),stats.ttest_1samp(log_ratio,0).pvalue))
out = pd.DataFrame(results,columns=["part","n","mean_pAUC_placebo","mean_pAUC_buprenorphine","geomean_paired_ratio","CI95_low","CI95_high","nominal_p"])
if save:
    audit.to_csv(root/"experiment/pk_first_pairs.csv")
    out.to_csv(root/"experiment/pk_first_summary.csv", index=False)
else:
    expected = pd.read_csv(root/"experiment/pk_first_summary.csv")
    pd.testing.assert_frame_equal(expected,out,rtol=1e-10,atol=1e-12)

# The optional third period is buprenorphine alone (JCI Methods and Table 1).
# ADPP contains the authors' visit-level Cavg, not a project-reconstructed AUC.
reverse_source = pp.loc[
    pp["Parameter Code"].eq("BCAVGINT") & pp["Study Part"].eq("PART A")
    & pp["PK Evaluable Population Flag"].eq("Y") & pp["Exclude this value"].isna()
    & pp[arm].isin(["BUPFENL", "BUPFENH", "BUP3FENL", "BUP3FENH"])
].copy()
reverse_source["visit"] = np.where(reverse_source[arm].str.startswith("BUP3"), "alone", "combination")
reverse = reverse_source.pivot(index=subject, columns="visit", values=value).dropna().copy()
dose_b = "BUP/Placebo Dose at the time point (mg)"
for who in reverse.index:
    records = reverse_source.loc[reverse_source[subject].eq(who)].set_index("visit")
    single, combo = records.loc["alone", arm], records.loc["combination", arm]
    assert single.replace("3", "") == combo
    rows = pc.loc[pc[subject].eq(who) & pc["Parameter Code"].eq("BUPRENOR")]
    profile = rows[rows[arm].isin([single, combo])].pivot(index=minute, columns=arm, values=dose_b)
    reverse.loc[who, "missing_profile_timepoints"] = int(profile.isna().any(axis=1).sum())
    assert rows.loc[rows[arm].eq(single), dose].isna().all()
    reverse.loc[who, "equal_at_shared_recorded_times"] = bool(profile.dropna()[single].eq(profile.dropna()[combo]).all())
log_reverse = np.log(reverse.combination / reverse.alone)
ci = stats.t.interval(.95, len(reverse)-1, loc=log_reverse.mean(), scale=stats.sem(log_reverse))
res = pd.DataFrame([{
    "n": len(reverse), "mean_Cavg_alone": reverse.alone.mean(),
    "mean_Cavg_combination": reverse.combination.mean(), "geomean_paired_ratio": np.exp(log_reverse.mean()),
    "CI95_low": np.exp(ci[0]), "CI95_high": np.exp(ci[1]), "nominal_p": stats.ttest_1samp(log_reverse, 0).pvalue,
    "equal_at_shared_times_n": int(reverse.equal_at_shared_recorded_times.sum())
}])
for name, table in [("pk_reverse_pairs", reverse.reset_index()), ("pk_reverse_summary", res)]:
    path = root / "experiment" / (name + ".csv")
    if save:
        table.to_csv(path, index=False)
    else:
        pd.testing.assert_frame_equal(pd.read_csv(path), table, check_dtype=False, check_names=False, rtol=1e-10, atol=1e-12)
if not save:
    pd.testing.assert_frame_equal(pd.read_csv(root / "experiment/pk_first_pairs.csv"), audit.reset_index(), check_dtype=False, rtol=1e-10, atol=1e-12)
    sys.stdout.reconfigure(encoding="utf-8")
    print("PK_TABLE")
    print("| Analyte and population | n | Window | Numerator / denominator visit | Paired ratio | Lower 95% CI | Upper 95% CI | Assessment |")
    print("|---|---:|---|---|---:|---:|---:|---|")
    by_part = out.set_index("part")
    fentanyl_window = "2–30 min after first fentanyl challenge"
    placebo_visit = "placebo pretreatment plus fentanyl"
    rows = [
        ("Fentanyl, healthy (partial AUC)", fentanyl_window, placebo_visit, by_part.loc["PART A"]),
        ("Fentanyl, opioid-tolerant (partial AUC)", fentanyl_window, placebo_visit, by_part.loc["PART B"]),
        ("Buprenorphine, healthy (Cavg)", "120–360 min after infusion start", "buprenorphine alone (optional third visit)", res.iloc[0]),
    ]
    for label, window, control, result in rows:
        includes_one = result.CI95_low <= 1 <= result.CI95_high
        verdict = "② No clear difference" if includes_one else "① Exposure difference in exploratory comparison"
        print(f"| {label} | {int(result.n)} | {window} | buprenorphine plus fentanyl ÷ {control} | "
              f"{result.geomean_paired_ratio:.3f} | {result.CI95_low:.3f} | {result.CI95_high:.3f} | {verdict} |")
    print("PASS: both directions, saved paired records and summaries reproduced. Enzyme interaction untested.")
