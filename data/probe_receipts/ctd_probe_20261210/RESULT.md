# 결과 — CTD 조회 (2026-12-10)

`fetch_ctd.py`, 영수증 `RECEIPTS.json`. `ctdbase.org/tools/batchQuery.go`, **키 불필요**.
물질 MeSH: 부프레노르핀 D002047, 펜타닐 D005283.

CTD 는 기관이 논문을 읽고 만들어 둔 **물질-유전자-질환 연결**을 준다.
각 연결에 PubMed 번호가 붙는다. 우리가 손으로 만든 연결과 **독립적으로** 대조할 수 있다.

---

## 1. 가장 중요한 결과 — 두 약이 같은 질환에, 같은 논문으로 묶인다

| 질환 | 부프레노르핀 | 펜타닐 |
|---|---|---|
| **Respiratory Insufficiency** | marker/mechanism + therapeutic, 논문 7편 | marker/mechanism, 논문 19편 |
| **Acidosis, Respiratory** | marker/mechanism | marker/mechanism |

**공통 근거 논문 3편: PMID 16764215, 17914664, 19819313.**

CTD 가 **두 약 모두를 호흡부전에 연결하면서 같은 논문 3편을 인용한다.**
우리 연구 질문이 호흡이다. 그 연결을 공공 큐레이션이 독립적으로 갖고 있다.

부프레노르핀 쪽에만 `therapeutic` 태그가 붙어 있다는 점도 주목할 만하다.
CTD 의 태그는 **문헌의 주장을 분류한 것**이며 판정이 아니다. 같은 약이
호흡부전의 원인으로도, 치료 수단으로도 문헌에 등장한다는 뜻이고,
이것이 바로 우리 보고서가 다루는 양면성이다.

펜타닐만: Apnea(논문 다수), Acute Lung Injury, Pulmonary Edema,
Hypertension Pulmonary, Respiratory Tract Diseases.
부프레노르핀만: Asphyxia.

---

## 2. 사람 유전자 — 보고서의 선택이 독립 확인됐다

| 구분 | 유전자 |
|---|---|
| **두 약 공통** | **CYP3A4**, OPRM1, IL2, IL4, MAPK1, MAPK3 |
| 부프레노르핀만 | OPRD1, OPRK1, OPRL1, **CYP2C8**, CYP2D6, UGT1A1, CAT |
| 펜타닐만 | **ARRB2**, ABCB1, POMC, IL1B, KCNH2, NFKBIA, PLD2, REN |

### 세 가지가 맞아떨어진다

1. **보고서는 공통 대사 경로를 CYP3A4 로, 부프레노르핀 쪽 추가 경로를 CYP2C8 로 적었다.**
   CTD 가 정확히 그렇게 큐레이션하고 있다. 공통은 CYP3A4, 부프레노르핀만 CYP2C8.
2. **보고서는 두 약이 뮤 수용체에서 만난다고 적었다.** CTD 공통 유전자에 OPRM1 이 있다.
3. **ChEMBL·BindingDB 조회에서 부프레노르핀만 카파·델타·NOP 에 붙었다.**
   CTD 는 OPRD1/OPRK1/OPRL1 을 **부프레노르핀에만** 큐레이션한다.

**서로 다른 세 데이터베이스가 같은 그림을 그린다.** 배점 2(연결)에 쓸 핵심 재료다.

### ARRB2 — 양쪽 결과를 나란히 놓을 수 있다

CTD 는 ARRB2(베타-어레스틴 2)를 **펜타닐에만** 큐레이션한다.
그런데 우리가 같은 날 조회한 OUD 뇌 자료에서 ARRB2 는 **발현 차이가 없었다**
(NAC FDR 0.731). 두 사실이 모순은 아니다.

> 문헌 큐레이션은 펜타닐과 ARRB2 의 연결을 기록하지만, 중독 뇌 조직의 전사체에서는
> 군간 발현 차이가 나타나지 않는다. 큐레이션된 상호작용과 조직 발현 차이는 서로
> 다른 측정이다.

이 문장은 두 데이터베이스를 이어 붙이면서 **각각의 한계를 분명히 하는** 서술이다.

---

## 3. 유전자 → 질환 (역방향)

| 유전자 | 직접근거 질환 수 | 주요 항목 |
|---|---:|---|
| OPRM1 | 22 | Alcoholism, Cocaine/Amphetamine-Related Disorders, AIDS Dementia Complex |
| GRK2 | 10 | Cardiomegaly, Cardiomyopathies, Cardiotoxicity, Rheumatoid Arthritis |
| GRK6 | 1 | Rheumatoid Arthritis |
| VGF | 3 | Obesity, Hyperphagia |
| **GNB2** | **0** | — |
| **OGFR** | **0** | — |

