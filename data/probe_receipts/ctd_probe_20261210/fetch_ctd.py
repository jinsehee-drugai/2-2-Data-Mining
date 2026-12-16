"""CTD(Comparative Toxicogenomics Database)에서 물질-유전자-질환 큐레이션을 받는다.

왜 CTD 인가: 우리는 지금까지 물질에서 유전자로, 질환에서 유전자로 연결을 **직접**
만들었다. CTD 는 **기관이 논문을 읽고 만들어 둔 연결**을 준다. 각 연결에 PubMed
번호가 붙는다. 배점 2(데이터베이스 간 연결)에 바로 쓰인다.

조회 경로:
  1. 물질 → 유전자  (genes_curated)
  2. 물질 → 질환    (diseases_curated)
  3. 물질 → 경로    (pathways_enriched)
  4. 유전자 → 질환  (우리 핵심 유전자에 대해)

CTD 는 종(organism)을 구분해 기록한다. 사람 외 기록이 섞이므로 반드시 나누어 센다.

출력: RESULTS.json, RECEIPTS.json, raw/
"""
import csv
import datetime
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
RAW.mkdir(exist_ok=True)
BASE = "https://ctdbase.org/tools/batchQuery.go?"

CHEMS = {"buprenorphine": "D002047", "fentanyl": "D005283"}
# 보고서가 이름을 적은 유전자. 질환 연결을 역방향으로 확인한다.
GENES = ["OPRM1", "GRK2", "GRK6", "GNB2", "OGFR", "VGF", "CHRNB2", "ADRA2C",
         "CYP3A4", "CYP2C8"]
receipts = []


def query(input_type, terms, report, tag):
    q = urllib.parse.urlencode({"inputType": input_type, "inputTerms": terms,
                                "report": report, "format": "csv",
                                "action": "Download"})
    url = BASE + q
    try:
        with urllib.request.urlopen(
                urllib.request.Request(url, headers={"User-Agent": "ds-dm-final-probe"}),
                timeout=300) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    (RAW / f"{tag}.csv").write_bytes(body)
    receipts.append({"tag": tag, "url": url, "http_status": status,
                     "bytes": len(body),
                     "sha256": hashlib.sha256(body).hexdigest()})
    if status != 200:
        return []
    text = body.decode("utf-8", errors="replace").splitlines()
    if text and text[0].startswith("#"):
        text[0] = text[0].lstrip("# ")
    return list(csv.DictReader(text))


def main():
    out = {}

    print("1단계 — 물질 → 유전자 (큐레이션)\n")
    genes = {}
    for name, mesh in CHEMS.items():
        rows = query("chem", mesh, "genes_curated", f"chem_genes_{name}")
        genes[name] = rows
        org = Counter(r.get("Organism", "") for r in rows)
        human = [r for r in rows if r.get("Organism") == "Homo sapiens"]
        print(f"  {name:16} 전체 {len(rows):>4}건  사람 {len(human):>3}건")
        for o, c in org.most_common(5):
            print(f"      {o or '(종 없음)':<24} {c}")
        if human:
            print(f"      사람 유전자: "
                  + ", ".join(sorted({r['GeneSymbol'] for r in human})))
        time.sleep(0.5)
    out["chem_genes"] = genes

    print("\n2단계 — 물질 → 질환 (큐레이션)\n")
    dis = {}
    for name, mesh in CHEMS.items():
        rows = query("chem", mesh, "diseases_curated", f"chem_diseases_{name}")
        dis[name] = rows
        direct = [r for r in rows if r.get("DirectEvidence")]
        print(f"  {name:16} 전체 {len(rows):>4}건  직접근거 {len(direct):>3}건")
        cats = Counter()
        for r in rows:
            for c in (r.get("DiseaseCategories") or "").split("|"):
                if c.strip():
                    cats[c.strip()] += 1
        for c, n in cats.most_common(6):
            print(f"      {c[:44]:<46} {n}")
        if direct:
            print("      직접근거 질환:")
            for r in direct[:10]:
                print(f"        {r['DiseaseName'][:46]:<48} {r['DirectEvidence']:<12} "
                      f"PMID {(r.get('PubMedIDs') or '')[:30]}")
        time.sleep(0.5)
    out["chem_diseases"] = dis

    print("\n3단계 — 물질 → 경로 (과대표집)\n")
    paths = {}
    for name, mesh in CHEMS.items():
        rows = query("chem", mesh, "pathways_enriched", f"chem_pathways_{name}")
        paths[name] = rows
        print(f"  {name:16} {len(rows)}건")
        for r in rows[:8]:
            print(f"      {r.get('PathwayName','')[:50]:<52} "
                  f"{r.get('PathwayId','')}  보정P {r.get('CorrectedPValue','')}")
        time.sleep(0.5)
    out["chem_pathways"] = paths

    print("\n4단계 — 유전자 → 질환 (우리 핵심 유전자)\n")
    gd = query("gene", "|".join(GENES), "diseases_curated", "gene_diseases")
    out["gene_diseases"] = gd
    print(f"  전체 {len(gd):,}건")
    by_gene = defaultdict(list)
    for r in gd:
        by_gene[r.get("GeneSymbol", "")].append(r)
    for g in GENES:
        rows = by_gene.get(g, [])
        direct = [r for r in rows if r.get("DirectEvidence")]
        print(f"  {g:<9} 전체 {len(rows):>5}  직접근거 {len(direct):>3}")
        for r in direct[:4]:
            print(f"        {r['DiseaseName'][:44]:<46} {r['DirectEvidence']}")

    (HERE / "RESULTS.json").write_text(json.dumps({
        "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "note": ("CTD batchQuery.go, 키 불필요. CTD 는 종을 구분해 기록하므로 사람 "
                 "기록과 동물 기록을 반드시 나누어 세야 한다. DirectEvidence 가 있는 "
                 "행은 논문이 직접 보고한 연결이고, 없는 행은 추론된 연결이다."),
        "chemicals": CHEMS,
        "genes_queried": GENES,
        **out,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "RECEIPTS.json").write_text(json.dumps(
        {"retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
         "requests": receipts}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nsaved RESULTS.json, RECEIPTS.json")


if __name__ == "__main__":
    main()
