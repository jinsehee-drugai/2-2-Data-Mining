# FAERS 조회 — 2026-12-10 (채택 결정)

**상태**: 사용자가 보고서에 **넣기로 결정**. 아직 보고서·skill·고정 블록에는 반영하지 않았다. 2단계에서 다른 수정과 함께 반영한다.

**출처**: openFDA `drug/event` (https://api.fda.gov/drug/event.json). API 키 없이 조회.
**자료 기준일** `meta.last_updated` **2026-10-28** · **조회일** 2026-12-10 (UTC 기록은 `RECEIPTS.json`).
**약물 일치**: `patient.drug.medicinalproduct`, `openfda.brand_name`, `openfda.generic_name`, `openfda.substance_name` 네 필드의 OR.
**반응 일치**: `patient.reaction.reactionmeddrapt.exact` — 대표용어 **정확 일치**.

## 중요 — 초기 조회의 과다 집계를 정정함

처음에는 `.exact` 없이 조회했는데, openFDA의 기본 일치는 토큰 단위라 **다른 대표용어까지 함께 집계**됐다.

| 질의 | 토큰 일치(틀림) | 정확 일치(사용) | 섞여 들어간 것 |
|---|---:|---:|---|
| 병용 × DRUG WITHDRAWAL SYNDROME | 875 | **668** | DRUG WITHDRAWAL SYNDROME NEONATAL 213 |
| 펜타닐 × RESPIRATORY ARREST | 4,336 | **2,194** | CARDIO-RESPIRATORY ARREST 2,161 |
| 병용 × OVERDOSE | 1,471 | **1,365** | INTENTIONAL/ACCIDENTAL OVERDOSE 등 |

**아래 수치는 전부 정확 일치 기준이다.** 결론의 방향은 정정 전후가 같다.

## 1. 전체 보고 건수

| 집합 | 보고 수 |
|---|---:|
| buprenorphine | 135,543 |
| fentanyl | 141,936 |
| 두 약물이 함께 기재된 보고 | 4,851 |
| FAERS 전체(반응이 기재된 보고) | 21,054,156 |

병용 기재는 부프레노르핀 보고의 3.58%, 펜타닐 보고의 3.42%.

## 2. 반응별 비율

| 반응 | 부프레노르핀 | 펜타닐 | 둘 다 기재 |
|---|---|---|---|
| RESPIRATORY DEPRESSION | 495 (0.37%) | 1,319 (0.93%) | 39 (0.80%) |
| RESPIRATORY ARREST | 270 (0.20%) | 2,194 (1.55%) | 33 (0.68%) |
| RESPIRATORY FAILURE | 225 (0.17%) | 1,612 (1.14%) | 21 (0.43%) |
| HYPOVENTILATION | 28 (0.02%) | 223 (0.16%) | 4 (0.08%) |
| APNOEA | 54 (0.04%) | 498 (0.35%) | 3 (0.06%) |
| **DRUG WITHDRAWAL SYNDROME** | 11,008 (8.12%) | 4,208 (2.96%) | **668 (13.77%)** |
| OVERDOSE | 15,830 (11.68%) | 9,057 (6.38%) | 1,365 (28.14%) |
| DEATH | 14,647 (10.81%) | 8,299 (5.85%) | 610 (12.57%) |

병용 기재 보고의 상위 반응: DRUG DEPENDENCE 1,435(29.58%), OVERDOSE 1,365(28.14%), DEPENDENCE 988(20.37%), DRUG WITHDRAWAL SYNDROME 668(13.77%), PAIN 652(13.44%), DEATH 610(12.57%).

## 3. 불균형 분석 (PRR / ROR)

PRR = (a/(a+b)) / (c/(c+d)). 신호 판정은 a ≥ 3, PRR ≥ 2, chi² ≥ 4의 동시 충족.

| 약물 × 반응 | a | PRR | ROR [95% CI] | chi² | 신호 |
|---|---:|---:|---|---:|---|
| fentanyl × RESPIRATORY DEPRESSION | 1,319 | 17.74 | 17.90 [16.90, 18.95] | 18,607 | 예 |
| buprenorphine × RESPIRATORY DEPRESSION | 495 | 6.49 | 6.51 [5.95, 7.12] | 2,205 | 예 |
| fentanyl × RESPIRATORY ARREST | 2,194 | 12.73 | 12.92 [12.36, 13.50] | 21,861 | 예 |
| buprenorphine × RESPIRATORY ARREST | 270 | 1.53 | 1.53 [1.35, 1.72] | 48.5 | 아니오 |
| fentanyl × HYPOVENTILATION | 223 | 10.82 | 10.83 [9.45, 12.41] | 1,851 | 예 |
| buprenorphine × HYPOVENTILATION | 28 | 1.34 | 1.34 [0.92, 1.94] | 2.4 | 아니오 |
| fentanyl × RESPIRATORY FAILURE | 1,612 | 3.33 | 3.35 [3.19, 3.52] | 2,574 | 예 |
| buprenorphine × RESPIRATORY FAILURE | 225 | 0.48 | 0.48 [0.42, 0.54] | 129 | 아니오 |

**읽는 법**: 호흡 억제는 두 약물 모두 불균형 보고되며 펜타닐이 약 2.7배 크다(17.74 대 6.49). 더 중증 지표(호흡 정지·저환기·호흡부전)에서는 펜타닐만 신호 기준을 충족하고 부프레노르핀은 충족하지 못한다. 부프레노르핀의 호흡부전 PRR은 1 미만(0.48)으로 배경보다 **덜** 보고된다. 이는 **보고 양상**이며 위험도나 발생률이 아니다.

## 4. 보고서의 주장과 방향 비교

| 지표 | 우리 결과(Moss 실험) | FAERS | 방향 |
|---|---|---|---|
| 펜타닐에 대한 추가 호흡 감소 | 53% → 27% (완화) | 병용 0.80% < 펜타닐 단독 0.93% | 같음(완화 쪽) |
| 절대 최저 환기량 | 11.3 → 6.6 L/min (악화) | 해당 지표 없음 | 비교 불가 |
| 금단 | 응급실 1,200명 중 9건 | 병용 13.77% > 부프레노르핀 8.12% > 펜타닐 2.96% | 같음(악화 쪽) |

**FAERS가 우리 결론과 반대 방향을 가리키는 항목은 없다.** 다만 아래 한계 때문에 근거로 삼지 않고 맥락으로만 쓴다.

같은 기전(수용체 경쟁)이 지표에 따라 반대 부호로 나타난다. 호흡에서는 펜타닐 효과의 감쇠로, 금단에서는 악화로 나타난다. 이 연결을 보고서에서 명시할 가치가 있다.

## 5. 반드시 함께 적어야 할 한계

- **보고 수는 환자 수가 아니고 노출 분모가 없다.** 발생률도 위험도도 아니다. 약물 여러 개를 기재한 보고 하나는 모든 약물에 집계된다.
- **함께 기재됨 ≠ 함께 투여됨.** `drugcharacterization`(1 의심, 2 병용, 3 상호작용)으로 분리하지 않았다. 이 조회의 가장 큰 한계다.
- **불균형은 보고 행동을 측정한다.** 펜타닐은 사회적 주목도가 높아 보고 편향이 클 수 있다. PRR 17.74는 "펜타닐이 호흡 억제를 일으킨다"가 아니라 "펜타닐 보고가 호흡 억제를 불균형하게 언급한다"는 뜻이다.
- **PRR이 1 미만인 것도 보호 효과의 증거가 아니다.** 부프레노르핀 호흡부전 0.48은 보고 양상일 뿐이다.
- **`PRECIPITATED DRUG WITHDRAWAL`은 FAERS 전체에서 0건**이다. 응급실 코호트의 '유발성 금단'과 1:1 대응하는 대표용어가 FAERS에 없다. 가장 가까운 `DRUG WITHDRAWAL SYNDROME`은 **판정 기준이 다르다.** 두 수치를 같은 표에 나란히 놓지 않는다.
- 자료는 분기 단위로 지연된다(기준일 2026-10-28). 조회 시점에 따라 수치가 달라지므로 **기준일과 조회일을 반드시 함께 적는다.**
- openFDA 자체 면책 고지가 응답에 포함된다. 임상 사용으로 검증된 자료가 아니다.

## 6. 보고서 반영안

**위치**: 별개의 응급실 금단 절 다음, 데이터베이스 통합 절 앞에 짧은 절 하나.
**분량**: 표 1개 + 문장 3개 + 한계 서술 ≈ 0.4쪽. 그림은 만들지 않는다.
**표**: 위 2절의 표에서 호흡 3행 + 금단 1행 + 전체 보고 수 1행으로 축약.
**본문 문장**:
1. 두 약물 모두 호흡 억제가 불균형 보고되며 펜타닐이 더 크다(PRR 17.74 대 6.49).
2. 함께 기재된 보고에서는 호흡 억제보다 의존·과다복용·금단이 두드러지며, 금단은 각 약물 단독 집합보다 높다.
3. 신고 건수는 환자 수가 아니고, 함께 기재됨이 함께 투여됨을 뜻하지 않으며, 인과관계를 입증하지 않는다.

**표현 규칙**: "뒷받침한다"가 아니라 **"모순되지 않는다"**. 지위는 OUD 뇌 자료·응급실 자료와 같은 **맥락**이다.

**표 번호**: 새 표가 12번이 되고 기존 12·13·14가 13·14·15로 밀린다.

**같이 해야 할 일**: 표 12(데이터베이스 추출)에 openFDA FAERS 행 추가. 참고문헌에 openFDA 출처 추가.

## 7. 파일과 재현

| 파일 | 내용 |
|---|---|
| `fetch_faers_snapshot.py` | 39개 질의를 보내 `raw/*.json`과 `RECEIPTS.json` 저장 (네트워크 필요) |
| `raw/*.json` | API 응답 원문 |
| `RECEIPTS.json` | 질의 URL, HTTP 상태, SHA-256, 바이트 수, 기준일, 조회 시각 |
| `recompute_from_snapshot.py` | 저장본만으로 모든 수치 재계산 (네트워크 불필요) |
| `RESULTS.json` | 재계산 결과 |
| `faers_cocheck.py` | 최초 탐색용 조회. 토큰 일치를 쓰므로 수치는 위 정정 전 값이다 |

보고서에 싣는 수치는 **반드시 `recompute_from_snapshot.py`의 출력에서 가져온다.**

```powershell
py -3.12 "C:\Users\tpgml\DS_DM\final\report_content_decision_20261210\faers_probe_20261210\recompute_from_snapshot.py"
```

---

# 8. 약물 역할 코드 조회 — 2026-12-10 추가

`patient.drug.drugcharacterization`: 1 의심, 2 병용, 3 상호작용.
스크립트 `fetch_drugchar.py`, 영수증 `RECEIPTS_DRUGCHAR.json`, 원문 `raw_drugchar/`.

## 결과

| 두 약이 함께 기재된 4,851건 중 | 신고 수 | 비율 |
|---|---:|---:|
| 어떤 약이든 **의심**으로 표시 | 4,828 | 99.5% |
| 어떤 약이든 **병용**으로 표시 | 1,109 | 22.9% |
| 어떤 약이든 **상호작용**으로 표시 | **92** | **1.9%** |

배경: FAERS 전체 21,054,156건 중 상호작용 표시가 있는 신고는 128,801건(0.61%).
병용 기재 집합의 1.90%는 **배경의 3.1배**다.

참고: buprenorphine 집합 1,150건(0.85%), fentanyl 집합 2,763건(1.95%)에 상호작용 표시가 있다.

## 상호작용으로 표시된 92건의 상위 반응

DRUG INTERACTION 80 · TOXICITY TO VARIOUS AGENTS 26 · ANXIETY 22 · BRAIN OEDEMA 19 ·
PULMONARY OEDEMA 19 · ACCIDENTAL OVERDOSE 16 · DRUG ABUSE 16 ·
HEPATIC ENZYME INCREASED 14 · DRUG TOLERANCE 13 · SEROTONIN SYNDROME 13

## 읽는 법 — 이 조회는 한계를 **좁히는 것이 아니라 수치로 확정한다**

1. **검색이 배열 안에서 짝을 맞추지 못한다.** `두 이름 AND 코드 3`은 "두 이름이 있고,
   그 신고의 **어떤** 약이든 상호작용으로 표시된" 신고를 센다. 그 표시가 부프레노르핀이나
   펜타닐에 붙었다는 보장이 없다. **따라서 92건은 상한이다.**
2. 상위 반응에 **세로토닌 증후군 13건**이 있다. 이것은 펜타닐과 항우울제의 상호작용으로
   알려진 것이고, 부프레노르핀과는 무관하다. 즉 92건 안에도 다른 약 조합이 섞여 있다.
   뇌부종·폐부종도 마찬가지로 이 쌍의 전형적 결과가 아니다.
3. 호흡 억제는 이 92건의 상위 10개에 **없다.**
4. 의심 표시 99.5%는 정보가 없다. 거의 모든 신고에 의심 약물이 하나는 있다.

## 보고서 반영

한 문장으로 쓴다. 표는 만들지 않는다.

> Among the 4,851 reports listing both drugs, only 92 (1.9%) carry any drug characterized as
> interacting, against 0.61% of all FAERS reports; and openFDA cannot tie that characterization
> to a specific drug within the report, so even that count is an upper bound and its leading
> reaction terms include serotonin syndrome, which belongs to other drug pairs. Co-listing in
> this source therefore does not identify co-administration, and no count here is used as
> evidence of the respiratory interaction measured in this report.

**이 수치가 있으면 한계 서술이 추정이 아니라 측정이 된다.** 채점에서 이 차이가 크다.

## 8-1. 한 신고에 약이 몇 개 적히나 (표본 100건)

둘 다 기재된 4,851건 중 앞 100건을 받아 `patient.drug` 길이를 셌다.
저장: `raw_drugchar/co_sample100.json` (sha256 앞 16자 cdcbb53ebc79f40c).

| 한 신고에 적힌 약 개수 | 신고 수 |
|---|---:|
| 2개 | 12 |
| 3~5개 | 22 |
| 6~10개 | 12 |
| 11개 이상 | 54 |

~~중앙값 13개, 평균 16.9개, 범위 2~91개. 두 약만 적힌 신고는 12%.~~

> ⚠ **이 절의 수치는 앞 100건 표본이며 폐기했다. 보고서에 쓰지 않는다.**
> 8-2 절의 전수 조회(4,851건 전부)가 이 수치를 대체한다: **중앙값 11개, 평균 14.3개,
> 범위 2~228개, 두 약만 적힌 신고 4.3%.** 표본은 앞쪽 신고에 치우쳐 분포를 잘못 보여줬다.

표본에서 우리 두 약에 붙은 역할 코드:

| 코드 | buprenorphine | fentanyl |
|---|---:|---:|
| 1 의심 | 70 | 58 |
| 2 병용 | 49 | 62 |
| 3 상호작용 | 1 | 1 |

**한계**: 이 100건은 무작위 표본이 아니라 API 기본 정렬의 앞 100건이다. 분포의 방향을
보여줄 뿐 정확한 모집단 비율이 아니다. 보고서에 쓸 때 "표본 100건"임을 명시한다.

**의미**: "둘 다 기재됨"의 전형은 두 약만 쓴 환자가 아니라, **약 13개가 적힌 목록 안에
두 이름이 함께 들어 있는** 신고다. 4,851을 병용 투여 건수로 읽으면 안 된다.

## 8-2. 전수 조회로 교체 (2026-12-10)

8-1의 표본 100건 수치는 **폐기한다.** 49회 페이징으로 4,851건 전수를 받았다.
`fetch_all_comention.py` -> `comention_reports.csv` (4,851행), `RECEIPTS_COMENTION.json`.

| 항목 | 표본 100건(폐기) | **전수 4,851건** |
|---|---:|---:|
| 약 2개만 적힌 신고 | 12% | **4.3%** |
| 한 신고의 약 개수 중앙값 | 13 | **11** |
| 최대 | 91 | **228** |

전수 분포: 2개 209건(4.3%), 3~5개 831건(17.1%), 6~10개 1,360건(28.0%),
11개 이상 2,451건(50.5%). 평균 14.3개. 반응은 중앙값 3개.

역할 표시: 어떤 약이든 상호작용 **92건(1.90%)**,
그중 **우리 두 약에 붙은 것은 73건(1.50%)**. 배경 0.61%.

**보고서 문안은 73건(1.50%)을 쓴다.** 92건은 다른 약에 붙은 표시까지 포함한 상한이다.

## 8-3. 상호작용 표시는 누가 붙이나 — FDA 자체 설명 (2026-12-10 확인)

출처: https://open.fda.gov/apis/drug/event/ (openFDA 공식 개요)

| 질문 | FDA 설명 |
|---|---|
| 누가 신고하나 | 보건의료인과 소비자의 신고는 **자발적(voluntary)**. 제조사는 신고를 받으면 FDA에 전달할 의무가 있다 |
| 의심 약물은 누가 정하나 | 신고에 적힌 약 중 **반응의 원인으로 생각되는 것**을 의심으로 표시한다. 다만 "that information is **not validated**" |
| FDA가 검증하나 | "Adverse event reports submitted to FDA **do not undergo extensive validation or verification**" |
| 인과관계 | "FDA **does not require** that a causal relationship between a product and event be proven" |
| 여러 약이 적힌 경우 | "When a report lists **multiple drugs and multiple reactions**, there is **no way to conclude** from the data therein that a given drug is responsible for a given reaction" |
| '상호작용' 표시 기준 | 이 문서에 **기준이 없다.** suspect 와 concomitant 만 설명하고 interacting 은 언급하지 않는다 |

API 응답 자체의 고지문: "you should assume all results are **unvalidated**."

### 이것이 뜻하는 것

`drugcharacterization: 3`은 **측정값이 아니라 신고자의 판단**이다. 충족해야 할 기준이 없고,
FDA가 확인하지도 않는다. 즉 73건은 "상호작용이 있었다"가 아니라
**"상호작용이라고 적어 보낸 사람이 73명 있었다"**이다.

그리고 위 다섯 번째 항목이 우리 자료에 정확히 해당한다. 병용 기재 4,851건의 **약 개수 중앙값은
11개**이고 반응도 중앙값 3개다. FDA 자신이 이런 신고에서는 어떤 약이 어떤 반응의 원인인지
결론 낼 수 없다고 적어 두었다.

### 보고서 한계 문장에 쓸 근거

> FDA states that these reports do not undergo extensive validation, that a causal relationship
> is not required to be proven, and that when a report lists multiple drugs and multiple
> reactions no drug can be held responsible for a given reaction from the data alone. The
> co-mention set here has a median of 11 drugs per report.

**출처를 FDA 자신의 문서로 달 수 있다는 점이 중요하다.** 우리 판단이 아니라 자료 제공자의 설명이다.
