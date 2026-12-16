"""FAERS 조회 응답 원문과 영수증을 저장한다 (재현용 스냅샷).

FAERS는 분기마다 갱신되므로, 보고서에 싣는 수치는 이 스냅샷에서 다시 계산할 수 있어야 한다.
각 질의의 전체 URL, 응답 JSON, SHA-256, 조회 시각, API가 알려준 자료 기준일을 함께 남긴다.

실행: py -3.12 fetch_faers_snapshot.py
출력: raw/*.json, RECEIPTS.json
"""
import datetime
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://api.fda.gov/drug/event.json"
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
FIELDS = (
    "patient.drug.medicinalproduct",
    "patient.drug.openfda.brand_name",
    "patient.drug.openfda.generic_name",
    "patient.drug.openfda.substance_name",
)
REACTIONS = [
    "RESPIRATORY DEPRESSION",
    "RESPIRATORY ARREST",
    "HYPOVENTILATION",
    "RESPIRATORY FAILURE",
    "APNOEA",
    "DRUG WITHDRAWAL SYNDROME",
    "OVERDOSE",
    "DEATH",
    # 정신질환 연관(추가점) 비교용. 병용 기재 보고의 상위 항목이다.
    "DRUG DEPENDENCE",
    "DEPENDENCE",
    "DRUG ABUSE",
]


def q(term):
    return urllib.parse.quote('"' + term.replace('"', "") + '"')


def drug_clause(drug):
    return "(" + "+OR+".join(f"{f}:{q(drug)}" for f in FIELDS) + ")"


def pt_clause(reaction):
    # .exact 를 쓰지 않으면 토큰 일치가 되어 다른 대표용어까지 집계된다.
    # 예: "DRUG WITHDRAWAL SYNDROME" 이 "DRUG WITHDRAWAL SYNDROME NEONATAL" 을,
    #     "RESPIRATORY ARREST" 가 "CARDIO-RESPIRATORY ARREST" 를 함께 센다.
    return "patient.reaction.reactionmeddrapt.exact:" + q(reaction)


def fetch(name, search, count=None, limit=1):
    url = f"{BASE}?search={search}"
    if count:
        url += f"&count={count}"
    url += f"&limit={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": "ds-dm-final-faers-snapshot"})
    status, body = 200, None
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read()
    finally:
        time.sleep(0.4)
    path = RAW / f"{name}.json"
    path.write_bytes(body)
    payload = json.loads(body.decode("utf-8"))
    meta = payload.get("meta", {})
    return {
        "name": name,
        "url": url,
        "http_status": status,
        "sha256": hashlib.sha256(body).hexdigest(),
        "bytes": len(body),
        "total": meta.get("results", {}).get("total"),
        "last_updated": meta.get("last_updated"),
        "saved": str(path.relative_to(HERE)).replace("\\", "/"),
    }


def main():
    RAW.mkdir(exist_ok=True)
    bup, fen = drug_clause("buprenorphine"), drug_clause("fentanyl")
    co = f"{bup}+AND+{fen}"
    jobs = [
        ("total_buprenorphine", bup, None),
        ("total_fentanyl", fen, None),
        ("total_comention", co, None),
        ("count_reactions_buprenorphine", bup, "patient.reaction.reactionmeddrapt.exact"),
        ("count_reactions_fentanyl", fen, "patient.reaction.reactionmeddrapt.exact"),
        ("count_reactions_comention", co, "patient.reaction.reactionmeddrapt.exact"),
    ]
    for r in REACTIONS:
        slug = r.lower().replace(" ", "_")
        jobs += [
            (f"bup_x_{slug}", f"{bup}+AND+{pt_clause(r)}", None),
            (f"fen_x_{slug}", f"{fen}+AND+{pt_clause(r)}", None),
            (f"co_x_{slug}", f"{co}+AND+{pt_clause(r)}", None),
            (f"all_x_{slug}", pt_clause(r), None),
        ]
    # 불균형 분석용 전체 분모
    jobs.append(("total_all_reports", "patient.reaction.reactionmeddrapt:*", None))

    receipts = []
    for name, search, count in jobs:
        # count 질의에 limit=1000을 쓰면 키 없이 403(API_KEY_MISSING)이 난다. 100으로 둔다.
        rec = fetch(name, search, count, limit=100 if count else 1)
        receipts.append(rec)
        print(f"{name:42} total={rec['total']}")

    out = {
        "source": "openFDA drug/event",
        "endpoint": BASE,
        "api_key_used": False,
        "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "data_last_updated": next((r["last_updated"] for r in receipts if r["last_updated"]), None),
        "drug_match_fields": list(FIELDS),
        "note": "보고 건수이며 환자 수·노출 분모·인과관계가 아니다. 함께 기재됨은 함께 투여됨을 뜻하지 않는다.",
        "queries": receipts,
    }
    (HERE / "RECEIPTS.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("\nsaved", HERE / "RECEIPTS.json", f"({len(receipts)} queries)")


if __name__ == "__main__":
    main()
