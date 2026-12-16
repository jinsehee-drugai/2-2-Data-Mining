"""Build the stage 5 exhibits offline. The default checks them without writing."""
import argparse
import sys
from io import BytesIO
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
from scipy.stats import t

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
EXP = ROOT / "experiment"
parser = argparse.ArgumentParser()
parser.add_argument("--build", action="store_true", help="regenerate stage 5 exhibits")
build = parser.parse_args().build
blue, orange, ink = "#20668a", "#a94c19", "#182f3a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.labelcolor": ink, "text.color": ink})

def figure_output(fig, name):
    path = EXP / name
    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=170, facecolor="white")
    plt.close(fig)
    if build:
        path.write_bytes(buffer.getvalue())
    else:
        buffer.seek(0)
        rendered = plt.imread(buffer, format="png")
        saved = plt.imread(path)
        assert rendered.shape == saved.shape, name
        # Permit small rasterizer differences. Numerical checks below are independent.
        assert np.abs(rendered - saved).mean() < .008, name

people = pd.read_csv(EXP / "stage04_people.csv")
assert len(people) == people["Subject Identifier for the Study"].nunique() == 18
reference = pd.read_csv(EXP / "group_results.csv").set_index(["group", "metric"])
groups = ["Healthy high", "Healthy low", "Tolerant"]
assert set(people.group) == set(groups)
rows = [
    ("Pre-challenge ventilation", "L/min", "pre", 1),
    ("Additional drop", "%", "drop_pct", -1),
    ("Minimum ventilation", "L/min", "min", 1),
]
for arm in ["P","B"]:
    np.testing.assert_allclose(people["drop_pct_"+arm],
                               100*(1-people["min_"+arm]/people["pre_"+arm]))
fig, axes = plt.subplots(3, 3, figsize=(10.2, 9.5), sharey="row")
fig.subplots_adjust(left=.092, right=.98, top=.855, bottom=.15, wspace=.20, hspace=.82)
fig.text(.045,.963,"Ventilation before and after the first fentanyl challenge", fontsize=17, weight="bold")
fig.text(.045,.925,"Each line joins one participant’s two visits. Labels below panels give mean paired differences and nominal 95% t intervals.",fontsize=10)
resp_lines = []
for col, group in enumerate(groups):
    g = people.loc[people.group.eq(group)]
    mismatch = ((g.drop_pct_B < g.drop_pct_P) & (g.min_B < g.min_P)).sum()
    axes[0,col].set_title(f"{group}  (n = {len(g)})",fontsize=13, weight="bold", pad=10)
    resp_lines.append(f"{group} ({len(g)} pairs): smaller drop AND lower minimum on buprenorphine {mismatch}/{len(g)}.")
    for row, (label, unit, prefix, sign) in enumerate(rows):
        ax = axes[row,col]
        p, b = g[prefix+"_P"], g[prefix+"_B"]
        delta = sign*(b-p)
        mean = delta.mean()
        lo, hi = t.interval(.95, len(g)-1, loc=mean, scale=delta.sem())
        if row:
            metric = ["drop_difference_pp","minimum_difference_L_min"][row-1]
            np.testing.assert_allclose(delta,g[metric])
            np.testing.assert_allclose([mean,lo,hi],reference.loc[(group,metric),["mean","low","high"]])
        resp_lines.append(f"  {label}: placebo {p.mean():.2f}; buprenorphine {b.mean():.2f}; "
                          f"paired contrast ({'placebo minus buprenorphine, pp' if row == 1 else 'buprenorphine minus placebo, L/min'}): {mean:+.2f} [{lo:.2f}, {hi:.2f}]")
        ax.plot([0,1], np.vstack([p,b]), c="#96a8b0", lw=1.0, zorder=1)
        ax.scatter(np.zeros(len(g)),p,color=blue,s=22,zorder=2)
        ax.scatter(np.ones(len(g)),b,color=orange,s=22,marker="s",zorder=2)
        ax.set(xlim=(-.20,1.20),xticks=[0,1],xticklabels=["placebo","buprenorphine"])
        limits = people[[prefix+"_P", prefix+"_B"]].to_numpy()
        padding = .06 * np.ptp(limits)
        ax.set_ylim(min(0, limits.min()) - padding, limits.max() + padding)
        ax.grid(axis="y",alpha=.14)
        ax.tick_params(labelsize=9)
        if col==0:
            ax.set_ylabel(f"{label}\n({unit})")
        ax.text(.5,-.29,f"{mean:+.2f}  [{lo:.2f}, {hi:.2f}]",
                transform=ax.transAxes,ha="center",fontsize=10,weight="bold")
