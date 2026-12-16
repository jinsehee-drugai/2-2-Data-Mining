"""Check the local identity, assay and structure extracts without network access."""
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
data = Path(__file__).resolve().parents[1] / "data"

def rows(name):
    with (data / name).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))

identities = {row["drug"]: row for row in rows("identity.csv")}
coverage = {row["drug"]: row for row in rows("assay_coverage.csv")}
for drug, row in identities.items():
    print("Course source (sheet, row, PDF page, CID check date):", drug, row["sheet"], row["row"], row["pdf_page"], row["checked"])
    print("identity.csv / assay_coverage.csv:", drug, row["IDS"], row["schedule"], row["CID"],
          row["InChIKey"], coverage[drug]["matched"], coverage[drug]["error"])
activities = [row for row in rows("activity.csv") if row["drug"] == "fentanyl"]
audit = {row["activity"]: row for row in rows("ki_audit.csv")}
assert len(activities) == len(audit) == int(coverage["fentanyl"]["matched"])
assert set(audit) == {row["activity"] for row in activities}
for row in activities:
    assert row["measurement"] == "Ki" and row["units"] == "nM"
    assert row["CID"] == identities["fentanyl"]["CID"]
    assert all(row[k] == audit[row["activity"]][k] for k in ("assay", "value", "units"))
values = [float(row["value"]) for row in activities if row["value"]]
print("activity.csv / ki_audit.csv: records, numeric, min, max (nM):",
      len(activities), len(values), min(values), max(values))
print("missing activity IDs:", [row["activity"] for row in activities if not row["value"]])
for structure in rows("structure.csv"):
    assert structure["key"] == identities["fentanyl"]["InChIKey"]
    print("structure.csv: matching ligand key, PDB, ligand, UniProt:",
          structure["key"], structure["pdb"], structure["ligand"], structure["uniprot"])
    targets = {(row["gene"], row["protein"], row["species"]) for row in rows("target_pathways.csv")
               if row["drug"] == "fentanyl" and row["uniprot"] == structure["uniprot"]}
    assert len(targets) == 1, "Expected one distinct target annotation for this accession"
    gene, protein, species = targets.pop()
    assert all(row["target"] == protein and row["species"] == species for row in activities)
    print("target_pathways.csv / structure.csv: accession, gene, protein, species:",
          structure["uniprot"], gene, protein, species)
molecules = {row["molecule"] for row in activities}
assert len(molecules) == 1
source_note = next(line for line in (data / "provenance.md").read_text(encoding="utf-8-sig").splitlines()
                   if line.startswith("Buprenorphine PubChem"))
print("provenance.md:", source_note)
candidate = re.search(r"CHEMBL[0-9]+", source_note, re.IGNORECASE).group().upper()
assert coverage["buprenorphine"]["matched"] == "0"
print("IDENTITY_TABLE")
print("| Substance | IDS | INCB schedule | CID | InChIKey | ChEMBL link |")
print("|---|---|---|---|---|---|")
for drug, label, status in [
    ("buprenorphine", "Buprenorphine", f"{candidate} candidate; exact-structure assay join withheld"),
    ("fentanyl", "Fentanyl", f"{molecules.pop()} accepted"),
]:
    row = identities[drug]
    print(f"| {label} | {row['IDS']} | {row['schedule']} | {row['CID']} | {row['InChIKey']} | {status} |")
print("PASS")

