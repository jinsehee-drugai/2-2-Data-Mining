"""FAERS: 부프레노르핀과 펜타닐이 함께 기재된 보고 조회 (탐색용).

openfda 스킬의 drug_clause와 같은 4개 필드를 쓴다. 결과는 보고 건수이며
환자 수도, 노출 분모도, 인과관계도 아니다.
"""
import json
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://api.fda.gov/drug/event.json"
FIELDS = (
    "patient.drug.medicinalproduct",
    "patient.drug.openfda.brand_name",
    "patient.drug.openfda.generic_name",
    "patient.drug.openfda.substance_name",
)


def quote(term):
    return urllib.parse.quote('"' + term.replace('"', "") + '"')


def drug_clause(drug):
    return "(" + "+OR+".join(f"{f}:{quote(drug)}" for f in FIELDS) + ")"


def get(search, count=None, limit=None):
    url = f"{BASE}?search={search}"
    if count:
        url += f"&count={count}"
    if limit:
        url += f"&limit={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": "openfda-skill-script"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"results": [], "meta": {}}
        raise
    finally:
        time.sleep(0.4)


def total(search):
    d = get(search, limit=1)
    return d.get("meta", {}).get("results", {}).get("total", 0)


BUP, FEN = drug_clause("buprenorphine"), drug_clause("fentanyl")
CO = f"{BUP}+AND+{FEN}"

print("== 보고 건수 ==")
n_bup, n_fen, n_co = total(BUP), total(FEN), total(CO)
print(f"buprenorphine            {n_bup:>8,}")
print(f"fentanyl                 {n_fen:>8,}")
print(f"둘 다 기재된 보고          {n_co:>8,}")
print(f"  부프레노르핀 보고 중 비율 {100*n_co/n_bup:.2f}%")
print(f"  펜타닐 보고 중 비율       {100*n_co/n_fen:.2f}%")

print("\n== 병용 기재 보고의 상위 반응 ==")
d = get(CO, count="patient.reaction.reactionmeddrapt.exact", limit=15)
for r in d.get("results", []):
    print(f"  {r['term']:<42} {r['count']:>6}  {100*r['count']/n_co:5.2f}%")

print("\n== 병용 기재 보고에서 호흡 관련 반응 ==")
for pt in ["RESPIRATORY DEPRESSION", "RESPIRATORY ARREST", "HYPOVENTILATION",
           "RESPIRATORY FAILURE", "APNOEA", "DRUG WITHDRAWAL SYNDROME",
           "PRECIPITATED DRUG WITHDRAWAL", "DEATH", "OVERDOSE"]:
    n = total(f"{CO}+AND+patient.reaction.reactionmeddrapt:{quote(pt)}")
    print(f"  {pt:<32} {n:>6}   (병용보고 중 {100*n/n_co:.2f}%)")

print("\n== 자료 기준일 ==")
meta = get(BUP, limit=1).get("meta", {})
print(" ", meta.get("last_updated"), "| disclaimer 있음" if meta.get("disclaimer") else "")