fig.text(.045,.066,"Differences: ventilation = buprenorphine minus placebo (L/min); additional drop = placebo minus buprenorphine (percentage points).",fontsize=9)
fig.text(.045,.040,"Baseline follows pretreatment. Minimum is the nadir within 10 minutes. Percentages use each participant’s own visit baseline.",fontsize=9)
figure_output(fig, "stage05_respiration.png")

de = pd.read_csv(EXP / "oud_regional_de.csv.gz")
overlap = pd.read_csv(EXP / "oud_pathway_overlap.csv")
focus = pd.read_csv(EXP / "oud_endpoint_overlap.csv")
regions = ["DLPFC","NAC"]
hit_ids = set()
for rec in overlap.itertuples():
    ids = [] if pd.isna(rec.overlap_ensembl) else rec.overlap_ensembl.split(";")
    subset = de[de.region.eq(rec.region) & de.ensembl.isin(ids)]
    assert len(subset) == rec.BH_hits == len(ids) and subset.adjusted_FDR.lt(.05).all()
    hit_ids.update(ids)
selected = de[de.symbol.eq("OPRM1") | de.ensembl.isin(hit_ids)].set_index(["region","symbol"])
genes = ["OPRM1"] + sorted(set(selected.index.get_level_values("symbol")) - {"OPRM1"})
assert len(genes)==8
fig, ax = plt.subplots(figsize=(8.2,5.1))
fig.subplots_adjust(left=.14,right=.95,top=.72,bottom=.24)
fig.text(.06,.93,"Brain RNA in OUD donors and controls",fontsize=17,weight="bold")
fig.text(.06,.86,"Drug target OPRM1 and all other BH hits in the two selected KEGG maps, in either region.",fontsize=10)
for region,offset,color,marker in zip(regions,[-.14,.14],[blue,orange],["o","s"]):
    r = selected.loc[region].loc[genes]
    y = np.arange(len(genes))+offset
    sig = r.adjusted_FDR.lt(.05)
    for mask,fill in [(sig,color),(~sig,"white")]:
        ax.scatter(r.adjusted_log2FC[mask],y[mask],s=45,marker=marker,
                   facecolors=fill,edgecolors=color,zorder=3,linewidths=1.5)
    target = focus.query("region == @region and symbol == 'OPRM1'").iloc[0]
    np.testing.assert_allclose(r.loc["OPRM1",["adjusted_log2FC","adjusted_FDR"]].astype(float),
                               [target.adjusted_log2FC,target.adjusted_FDR])
ax.set(yticks=np.arange(len(genes)),yticklabels=genes,xlabel="Adjusted difference in log₂(1 + CPM), OUD minus control")
ax.invert_yaxis()
ax.axvline(0,lw=.8,color=ink)
ax.grid(axis="y",alpha=.12)
ax.legend(handles=[Line2D([],[],marker=m,color=c,ls="none",label=l)
                   for m,c,l in [("o",blue,"DLPFC"),("s",orange,"Nucleus accumbens")]],
          loc="lower left",bbox_to_anchor=(0,1),ncol=2,frameon=False)
fig.text(.06,.09,"Filled = regional BH FDR < 0.05. Genes other than OPRM1 were selected by significance.",fontsize=9)
fig.text(.06,.045,"Both regions: 20 OUD donors who died of overdose and 20 controls who died of other causes.",fontsize=9)
figure_output(fig,"stage05_oud.png")

