"""두 약이 함께 기재된 신고 4,851건을 **전수** 받아 신고별 집계만 저장한다.

왜 집계만 남기나: 원문 전체는 약 613 MB다(100건에 12.6 MB). 저장소에 둘 수 없다.
대신 신고 1건당 한 줄로 줄여 CSV 로 남기고, 각 페이지의 SHA-256 을 영수증에 적어
나중에 같은 내용을 받았는지 확인할 수 있게 한다.

openFDA 제한: 키 없이 한 번에 100건, skip 최대 25,000. 4,851건은 49회로 받는다.

실행: py -3.12 fetch_all_comention.py
출력: comention_reports.csv, RECEIPTS_COMENTION.json
"""
import csv
import datetime
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = "https://api.fda.gov/drug/event.json"
PAGE = 100

FIELDS = ["patient.drug.medicinalproduct", "patient.drug.openfda.brand_name",
          "patient.drug.openfda.generic_name", "patient.drug.openfda.substance_name"]


def q(term):
    return urllib.parse.quote('"' + term.replace('"', "") + '"')


def drug_clause(drug):
    return "(" + "+OR+".join(f"{f}:{q(drug)}" for f in FIELDS) + ")"


CO = f"{drug_clause('buprenorphine')}+AND+{drug_clause('fentanyl')}"


def names_of(entry):
    """한 약물 항목에서 이름 후보를 모두 모아 소문자로 합친다."""
    parts = [str(entry.get("medicinalproduct") or "")]
    of = entry.get("openfda") or {}
    for key in ("generic_name", "substance_name", "brand_name"):
        v = of.get(key)
        if isinstance(v, list):
            parts.extend(str(x) for x in v)
        elif v:
            parts.append(str(v))
    return " ".join(parts).lower()


def main():
    rows, receipts = [], []
    total = None
    skip = 0
    while True:
        url = f"{BASE}?search={CO}&limit={PAGE}&skip={skip}"
        try:
            with urllib.request.urlopen(
                    urllib.request.Request(url, headers={"User-Agent": "ds-dm-final-probe"}),
                    timeout=180) as r:
                status, body = r.status, r.read()
        except urllib.error.HTTPError as e:
            status, body = e.code, e.read()
        receipts.append({"skip": skip, "http_status": status,
                         "sha256": hashlib.sha256(body).hexdigest(),
                         "bytes": len(body)})
        d = json.loads(body.decode("utf-8"))
        if total is None:
            total = d.get("meta", {}).get("results", {}).get("total")
            print(f"전체 {total}건, {-(-total // PAGE)}회 요청")
        results = d.get("results", [])
        if not results:
            break
        for rep in results:
            drugs = (rep.get("patient") or {}).get("drug") or []
            bup_roles, fen_roles = [], []
            for entry in drugs:
                nm = names_of(entry)
                code = entry.get("drugcharacterization")
                if "buprenorphine" in nm:
                    bup_roles.append(str(code))
                if "fentanyl" in nm:
                    fen_roles.append(str(code))
            rows.append({
                "safetyreportid": rep.get("safetyreportid"),
                "n_drugs": len(drugs),
                "bup_roles": "|".join(sorted(bup_roles)),
                "fen_roles": "|".join(sorted(fen_roles)),
                "any_interacting": int(any(
                    (e.get("drugcharacterization") == "3") for e in drugs)),
                "n_reactions": len((rep.get("patient") or {}).get("reaction") or []),
            })
        print(f"  skip={skip:>5}  받은 {len(results):>3}건  누적 {len(rows):>5}  "
              f"{len(body) / 1048576:.1f} MB")
        skip += PAGE
        if skip >= (total or 0):
            break
        time.sleep(0.35)

    out = HERE / "comention_reports.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    summary = {
        "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "query": urllib.parse.unquote(CO),
        "api_total": total,
        "rows_saved": len(rows),
        "note": ("원문은 약 613 MB 라 저장하지 않는다. 신고 1건당 한 줄로 줄여 CSV 로 "
                 "남기고 각 페이지의 SHA-256 을 아래에 적는다. drugcharacterization 은 "
                 "약물 항목마다 붙으며, 여기서는 부프레노르핀/펜타닐 항목에 붙은 코드만 "
                 "따로 모았다. any_interacting 은 신고 안의 어떤 약이든 코드 3 인지다."),
        "pages": receipts,
    }
    (HERE / "RECEIPTS_COMENTION.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nsaved {out} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
