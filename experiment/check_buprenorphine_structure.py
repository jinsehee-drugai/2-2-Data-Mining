"""Reproduce the structure comparison from saved official records, offline."""
import csv
import json
from pathlib import Path

from rdkit import Chem

root = Path(__file__).resolve().parents[1]
data = root / "data"
snapshot = json.loads((data / "buprenorphine_structure_sources.json").read_text(encoding="utf-8"))
with (data / "identity.csv").open(encoding="utf-8-sig", newline="") as source:
    course = next(row for row in csv.DictReader(source) if row["drug"] == "buprenorphine")
pc = {row["CID"]: row for row in snapshot["pubchem"]}
reference = pc[int(course["CID"])]
candidate = snapshot["chembl"]
reverse, = snapshot["reverse_pubchem_cids"]
alternate = pc[reverse]

def checked_structure(smiles, inchi, key):
    molecule = Chem.MolFromSmiles(smiles)
    assert molecule is not None
    assert Chem.MolToInchi(molecule) == inchi
    assert Chem.MolToInchiKey(molecule) == key
    return molecule

def parity(inchi):
    entries = next(layer[1:] for layer in inchi.split("/") if layer.startswith("t"))
    return {int(entry[:-1]): entry[-1] for entry in entries.split(",")}

ref_mol = checked_structure(reference["SMILES"], reference["InChI"], reference["InChIKey"])
cand_mol = checked_structure(candidate["smiles"], candidate["inchi"], candidate["key"])
checked_structure(alternate["SMILES"], alternate["InChI"], alternate["InChIKey"])
assert reference["InChIKey"] == course["InChIKey"]
assert alternate["InChI"] == candidate["inchi"] and alternate["InChIKey"] == candidate["key"]
assert Chem.MolToSmiles(ref_mol, isomericSmiles=False) == Chem.MolToSmiles(cand_mol, isomericSmiles=False)
left, right = reference["InChI"].split("/"), candidate["inchi"].split("/")
assert [part for part in left if not part.startswith("t")] == [part for part in right if not part.startswith("t")]
a, b = parity(reference["InChI"]), parity(candidate["inchi"])
assert a.keys() == b.keys()
different = [atom for atom in a if a[atom] != b[atom]]
assert different == [29] and len(a) == 7
assert "15R" in reference["IUPACName"] and reference["IUPACName"].replace("15R","15S",1) == alternate["IUPACName"]
print("Course CID:", reference["CID"], reference["InChIKey"])
print("ChEMBL candidate:", candidate["id"], candidate["key"], "matches PubChem CID", reverse)
print("Formula:", reference["MolecularFormula"], "| same connectivity | same other InChI layers")
print("Specified tetrahedral centres:", len(a), "| differing InChI atom:", different[0], a[29], "vs", b[29])
print("Same PubChem systematic naming scheme: position 15 (methoxy-bearing carbon), 15R vs 15S")
print("Active exact course-key search:", snapshot["exact_class_key_total"], "records in", snapshot["chembl_release"])
old = snapshot["old_chembl_id"]
print("Alternate identifier:", old["chembl_id"], old["status"], "last active release", old["last_active"])
assert reference["InChIKey"] != candidate["key"]
print("Decision: WITHHOLD direct Ki join from", candidate["id"], "to CID", reference["CID"])
print("STRUCTURE_TABLE")
print("| Record | Role | Full InChIKey | Structural comparison |")
print("|---|---|---|---|")
print(f"| PubChem CID {reference['CID']} | Course reference | {reference['InChIKey']} | 15R in the stored PubChem name |")
print(f"| ChEMBL {candidate['id']} | Candidate | {candidate['key']} | Same connectivity; differs from the course record at one centre |")
print(f"| PubChem CID {reverse} | Reverse lookup | {alternate['InChIKey']} | Matches the candidate; 15S in the stored PubChem name |")
print("PASS")