**OUD 뇌 자료에서 찾은 세 유전자(GRK2, GRK6, GNB2)는 CTD 에서 오피오이드 관련 질환과
연결되지 않는다.** GRK2 는 심장 쪽, GRK6 은 류마티스 한 건, GNB2 는 0건이다.

이것은 같은 날 나온 경로 과대표집 음성 결과(KEGG 361개 전부 미통과)와 **같은 방향**이다.
두 번 독립적으로 확인된 음성이다.

---

## 4. 정신질환 — 추가점 재료

| 약 | 큐레이션된 정신·물질관련 질환 |
|---|---|
| 부프레노르핀 | **Opioid-Related Disorders**(marker/mechanism + therapeutic), Heroin Dependence(therapeutic), Substance Withdrawal Syndrome(therapeutic), Major Depressive Disorder(therapeutic), Depressive Disorder(marker/mechanism), Cocaine-Related Disorders(therapeutic), Alcohol-Induced Disorders(therapeutic), Sleep Wake Disorders, Neonatal Abstinence Syndrome |
| 펜타닐 | Psychotic Disorders, Delirium, Cognition Disorders, Consciousness Disorders, Dissociative Disorders, Amnesia, Substance Withdrawal Syndrome, Substance-Related Disorders |

질환 분류 집계: 부프레노르핀 Mental disorder 12 / Substance-related 8,
펜타닐 Nervous system disease 38 / Respiratory tract disease 11 / Mental disorder 8.

**공지 2번의 "신경 질환, 정신 질환" 과 추가점의 "정신질환과의 연관성"에
직접 대응한다.** 그리고 우리 추론이 아니라 **PMID 가 붙은 큐레이션**이다.

두 약의 성격 차이도 드러난다. 부프레노르핀은 `therapeutic` 태그가 많고(치료제로 쓰임),
펜타닐은 `marker/mechanism` 이 많다(증상을 일으킴).

---

## 5. 쓰지 않을 것 — 경로 과대표집

부프레노르핀 122건, 펜타닐 199건이 나왔다. 그러나 **쓰지 않는다.**

이유: CTD 의 경로 과대표집은 그 물질에 연결된 **전체 유전자 집합**에서 계산되고,
그 집합에는 쥐 99건·생쥐 6건 같은 동물 기록이 섞여 있다(펜타닐 전체 121건 중
사람은 14건뿐). 사람 자료만의 결과가 아니다.
또한 상위에 African trypanosomiasis, Amoebiasis 처럼 질문과 무관한 항목이 올라온다.

보고서에 넣으면 해석할 수 없는 숫자를 싣는 셈이다.

---

## 보고서에 넣을 것 (우선순위)

| | 내용 | 어느 배점 |
|---|---|---|
| 1 | 두 약이 Respiratory Insufficiency 에 공통 큐레이션되고 **근거 논문 3편을 공유** | 배점 2, 필수 2 |
| 2 | 공통 유전자 CYP3A4·OPRM1, 부프레노르핀만 CYP2C8·카파·델타·NOP — **ChEMBL·BindingDB 와 일치** | 배점 2 |
| 3 | 정신·물질관련 질환 큐레이션 목록 | 추가점 |
| 4 | ARRB2: 큐레이션에는 있고 뇌 발현 차이는 없음 | 배점 2 + 한계 |
| 5 | GNB2·OGFR 은 CTD 질환 연결 0건 — 경로 음성과 같은 방향 | 한계 |
| 6 | 표 12 에 CTD 1행 | 배점 1 |

## 쓸 때 지킬 것

1. **종을 반드시 적는다.** 부프레노르핀 25건 중 사람 13건, 펜타닐 121건 중 사람 14건이다.
   나머지는 쥐·생쥐다. "사람 큐레이션 기준"이라고 명시한다.
2. **CTD 태그는 판정이 아니다.** `marker/mechanism` 과 `therapeutic` 은 문헌의 주장을
   분류한 것이다. "CTD 가 ~라고 결론했다"고 쓰면 안 된다.
3. **공유 논문 3편의 내용을 읽지 않았다.** "CTD 가 두 약 모두에 대해 같은 논문 3편을
   인용한다"까지만 적는다. 그 논문이 무엇을 보고했는지는 별도 확인 사항이다.
4. 경로 과대표집 수치는 쓰지 않는다(위 5절).
