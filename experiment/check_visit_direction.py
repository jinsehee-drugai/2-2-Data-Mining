"""Read-only check of the two visit conditions used in step 1."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

sys.stdout.reconfigure(encoding="utf-8")
root = Path(__file__).resolve().parents[1]
records = pd.read_excel(root / "data/adzv.xlsx")
arm = "By-Treatment Analysis Group 2"
subject = "Subject Identifier for the Study"
visits = records.loc[
    records.iloc[:, 1].eq("Y")
    & records["Parameter Code"].eq("FNVENT10")
    & records["Analysis Timepoint"].str.startswith("2 ", na=False)
    & records["Study Part"].ne("PART B")
    & records[arm].str.endswith("H", na=False)
].copy()
visit_names = visits[arm].str[:3].map({"PLA": "placebo", "BUP": "buprenorphine"})
assert visit_names.notna().all(), "Unrecognized pretreatment code"
visits["condition"] = visit_names
wide = visits.pivot(index=subject, columns="condition", values=["Baseline Value", "Analysis Value"]).dropna()
minimum = wide["Analysis Value"]
drop = 100 * (1 - minimum / wide["Baseline Value"])
people = pd.read_csv(root / "experiment/people.csv").query("group == 'Healthy high'").set_index(subject)
people = people.sort_index()
assert wide.index.equals(people.index)
np.testing.assert_allclose(drop.placebo - drop.buprenorphine, people.drop_difference_pp)
np.testing.assert_allclose(minimum.buprenorphine - minimum.placebo, people.minimum_difference_L_min)
print("n =", len(wide))
print("Pre-challenge mean ventilation (L/min):", wide["Baseline Value"].mean().to_dict())
print("Participant paired differences (first fentanyl challenge):")
print(people[["drop_difference_pp", "minimum_difference_L_min"]].round(5).to_string())
print("Observed drop difference range (pp):", people.drop_difference_pp.min(), people.drop_difference_pp.max())
stored = pd.read_csv(root / "experiment/group_results.csv").query("group == 'Healthy high'").set_index("metric")
assert people.index.is_unique and not people.isna().any().any()
print("Participant IDs:", people.index.tolist(), "no duplicate IDs or missing differences")
labels = {"drop_difference_pp": "Additional drop (placebo minus buprenorphine, percentage points)", "minimum_difference_L_min": "Minimum ventilation (buprenorphine minus placebo, L/min)"}
table = [
    "| Outcome (first 10 min) | Statistic | Recalculated | Saved |",
    "|---|---|---:|---:|",
]
for metric, values in people[["drop_difference_pp", "minimum_difference_L_min"]].items():
    low, high = t.interval(.95, len(values) - 1, loc=values.mean(), scale=values.sem())
    computed = [len(values), values.mean(), low, high]
    saved = stored.loc[metric, ["n", "mean", "low", "high"]].tolist()
    np.testing.assert_allclose(computed, saved, rtol=1e-12, atol=1e-12)
    n_saved, mean_saved, low_saved, high_saved = saved
    label = labels[metric]
    table.extend([
        f"| {label} | n | {len(values)} | {int(n_saved)} |",
        f"| {label} | Mean | {values.mean():.5f} | {mean_saved:.5f} |",
        f"| {label} | 95% t CI | [{low:.5f}, {high:.5f}] | [{low_saved:.5f}, {high_saved:.5f}] |",
    ])
    print(metric, end=" ")
    print("positive, negative, zero:", (values > 0).sum(), (values < 0).sum(), (values == 0).sum())
print("P = placebo pretreatment followed by fentanyl. B = buprenorphine pretreatment followed by fentanyl.")
print("RESP_TABLE")
print("\n".join(table))
print("VISIT_CONCLUSIONS")
for endpoint, values, comparison, unit in [
    ("additional percentage drop", drop, "smaller", "%"),
    ("minimum ventilation", minimum, "higher", " L/min"),
]:
    means = values.mean()
    lower, higher = means.idxmin(), means.idxmax()
    if lower == higher:
        print(f"Within 10 minutes after the first fentanyl challenge, mean {endpoint} "
              f"was equal on both visits ({means[lower]:.2f}{unit}).")
        continue
    first, second = (lower, higher) if comparison == "smaller" else (higher, lower)
    print(f"Within 10 minutes after the first fentanyl challenge, mean {endpoint} was "
          f"{comparison} on the {first} visit ({means[first]:.2f}{unit}) "
          f"than on the {second} visit ({means[second]:.2f}{unit}).")
print("PASS")