identity = pd.read_csv(DATA/"identity.csv").set_index("drug")
targets = pd.read_csv(DATA/"target_pathways.csv").merge(identity.reset_index()[["drug","CID"]],on=["drug","CID"],validate="many_to_one")
structure = pd.read_csv(DATA/"structure.csv").iloc[0]
assert structure.key == identity.loc["fentanyl","InChIKey"]
assert set(targets.ncbi_gene)=={4988}
assert set(targets.uniprot)=={structure.uniprot} and set(targets.gene)=={"OPRM1"}
coverage = pd.read_csv(DATA/"assay_coverage.csv").set_index("drug")
activity = pd.read_csv(DATA/"activity.csv").query("drug == 'fentanyl'")
ki = activity.value.dropna()
assert len(activity)==coverage.loc["fentanyl","matched"] and coverage.loc["buprenorphine","matched"]==0
assert activity.units.eq("nM").all() and set(targets.pathway)=={"hsa04080","hsa05032"}
cases = pd.read_csv(DATA/"withdrawal_cases_table2.csv")
bound = cases.peak_COWS.str.startswith(">")
change = pd.to_numeric(cases.peak_COWS.str.removeprefix(">"))-cases.baseline_COWS
saved = pd.read_csv(EXP/"stage04_withdrawal.csv").set_index("case").loc[cases["case"]]
np.testing.assert_allclose(change.where(~bound),saved.exact_change,equal_nan=True)
np.testing.assert_allclose(change.where(bound),saved.strict_lower_bound,equal_nan=True)
tables = [
    "# Stage 5 evidence tables", "",
    "## Table 1. Chemical identity, binding and pathway membership", "",
    "| Record | Observed or curated link | Interpretation |","|---|---|---|",
    f"| Fentanyl, CID {identity.loc['fentanyl','CID']} | PDB {structure.pdb}, ligand {structure.ligand}, human {structure.uniprot}; full ligand key matches PubChem | Single-ligand structure |",
    f"| Fentanyl, ChEMBL | {len(activity)} selected records; {len(ki)} numeric Ki values ({ki.min():g}–{ki.max():g} nM); activity {activity.loc[activity.value.isna(),'activity'].item()} missing | Conditions differ across records |",
    f"| Buprenorphine, CID {identity.loc['buprenorphine','CID']} | CHEMBL511142 differs at one specified stereocentre | Direct Ki join withheld; retain named-drug receptor evidence |",
    "| Human OPRM1 | UniProt P35372 → NCBI Gene 4988 → KEGG hsa04080, hsa05032 | Curated membership; competition magnitude remains unresolved |",
    "", "## Table 2. Withdrawal in the separate emergency department cohort","",
    "9 adjudicated cases among 1,200 enrolled (0.75% by arithmetic). The authors reported 0.76% (95% CI 0.35–1.43%). All nine cases were fentanyl-positive.","",
    "| Case | Baseline COWS | Peak COWS | Increase (points) |","|---:|---:|---:|---:|",
]
for i,r in cases.iterrows():
    label = f">{change[i]} (at least {change[i]+1}; exact unknown)" if bound[i] else f"+{change[i]}"
    tables.append(f"| {r['case']} | {r.baseline_COWS} | {r.peak_COWS} | {label} |")
tables += ["","These selected cases describe severity after treatment initiation. They do not estimate an individual risk or a two-drug interaction beyond single-agent effects.",""]
content = "\n".join(tables)
path = EXP/"stage05_evidence_tables.md"
if build:
    path.write_text(content,encoding="utf-8")
else:
    assert path.read_text(encoding="utf-8")==content
print("\n".join(resp_lines))
print(overlap[["region","KEGG","BH_hits","tested"]].to_string(index=False))
print("FIGURE_1_KEY")
print("Each point is one participant’s value for one endpoint at one visit. Each line joins that participant’s placebo and buprenorphine visits. Below each panel are the mean paired difference and its nominal 95% t confidence interval.")
print("Source: [Moss et al., Table 3 and associated data](https://doi.org/10.1371/journal.pone.0256752).")
print("FIGURE_1_VISIT_VALUES")
for group, g in people.groupby("group", sort=False):
    print(f"{group}: pre-challenge ventilation placebo {g.pre_P.mean():.2f} L/min versus buprenorphine {g.pre_B.mean():.2f} L/min; additional drop buprenorphine {g.drop_pct_B.mean():.2f}% versus placebo {g.drop_pct_P.mean():.2f}%; minimum ventilation buprenorphine {g.min_B.mean():.2f} L/min versus placebo {g.min_P.mean():.2f} L/min.")
