"""First-challenge visit pairs and a separate published withdrawal case series."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "experiment"
parser = argparse.ArgumentParser()
parser.add_argument("--save", action="store_true")
save = parser.parse_args().save

def artifact(name, frame):
    path = OUT / name
    if save:
        frame.to_csv(path, index=False)
    else:
        pd.testing.assert_frame_equal(frame.reset_index(drop=True).rename_axis(columns=None), pd.read_csv(path),
                                      check_dtype=False, rtol=1e-10, atol=1e-10)

subject = "Subject Identifier for the Study"
d = pd.read_excel(DATA / "adzv.xlsx")
d = d.loc[d["PD Population Flag"].eq("Y") & d["Parameter Code"].eq("FNVENT10")
          & d["Analysis Timepoint"].str.startswith("2 ", na=False)].copy()
label = d["By-Treatment Analysis Group 2"]
assert label.str.fullmatch("(PLA|BUP)FEN[LMH]").all()
d["arm"] = label.str[:3].map({"PLA": "P", "BUP": "B"})
d["group"] = label.str[-1].map({"L": "Healthy low", "H": "Healthy high"})
d.loc[d["Study Part"].eq("PART B"), "group"] = "Tolerant"
assert d["group"].notna().all()
visits = d.pivot(index=["group", subject], columns="arm", values=["Baseline Value", "Analysis Value"])
pairs = visits.dropna().copy()
print("Available first-challenge IDs by group, then complete paired IDs:")
print(pd.concat([visits.groupby(level=0).size(), pairs.groupby(level=0).size()], axis=1).to_string())
base, minimum = pairs["Baseline Value"], pairs["Analysis Value"]
assert (base > 0).all().all() and (minimum >= 0).all().all()
drop = 100 * (1 - minimum / base)
people = pd.concat([base.add_prefix("pre_"), drop.add_prefix("drop_pct_"),
                    minimum.add_prefix("min_")], axis=1)
people["drop_difference_pp"] = drop.P - drop.B
people["minimum_difference_L_min"] = minimum.B - minimum.P
people["discordant"] = people.drop_difference_pp * people.minimum_difference_L_min < 0
ref = pd.read_csv(OUT / "people.csv").set_index(["group", subject]).sort_index()
pd.testing.assert_frame_equal(people[ref.columns], ref, check_names=False)
assert len(people) == people.index.get_level_values(1).nunique() == 18
artifact("stage04_people.csv", people.reset_index())

means = people.groupby(level=0).mean()[["pre_P","pre_B","drop_pct_P","drop_pct_B","min_P","min_B"]]
counts = []
for group, rows in people.groupby(level=0):
    a, b = rows.drop_difference_pp, rows.minimum_difference_L_min
    counts.append(dict(group=group, n=len(rows), smaller_drop_B=int((a>0).sum()),
                       higher_min_B=int((b>0).sum()), smaller_drop_lower_min_B=int(((a>0)&(b<0)).sum()),
                       larger_drop_higher_min_B=int(((a<0)&(b>0)).sum()),
                       discordant=int(rows.discordant.sum()), ties=int(((a==0)|(b==0)).sum()),
                       drop_low_pp=a.min(), drop_high_pp=a.max(),
                       min_diff_low=b.min(), min_diff_high=b.max()))
counts = pd.DataFrame(counts).set_index("group")
artifact("stage04_groups.csv", means.join(counts).reset_index())
metric_labels = {
    "drop_difference_pp": "Additional drop (placebo minus buprenorphine, pp)",
    "minimum_difference_L_min": "Minimum ventilation (buprenorphine minus placebo, L/min)",
}
contrasts = []
for group, rows in people.groupby(level=0):
    for metric in metric_labels:
        values = rows[metric]
        low, high = t.interval(0.95, len(values) - 1, loc=values.mean(), scale=values.sem())
        contrasts.append(dict(group=group, metric=metric, n=len(values),
                              mean=values.mean(), low=low, high=high))

intervals = pd.DataFrame(contrasts)
keys = ["group", "metric"]
saved = pd.read_csv(OUT / "group_results.csv").set_index(keys).sort_index()
pd.testing.assert_frame_equal(intervals.set_index(keys).sort_index(), saved,
                              check_exact=False, rtol=1e-10, atol=1e-10)

print("P = placebo pretreatment followed by fentanyl. B = buprenorphine pretreatment followed by fentanyl.")
print("VISIT_TABLE")
print("Visit order: placebo / buprenorphine")
for row in means.join(counts).itertuples():
    print(f"{row.Index} (n={row.n})")
    print(f"  Baseline (L/min): {row.pre_P:.2f} / {row.pre_B:.2f}")
    print(f"  Additional drop (%): {row.drop_pct_P:.2f} / {row.drop_pct_B:.2f}")
    print(f"  Minimum (L/min): {row.min_P:.2f} / {row.min_B:.2f}")
    print(f"  Smaller drop AND lower minimum on buprenorphine: {row.smaller_drop_lower_min_B}/{row.n}")

print("CONTRAST_TABLE")
for row in intervals.itertuples():
    print(f"{row.group}: {metric_labels[row.metric]}")
    print(f"  Mean: {row.mean:.2f}")
    print(f"  Nominal 95% t CI: [{row.low:.2f}, {row.high:.2f}]")

print("VISIT_CONCLUSIONS")
for group, rows in people.groupby(level=0):
    for endpoint, prefix, unit, direction in [
        ("additional percentage drop", "drop_pct", "%", "smaller"),
        ("minimum ventilation", "min", " L/min", "higher"),
    ]:
        placebo = rows[f"{prefix}_P"].mean()
        bup = rows[f"{prefix}_B"].mean()
        visits = [(placebo, "placebo"), (bup, "buprenorphine")]
        if placebo == bup:
            print(f"{group}: mean {endpoint} was equal on both visits ({placebo:.2f}{unit}).")
            continue
        first, second = sorted(visits, reverse=(direction == "higher"))
        print(f"{group}: mean {endpoint} was {direction} on the {first[1]} visit "
              f"({first[0]:.2f}{unit}) than on the {second[1]} visit ({second[0]:.2f}{unit}).")

tolerant = people.loc["Tolerant"]
min_diff = tolerant.minimum_difference_L_min
print("PARTICIPANT_CONCLUSION")
print(f"On the buprenorphine visit compared with placebo, "
      f"{(tolerant.drop_difference_pp > 0).sum()} of {len(tolerant)} opioid-tolerant participants "
      f"had a smaller additional percentage drop. Minimum ventilation was lower for "
      f"{(min_diff < 0).sum()}, higher for {(min_diff > 0).sum()}, and tied for {(min_diff == 0).sum()}.")

cases = pd.read_csv(DATA / "withdrawal_cases_table2.csv", dtype={"peak_COWS":str})
assert cases["case"].is_unique and len(cases)==9
bound = cases.peak_COWS.str.startswith(">")
limit = pd.to_numeric(cases.peak_COWS.str.removeprefix(">")) - cases.baseline_COWS
cases["exact_change"] = limit.where(~bound)
cases["strict_lower_bound"] = limit.where(bound)
assert bound.sum()==1 and cases.exact_change.count()==8
np.testing.assert_allclose(cases.exact_change, pd.read_csv(OUT / "withdrawal_change.csv").exact_change, equal_nan=True)
artifact("stage04_withdrawal.csv", cases)
print("WITHDRAWAL (separate cohort; enrolled denominator from Table 1)")
for row in cases.itertuples(index=False):
    print(f"Case {row.case}: baseline {row.baseline_COWS}, peak {row.peak_COWS}")
    if pd.isna(row.exact_change):
        lower = int(row.strict_lower_bound)
        print(f"  Change: >{lower} (at least {lower + 1} COWS points); exact unknown")
    else:
        print(f"  Exact change: +{int(row.exact_change)} COWS points")
print(f"Cases/enrolled: {len(cases)}/1200; arithmetic percentage {100*len(cases)/1200:.2f}%")
print("PASS: paired records, six group intervals and withdrawal changes checked.")
