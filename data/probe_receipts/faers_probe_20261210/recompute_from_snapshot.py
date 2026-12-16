"""저장된 raw/*.json만으로 보고서용 수치를 다시 계산한다 (네트워크 사용 안 함).

보고서에 싣는 모든 FAERS 수치는 이 스크립트의 출력에서 나와야 한다.
PRR = (a/(a+b)) / (c/(c+d)),  ROR = (a*d)/(b*c),  chi2 = Yates 보정 없는 2x2.
신호 판정은 a>=3, PRR>=2, chi2>=4 의 동시 충족.

실행: py -3.12 recompute_from_snapshot.py
출력: RESULTS.json, 표준출력 표
"""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"


def total(name):
    d = json.loads((RAW / f"{name}.json").read_text(encoding="utf-8"))
    return d["meta"]["results"]["total"]


def counts(name):
    d = json.loads((RAW / f"{name}.json").read_text(encoding="utf-8"))
    return {r["term"]: r["count"] for r in d.get("results", [])}


N_ALL = total("total_all_reports")
N = {"bup": total("total_buprenorphine"), "fen": total("total_fentanyl"), "co": total("total_comention")}

REACTIONS = [
    ("RESPIRATORY DEPRESSION", "respiratory_depression"),
    ("RESPIRATORY ARREST", "respiratory_arrest"),
    ("HYPOVENTILATION", "hypoventilation"),
    ("RESPIRATORY FAILURE", "respiratory_failure"),
    ("APNOEA", "apnoea"),
    ("DRUG WITHDRAWAL SYNDROME", "drug_withdrawal_syndrome"),
    ("OVERDOSE", "overdose"),
    ("DEATH", "death"),
    ("DRUG DEPENDENCE", "drug_dependence"),
    ("DEPENDENCE", "dependence"),
    ("DRUG ABUSE", "drug_abuse"),
]


def signal(a, n_drug, n_reaction, n_all):
    """2x2에서 PRR, ROR, 95% CI, chi2를 계산한다."""
    b = n_drug - a
    c = n_reaction - a
    d = n_all - a - b - c
    if min(a, b, c, d) <= 0:
        return None
    prr = (a / (a + b)) / (c / (c + d))
    ror = (a * d) / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    lo, hi = ror * math.exp(-1.96 * se), ror * math.exp(1.96 * se)
    n = a + b + c + d
    chi2 = n * (a * d - b * c) ** 2 / ((a + b) * (c + d) * (a + c) * (b + d))
    return {
        "a": a, "b": b, "c": c, "d": d,
        "prr": round(prr, 3), "ror": round(ror, 3),
        "ror_ci": [round(lo, 3), round(hi, 3)], "chi2": round(chi2, 1),
        "signal": bool(a >= 3 and prr >= 2 and chi2 >= 4),
    }


out = {
    "data_last_updated": json.loads((HERE / "RECEIPTS.json").read_text(encoding="utf-8"))["data_last_updated"],
    "retrieved_utc": json.loads((HERE / "RECEIPTS.json").read_text(encoding="utf-8"))["retrieved_utc"],
    "totals": {**N, "all_reports_with_a_reaction": N_ALL},
    "proportions": {},
    "disproportionality": {},
}

print(f"전체 보고(반응 기재): {N_ALL:,}")
print(f"buprenorphine {N['bup']:,} | fentanyl {N['fen']:,} | 둘 다 기재 {N['co']:,}\n")

print(f"{'반응':<26} {'부프레노르핀':>18} {'펜타닐':>18} {'둘 다':>16}")
for label, slug in REACTIONS:
    row = {}
    cells = []
    for key, pre in (("bup", "bup"), ("fen", "fen"), ("co", "co")):
        a = total(f"{pre}_x_{slug}")
        pct = 100 * a / N[key]
        row[key] = {"reports": a, "pct_of_set": round(pct, 2)}
        cells.append(f"{a:>7,} ({pct:5.2f}%)")
    row["all_faers"] = total(f"all_x_{slug}")
    out["proportions"][label] = row
    print(f"{label:<26} {cells[0]:>18} {cells[1]:>18} {cells[2]:>16}")

print(f"\n{'약물 x 반응':<42} {'a':>6} {'PRR':>7} {'ROR [95% CI]':>24} {'chi2':>10}  신호")
for label, slug in REACTIONS[:5]:
    n_react = total(f"all_x_{slug}")
    for key, pre, nice in (("bup", "bup", "buprenorphine"), ("fen", "fen", "fentanyl")):
        s = signal(total(f"{pre}_x_{slug}"), N[key], n_react, N_ALL)
        if not s:
            continue
        out["disproportionality"][f"{nice} x {label}"] = s
        ci = f"[{s['ror_ci'][0]}, {s['ror_ci'][1]}]"
        print(f"{nice+' x '+label:<42} {s['a']:>6} {s['prr']:>7} {s['ror']:>8} {ci:>15} {s['chi2']:>10}  {'예' if s['signal'] else '아니오'}")

print("\n== 병용 기재 보고의 상위 반응 ==")
co_counts = counts("count_reactions_comention")
top = sorted(co_counts.items(), key=lambda x: -x[1])[:10]
out["comention_top_reactions"] = [{"term": t, "reports": c, "pct": round(100 * c / N["co"], 2)} for t, c in top]
for t, c in top:
    print(f"  {t:<40} {c:>6} ({100*c/N['co']:5.2f}%)")

(HERE / "RESULTS.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("\nsaved", HERE / "RESULTS.json")