print("FIGURE_1_TOLERANT_COUNTS")
tolerant_pairs = people.loc[people.group.eq("Tolerant")]
tolerant_delta = tolerant_pairs.min_B - tolerant_pairs.min_P
np.testing.assert_allclose(tolerant_delta, tolerant_pairs.minimum_difference_L_min)
assert tolerant_delta.notna().all()
higher = int((tolerant_delta > 0).sum())
lower = int((tolerant_delta < 0).sum())
tied = int((tolerant_delta == 0).sum())
assert higher + lower + tied == len(tolerant_pairs) == 8
assert (higher, lower, tied) == (4, 4, 0), "Tolerant minimum direction counts changed; review data before reporting."
print(f"Among the {len(tolerant_pairs)} opioid-tolerant participants, minimum ventilation was higher on the buprenorphine visit than on the placebo visit in {higher}, lower in {lower}, and equal in {tied}.")
print("These are participant-level directions, not a test of stable individual sensitivity; the nominal group-mean confidence interval describes a different uncertainty.")
tolerant_lo, tolerant_hi = t.interval(.95, len(tolerant_delta)-1, loc=tolerant_delta.mean(), scale=tolerant_delta.sem())
assert tolerant_lo < 0 < tolerant_hi
print(f"The tolerant mean minimum-ventilation difference (buprenorphine minus placebo) is {tolerant_delta.mean():+.2f} L/min, with nominal 95% t CI [{tolerant_lo:.2f}, {tolerant_hi:.2f}], which includes zero.")
print("FIGURE_1_UNITS")
print("Each visit's additional percentage drop is measured in percent (%). The paired difference between the two percentage drops is measured in percentage points (pp).")
print("FIGURE_1_TIMING_AND_LIMITS")
print("Pre-challenge ventilation was measured after pretreatment and before fentanyl. Minimum ventilation was measured within the first 10 minutes after fentanyl; it was not a pre-fentanyl measurement.")
print("Baseline and minimum contrasts are buprenorphine minus placebo (L/min). Additional-drop contrasts are placebo minus buprenorphine (percentage points).")
print("Starting ventilation differed between visits. A possible floor effect is an interpretation limitation, not a measured pre-fentanyl minimum. This comparison cannot separate starting ventilation, floor effects and receptor competition; all tolerant participants had placebo first.")
print("A smaller additional percentage drop alone does not establish protection. One visit pair per person describes observed variation, not stable individual sensitivity, and this analysis did not derive an expected combined effect from the two single-drug effects.")
print("FIGURE_2_COHORT_AND_SELECTION")
print("The cohort comprises 20 OUD donors who died of overdose and 20 controls who died of other causes; each contributed DLPFC and nucleus accumbens tissue. The plot selects OPRM1 plus seven other genes significant at regional BH FDR < 0.05 in either region within the two selected KEGG maps. This significance-based selection is not an unbiased view of all genes.")
print("OPRM1 did not reach the 5% FDR threshold in either region; both OPRM1 FDR values are above 0.05.")
print("FIGURE_2_KEY")
print("Circles denote DLPFC and squares denote nucleus accumbens. Filled symbols meet regional BH FDR < 0.05; open symbols do not. The x-axis is the adjusted OUD-minus-control difference in log2(1 + CPM).")
for region in regions:
    point = selected.loc[(region,"OPRM1")]
    print(f"OPRM1, {region}: adjusted difference {point.adjusted_log2FC:+.5f}, BH FDR {point.adjusted_FDR:.5f}.")
for rec in overlap.itertuples():
    print(f"Companion calculation: {rec.region}, {rec.KEGG}: {rec.BH_hits}/{rec.tested} significant/tested.")
print("Source: [GEO GSE174409](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE174409).")
print("FIGURE_2_LIMITS")
print("OUD and overdose death coincide in this cohort, so their separate contributions cannot be estimated. Pathway membership does not establish pathway activation or direct drug targeting. These donors are different people from the respiratory participants; an individual gene-response link cannot be inferred.")
print("TABLE_1_SCOPE: Exactly four unique records follow. Source links are not additional evidence records.")
print("WITHDRAWAL_CHANGE_SCOPE")
print("Cases 1–8 have exact peak-minus-baseline COWS changes. Only case 9 has a lower bound: an increase strictly greater than 1 point, hence at least 2 integer COWS points; its exact increase is unknown.")
# Present the verified Markdown table cells vertically in narrow chat windows.
for line in tables:
    if line.startswith("|"):
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells[0] in {"Record", "Case"} or cells[0].startswith("---"):
            continue
        if len(cells) == 3:
            record, evidence, interpretation = cells
            print(f"{record}: {evidence}")
            print(f"  Interpretation: {interpretation}")
        else:
            case, baseline, peak, increase = cells
            print(f"Case {case}: baseline {baseline}, peak {peak}; increase {increase} COWS points.")
    elif line and not line.startswith("# "):
        print(line)
print("TABLE_1_LIMITS: These records do not support a potency ranking or establish human efficacy, comparative risk, or the magnitude of competition during coadministration.")
print("TABLE_2_LIMITS: These cases are from a separate emergency department withdrawal cohort. They do not estimate individual risk or a two-drug interaction beyond single-agent effects. They are not the respiratory participants or the brain donors.")
print("Table 1 sources: [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/644073), [ChEMBL](https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL511142.json), [RCSB 8EF5](https://www.rcsb.org/structure/8EF5), [UniProt P35372](https://www.uniprot.org/uniprotkb/P35372/entry), [KEGG 4988](https://rest.kegg.jp/link/pathway/hsa:4988).")
print("Table 2 source: [D’Onofrio et al., Table 2](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2802898).")
print("PASS: two figures and two evidence tables reproduced.")
