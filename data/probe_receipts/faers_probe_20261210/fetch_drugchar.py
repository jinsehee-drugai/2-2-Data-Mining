"""두 약이 함께 기재된 신고에서 약물 역할 코드를 조회한다.

openFDA 의 patient.drug.drugcharacterization:
  1 = 의심 약물(suspect), 2 = 병용 약물(concomitant), 3 = 상호작용(interacting)

**중요한 한계**: openFDA 의 drug/event 검색은 배열 안에서 짝을 지어 맞추지 못한다.
`두 약 이름 AND drugcharacterization:3` 은 "두 이름이 있고, 그 신고의 **어떤** 약이든
상호작용으로 표시된" 신고를 센다. 그 표시가 부프레노르핀이나 펜타닐에 붙었다는 보장이 없다.
따라서 이 수치는 상한이다. 결론을 세게 쓰지 않는다.

실행: py -3.12 fetch_drugchar.py
출력: raw_drugchar/*.json, RECEIPTS_DRUGCHAR.json
"""
import datetime
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw_drugchar"
BASE = "https://api.fda.gov/drug/event.json"

FIELDS = ["patient.drug.medicinalproduct", "patient.drug.openfda.brand_name",
          "patient.drug.openfda.generic_name", "patient.drug.openfda.substance_name"]

receipts = []


def q(term):
    return urllib.parse.quote('"' + term.replace('"', "") + '"')


def drug_clause(drug):
    return "(" + "+OR+".join(f"{f}:{q(drug)}" for f in FIELDS) + ")"


def fetch(name, search, count=None, limit=1):
    url = f"{BASE}?search={search}&limit={limit}"
    if count:
        url = f"{BASE}?search={search}&count={count}&limit=100"
    status, body = 200, b""
    try:
        with urllib.request.urlopen(
                urllib.request.Request(url, headers={"User-Agent": "ds-dm-final-probe"}),
                timeout=60) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    finally:
        time.sleep(0.4)
    (RAW / f"{name}.json").write_bytes(body or b"{}")
    try:
        d = json.loads(body.decode("utf-8"))
    except json.JSONDecodeError:
        d = {}
    total = (d.get("meta", {}).get("results", {}) or {}).get("total")
    receipts.append({"name": name, "url": url, "http_status": status,
                     "sha256": hashlib.sha256(body or b"").hexdigest(),
                     "bytes": len(body or b""), "total": total,
                     "saved": f"raw_drugchar/{name}.json"})
    return d, total


def main():
    RAW.mkdir(exist_ok=True)
    bup, fen = drug_clause("buprenorphine"), drug_clause("fentanyl")
    co = f"{bup}+AND+{fen}"
    CHAR = "patient.drug.drugcharacterization"

    jobs = [
        ("co_all", co, None),
        ("co_char1", f"{co}+AND+{CHAR}:1", None),
        ("co_char2", f"{co}+AND+{CHAR}:2", None),
        ("co_char3", f"{co}+AND+{CHAR}:3", None),
        ("bup_char3", f"{bup}+AND+{CHAR}:3", None),
        ("fen_char3", f"{fen}+AND+{CHAR}:3", None),
        ("all_char3", f"{CHAR}:3", None),
        ("all_reports", "_exists_:patient.reaction.reactionmeddrapt", None),
    ]
    out = {}
    for name, search, _ in jobs:
        _, total = fetch(name, search)
        out[name] = total
        print(f"{name:14} {total}")

    # count 질의는 신고 수를 돌려준다(검색 총계와 값이 같다). 약물 항목 수가 아니다.
    d, _ = fetch("co_char_distribution", co, count=CHAR)
    dist = {str(r["term"]): r["count"] for r in d.get("results", [])}
    print("\n약물 항목 단위 역할 분포(신고 수 아님):", dist)
    out["co_char_distribution_drug_entries"] = dist

    # 상호작용으로 표시된 신고에서 어떤 반응이 많은지
    d2, _ = fetch("co_char3_reactions", f"{co}+AND+{CHAR}:3",
                  count="patient.reaction.reactionmeddrapt.exact")
    top = [{"term": r["term"], "reports": r["count"]} for r in d2.get("results", [])[:10]]
    out["co_char3_top_reactions"] = top

    summary = {
        "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "note": ("drugcharacterization 은 신고 안의 약물 항목마다 붙는다. openFDA 검색은 "
                 "배열 안에서 짝을 맞추지 못하므로, 아래 수치는 '두 이름이 있고 그 신고의 "
                 "어떤 약이든 해당 코드가 붙은' 신고 수다. 코드가 우리 두 약에 붙었다는 "
                 "보장이 없으므로 상한으로 읽는다."),
        "counts": out,
        "queries": receipts,
    }
    (HERE / "RECEIPTS_DRUGCHAR.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nsaved", HERE / "RECEIPTS_DRUGCHAR.json")


if __name__ == "__main__":
    main()
