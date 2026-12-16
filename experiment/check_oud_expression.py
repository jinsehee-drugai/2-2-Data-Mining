"""Offline regional OUD reanalysis. Default verifies saved outputs; --save regenerates."""
import argparse
import csv
import gzip
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import false_discovery_control, t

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
        expected = pd.read_csv(path)
        actual = frame.replace("", np.nan).reset_index(drop=True)
        pd.testing.assert_frame_equal(expected, actual, check_dtype=False, rtol=1e-7, atol=1e-10)

with gzip.open(DATA / "GSE174409_series_matrix.txt.gz", "rt", encoding="utf-8") as stream:
    records = list(csv.reader(stream, delimiter="\t"))
fields = {r[0]: r[1:] for r in records if r}
traits = [r[1:] for r in records if r and r[0] == "!Sample_characteristics_ch1"]
# GEO fields move across rows when an optional characteristic is missing.
meta = pd.DataFrame([dict(x.split(": ", 1) for x in column if ": " in x) for column in zip(*traits)])
meta.insert(0, "sample", fields["!Sample_title"])
meta.insert(1, "GSM", fields["!Sample_geo_accession"])
meta.insert(2, "region", fields["!Sample_source_name_ch1"])
meta["donor_index"] = meta["sample"].str.extract(r"^(?:HN|HBA)(\d+)$")[0].astype(int)
assert meta.GSM.is_unique and meta["sample"].is_unique
assert (meta.groupby(["donor_index","region"]).size() == 1).all()
assert (meta.groupby("donor_index").size() == 2).all()
assert (meta.groupby("donor_index")[["diagnosis","Sex","age","race","pmi","timeofdeath"]].nunique() == 1).all().all()
assert (meta.groupby(["region","diagnosis"]).size() == 20).all()
assert set(meta.region) == {"NAC", "DLPFC"} and set(meta.diagnosis) == {"OUD", "CONT"}
assert set(meta.Sex) == {"Male", "Female"} and set(meta.race) == {"White", "Black or African-American"}
assert meta.causeofdeath.notna().all()
assert meta.groupby("donor_index").causeofdeath.nunique().eq(1).all()
donors = meta.drop_duplicates("donor_index").copy()
donors["overdose"] = donors.causeofdeath.str.contains("overdose", case=False, regex=False)
print("Donors:", len(donors), "GSMs:", len(meta))
print("Overdose deaths / donors by diagnosis:")
print(donors.groupby("diagnosis").overdose.agg(["sum", "count"]).to_string())
covars = ["age","pmi","avgph","rpf_rin","tissuestoragetime_month"]
meta[covars] = meta[covars].apply(pd.to_numeric)
artifact("oud_samples.csv", meta[["sample","GSM","region","donor_index","diagnosis","Sex","race",*covars,"mannerofdeath","causeofdeath"]])
raw = pd.read_csv(DATA/"GSE174409_raw_counts_02102020.csv.gz", index_col=0)
filtered = pd.read_csv(DATA/"GSE174409_human_Opioid_filtered_2020.csv.gz", index_col=0)
assert raw.columns.tolist() == meta["sample"].tolist()
assert raw.index.is_unique and filtered.equals(raw.loc[filtered.index])
assert (raw.to_numpy() >= 0).all() and np.issubdtype(raw.to_numpy().dtype, np.integer)
print("Raw count matrix:", raw.shape, "filtered exact integer subset:", filtered.shape)
cpm = raw.divide(raw.sum(axis=0), axis=1) * 1e6
mapping = pd.read_csv(DATA/"gse174409_gene_ids.csv.gz", dtype=str).fillna("")
unique = mapping.drop_duplicates("ensembl_gene_id", keep=False).set_index("ensembl_gene_id")
targets = set(pd.read_csv(DATA/"target_pathways.csv").gene)
edges = pd.read_csv(DATA/"hypoventilation_edges.csv")
focus = sorted(targets | set(edges.human_symbol))
paths = {}
for pid in pd.read_csv(DATA/"target_pathways.csv").pathway.unique():
    members = pd.read_csv(DATA/(pid+"_members.tsv"), sep="\t", header=None)[1].str.removeprefix("hsa:")
    paths[pid] = set(mapping.loc[mapping.entrez_id.isin(members), "ensembl_gene_id"])

def fit(y, design):
    # Batch OLS, one regression per gene. HC3 accounts for unequal residual variances.
    x = np.asarray(design, dtype=float)
    assert np.linalg.matrix_rank(x) == x.shape[1]
    inv = np.linalg.pinv(x)
    coef = inv @ y
    leverage = (x * inv.T).sum(axis=1)
    residual = y - x @ coef
    se = np.sqrt(((inv[1, :, None] * residual / (1-leverage[:, None])) ** 2).sum(axis=0))
    assert (se > 0).all()
    p = 2 * t.sf(np.abs(coef[1]/se), len(x)-x.shape[1])
    return coef[1], p, false_discovery_control(p, method="bh")

all_results, selected, pathway_rows = [], [], []
report_rows = []
for region, group in meta.groupby("region"):
    expr = cpm[group["sample"]]
    keep = (expr > 1).sum(axis=1) > len(group)/2
    y = np.log2(1 + expr.loc[keep].to_numpy()).T
    design = pd.DataFrame({"intercept": 1., "oud": group.diagnosis.eq("OUD").astype(int)})
    adjusted = design.assign(male=group.Sex.eq("Male").astype(int), white=group.race.eq("White").astype(int))
    for col in covars:
        z = pd.to_numeric(group[col])
        adjusted[col] = (z - z.mean()) / z.std()
    result = pd.DataFrame({"region":region,"ensembl":expr.index[keep]})
    result["symbol"] = result.ensembl.map(unique.symbol).fillna("")
    for model, matrix in [("adjusted",adjusted),("unadjusted",design)]:
        result[[model+"_log2FC",model+"_p",model+"_FDR"]] = np.column_stack(fit(y,matrix))
    hits = result[result.adjusted_FDR < .05]
    row = [region, str(len(result)), str(len(hits)), str((result.unadjusted_FDR < .05).sum())]
    for symbol in focus:
        ids = mapping.loc[mapping.symbol.eq(symbol),"ensembl_gene_id"].unique()
        assert len(ids) == 1
        gene = ids[0]
        match = result[result.ensembl.eq(gene)]
        if match.empty:
            status = "low_expression" if gene in raw.index else "absent"
            fc, q = np.nan, np.nan
        else:
            fc, q = match.iloc[0][["adjusted_log2FC","adjusted_FDR"]]
            status = "BH_hit" if q < .05 else "tested_no_BH_hit"
        if symbol == "OPRM1":
            row.extend([f"{fc:+.5f}", f"{q:.5f}"])
        if symbol == "PHOX2B" and status == "low_expression":
            passing = int((expr.loc[gene] > 1).sum())
            print(region, "PHOX2B samples with CPM > 1:", passing, "/", len(group))
        selected.append((region,symbol,gene,symbol in targets,status,fc,q))
    for pid in ["hsa04080", "hsa05032"]:
        members = paths[pid]
        tested = result[result.ensembl.isin(members)]
        overlap = hits[hits.ensembl.isin(members)]
        row.append(f"{len(overlap)}/{len(tested)}")
        pathway_rows.append((region,pid,len(members),len(tested),len(overlap),";".join(overlap.ensembl)))
    report_rows.append(row)
    all_results.append(result)

artifact("oud_regional_de.csv.gz",pd.concat(all_results,ignore_index=True))
specific = pd.DataFrame(selected,columns=["region","symbol","ensembl","drug_target","status","adjusted_log2FC","adjusted_FDR"])
path_table = pd.DataFrame(pathway_rows,columns=["region","KEGG","mapped_to_raw","tested","BH_hits","overlap_ensembl"])
# Missing estimates are blank for untested genes, never imputed as zero.
artifact("oud_endpoint_overlap.csv",specific)
artifact("oud_pathway_overlap.csv",path_table)
sys.stdout.reconfigure(encoding="utf-8")
print("REGION_TABLE")
print("| Region | Tested genes | Main model BH hits | Diagnosis-only BH hits | OPRM1 log2(1+CPM) coefficient | OPRM1 BH FDR | hsa04080 hits/tested | hsa05032 hits/tested |")
print("|---|---:|---:|---:|---:|---:|---:|---:|")
for row in report_rows:
    assert len(row) == 8
    print("| " + " | ".join(row) + " |")
if save:
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.8), sharey=True, constrained_layout=True)
    for ax, result in zip(axes, all_results):
        y = -np.log10(result.adjusted_FDR.clip(lower=1e-12))
        hits = result.adjusted_FDR < .05
        ax.scatter(result.adjusted_log2FC, y, s=4, color="#adb6bf", linewidths=0)
        ax.scatter(result.loc[hits,"adjusted_log2FC"], y[hits], s=7, color="#166d71", linewidths=0)
        idx = result.index[result.symbol.eq("OPRM1")][0]
        xy = result.loc[idx,"adjusted_log2FC"], y[idx]
        ax.scatter(*xy, color="#ad3919", s=25)
        ax.annotate("OPRM1", xy, xytext=(6, 5), textcoords="offset points", fontsize=9)
        ax.axhline(-np.log10(.05), color="#505960", linewidth=.8, linestyle="--")
        ax.set_title(f"{result.region.iloc[0]}  |  {hits.sum()} at FDR < 0.05")
        ax.set_xlabel("Adjusted log2 expression difference (OUD - control)")
    axes[0].set_ylabel("-log10(BH-adjusted p)")
    fig.savefig(OUT / "oud_expression.png", dpi=180)
    plt.close(fig)
if not save:
    print("PASS: sample map, full regional fits, endpoint and pathway overlaps reproduced.")
