

<!-- ===== fig01.md ===== -->

# 그림 1 카드 (fig01) — 길 셋 가운데 세 번째 유형은 상호작용 데이터베이스에 담겨 있지 않다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 서론, 길 A·B·C 를 설명한 문단(I4) 바로 뒤. 정답지: `02_intro.md`.
- **만드는 코드와 자료**: 코드 `experiment/fig01.py`(옛 이름 r19_mechanisms.py). 읽는 자료 파일 없음. 글자와 숫자가 코드 안에 직접 적혀 있다. 출력 `fig01.png`.
- **그림 속 영어 제목**: "Two of the three mechanisms are listed in KPIC; the third is not".
- **그린 것**: 위에서 아래로 상자 셋(A, B, C)과 그 오른쪽 글자, 그 아래 C 가 둘로 갈라지는 상자 둘.
  - A "Plasma exposure rises"(둘이 같은 효소 CYP3A4 를 쓴다) — 오른쪽 "listed in KPIC (for other drugs)".
  - B "Central depression adds up"(진정 작용 두 약이 겹침) — 오른쪽 "listed in KPIC (for other drugs)".
  - C "Fentanyl effect falls"(수용체 자리 경쟁 + 부분 활성) — 오른쪽 **붉은 글씨 "0 records in KPIC"**. A, B 와 달리 C 만 붉은 테두리다.
  - 아래 "And mechanism C splits in two": 왼쪽 분홍 상자 "Less pain relief — harmful: treatment failure, withdrawal in the emergency room", 오른쪽 파란 상자 "Less respiratory depression — beneficial: this is what our 18 paired records show".
- **읽는 법(순서)**: ① A, B 는 KPIC 에 다른 약들 이름으로 이미 올라 있는 유형이다. ② C 는 이 짝에 한 건도 없다(붉은 0). ③ C 는 진통에서는 해롭고 호흡 억제에서는 이로울 수 있어 한 낱말로 못 묶는다. ④ 이 보고서의 18명 기록이 잰 것은 오른쪽(호흡) 쪽이다.
- **그림 안에 적힌 숫자**: 18(짝지은 기록), 0 records(KPIC). 그림 아래쪽에 옥시코돈의 예(C50 36 대 619 ng/mL, 약 1 대 17)가 회색으로 있고 「그 비율은 옥시코돈의 것이다. 이 짝에는 옮겨 오지 않는다」라고 적혀 있다.
- **그림이 말하지 않는 것**: A·B·C 중 어느 길이 실제로 일어났는지. 이 그림은 길의 목록과 KPIC 등재 여부만 보인다.
- **주의**: 그림 속 파란 상자의 「beneficial」은 본문에서 **그대로 쓰지 않는다**. 본문은 4.2 처럼 「이롭다고 단정하지는 않는다」다. 옥시코돈 숫자를 본문에 가져오지 않는다.


<!-- ===== fig02.md ===== -->

# 그림 2 카드 (fig02a, fig02b) — 자원 35곳 전체 목록

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 2.1 의 끝. 그림이 두 장이다. fig02a(왼쪽 목록 23곳), fig02b(나머지 12곳과 합계). 정답지: `03_data.md` D1~D8.
- **만드는 코드와 자료**: 코드 `experiment/fig02.py`(옛 이름 r56_coverage_matrix_parts.py, 한 번 돌리면 두 장). 읽는 자료 `data/source_map/` 의 `sources.csv`(35줄), `source_items.csv`(무엇을 읽었나), `edges.csv`(화살표), `outcomes.csv`. 출력 `fig02a.png`, `fig02b.png`.
- **그림 속 영어 제목**: "Sheet 1 of 2, part 1 / part 2 — every resource we opened, what we read from it, and which question we read it for".
- **그린 것**: 표 모양. 줄 하나가 자원 하나(35줄), 가운데 설명 한 줄, 오른쪽에 네 열(identity: 어느 약이 어느 약인지 / interaction: 두 약을 같이 / psychiatric: 정신 쪽 / individual: 사람마다)의 동그라미.
  - 찬 동그라미 = 그 질문 때문에 읽었다. 빈 동그라미 = 그 질문 때문에는 읽지 않았다(「봤는데 없었다」가 아니다).
  - 화살표(→)가 있는 자원은 그림 3 에 그려진 자원이다.
  - 이름이 **굵은** 자원은 값이 보고서 본문에 인용된 것(24곳). 굵지 않은 것(11곳)은 열어 확인했으나 인용하지 않았다.
  - 줄 묶음 4개(색으로 구분): 약 이름·번호로 여는 곳 12(주황), 단백질·유전자로 여는 곳 11(파랑), 변이 번호로 여는 곳 3(보라), 기록 번호로 여는 곳 9(회색). 12+11 = 23(fig02a), 3+9 = 12(fig02b).
- **그림 안에 적힌 숫자**: 35, 23, 12, 합계 줄 9 / 17 / 14 / 10(질문별 자원 수), 24(굵은 이름), 11, 19(그림 3 에 그려진 자원: 식별자로 닿는 15 + 결과를 가진 4), 16(이름이나 검색어로만 열어 어디에도 이어지지 않는 자원), 15(두 질문에 답해서 합이 35 를 넘는 자원).
- **fig02b 아래쪽 글**(「where we looked and came back with nothing」): 아무것도 답하지 않아 35 에 넣지 않은 네 곳 — GWAS Catalog(HTTP 410), SAMHSA NSDUH(403), DisGeNET(401), PsyGeNET(521). 정신질환 질문에만 막힌 다섯 곳은 줄을 남기고 그 칸을 비웠다 — AOP-Wiki(SSL), ClinPGx(DNS), INCB(받을 파일 없음), DDInter·BindingDB(질의 창구 없음). 영수증: 정신질환 조회 41건 중 9건 실패. KPIC 와 식약처 DUR 은 `data/kpic_mfds/RECEIPTS.json`.
- **읽는 법(순서)**: ① 줄 묶음 제목으로 「무엇을 알아야 이 자원을 열 수 있나」를 본다. ② 같은 묶음 안에서만 서로 이을 수 있다. ③ 오른쪽 동그라미로 그 자원이 어느 질문에 쓰였는지를 본다. ④ 맨 아래 합계로 질문별 자원 수를 본다.
- **그림이 말하지 않는 것**: 각 자원에서 무엇이 나왔는지(그건 그림 3 과 본문), 자원의 품질 순위.
- **주의**: 「안 읽었다」(빈 동그라미)와 「읽었는데 없었다」(아래쪽 글)를 섞지 않는다. 네 곳(35 에 안 들어감)과 다섯 곳(35 안에 있고 한 칸만 비움)을 섞지 않는다.


<!-- ===== fig03.md ===== -->

# 그림 3 카드 (fig03) — 자원 35곳 가운데 19곳이 서로 이어진다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 2.2 의 제목 바로 아래. 정답지: `03_data.md` E1~E7.
- **만드는 코드와 자료**: 코드 `experiment/fig03.py`(옛 이름 r58_db_map_result.py). 읽는 자료 `data/source_map/` 의 `sources.csv`, `edges.csv`(연결 13줄), `outcomes.csv`(결과 6줄). 출력 `fig03.png`.
- **그림 속 영어 제목**: "Sheet 2 of 2 — from what we typed, through the databases, to what we can actually say".
- **그린 것**: 왼쪽에서 오른쪽으로 네 열.
  1. 「we typed」: 우리가 직접 넣은 것 — drug name, gene symbol, trial number(셋).
  2. 「answered with an identifier」: 식별자를 돌려준 곳 — PubChem, UniProt, NCBI Gene, ClinPGx, GTEx.
  3. 「where the work was done」: 일이 이루어진 곳 — GEO, ChEMBL, BindingDB, RCSB PDB, Reactome, KEGG, WHO ATC, CTD, Open Targets, Ensembl VEP, NCBI dbSNP, gnomAD, PsychENCODE, ClinicalTrials.gov.
  4. 「what we can say」: 말할 수 있는 것 — 상자 6개(번호 1~6).
  - 화살표: **실선** = 한 곳에서 받은 식별자를 다음 곳의 요청에 넣었다. **점선** = 이미 내려받은 두 표를 서로 맞췄다. 화살표 색은 어떤 식별자가 건너갔는지(하단 「what travelled」: UniProt accession, ChEMBL target ID, InChIKey, PubChem CID, rsID, ATC code, Entrez Gene ID, Ensembl gene ID).
  - 실선 상자 = 보고서에 인용된 자원, 점선 상자 = 열었으나 인용하지 않은 자원.
  - 「trial number」 상자는 사람이 번호(NCT03747341)를 직접 넣은 입력이라 연결 13개에 들어가지 않는다. 왼쪽 아래 작은 글: 「NCT03747341: the registry page names Moss 2022 and Olofsen 2022 as its papers」.
- **오른쪽 상자 6개의 제목**: ① Two joins were tried and came back empty ② Both drugs are measured at the same receptor ③ One gene carries both drugs and the endpoint ④ That same gene is already a psychiatric gene ⑤ The variants to look at were named by a curator ⑥ We know who the breathing was measured on.
- **그림 안에 적힌 숫자**: 13 joins, 15 of the 35, 6 findings, 19 resources on the map, 「2 of the 13 joins came back empty and are drawn anyway」. 상자 ②: 33428 rows scanned, 102 matched, 70 exact stereochemistry, ChEMBL 8 Ki rows(펜타닐). ③: CTD 13 / 14 / 공통 6(CYP3A4, IL2, IL4, MAPK1, MAPK3, OPRM1), 호흡 부전은 OPRM1 하나(22 질환 중 1). ④: 22 중 8, Open Targets 748 중 64. ⑥: NCT03747341, 22명 = 건강 14 + 아편 내성 8, 분석 18.
- **읽는 법(순서)**: ① 왼쪽에서 무엇을 입력했는지 본다. ② 화살표를 따라 식별자가 어디서 어디로 건너갔는지 본다. ③ 오른쪽 상자에서 그 연결로 무엇을 말할 수 있게 됐는지 읽는다. ④ 상자 ① 은 빈손으로 끝난 연결이다.
- **그림이 말하지 않는 것**: 연결의 강도나 결과의 크기. 35곳 중 나머지 16곳(이 지도에 없는 자원).
- **주의**: 이 그림의 「6 findings」와 3.7 의 표(말할 수 있는 것 9줄)는 **서로 다른 목록이다**. 6 은 연결에서 나온 결과, 9 는 3장 전체를 묶은 것이다. 섞지 않는다. 13(연결)과 15(연결 끝점에 닿는 자원)와 19(지도에 있는 자원)와 35(전체)를 섞지 않는다.


<!-- ===== fig04.md ===== -->

# 그림 4 카드 (fig04) — 독립으로 보이는 논문 세 편이 사실 한 무리다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 2.2 의 끝(NCT 번호 설명 문단 뒤). 3 도입 문단이 이 그림을 가리킨다. 정답지: `03_data.md` E5~E7, `04_results_a.md` R0-3.
- **만드는 코드와 자료**: 코드 `experiment/fig04.py`(옛 이름 r38_one_cohort.py). 읽는 자료 파일 없음(글자와 숫자가 코드 안에 있다). 출력 `fig04.png`.
- **그림 속 영어 제목**: "Three papers that look independent are one set of twenty-two people".
- **그린 것**: 위에 논문 상자 셋 → 화살표 → 가운데 큰 분홍 상자 「ONE set of participants」→ 아래 점선 상자 셋.
  - 논문 상자: Algera 2021(PMID 32865832, fentanyl alone) / Moss 2022(PMID 35085249, measured respiration) / Olofsen 2022(PMID 35316224, receptor model).
  - 분홍 상자 안: 사람 모양 14개 「14 opioid-naive」, 8개 「8 opioid-tolerant」. 굵은 글 「Three citations. One study. Counted once.」
  - 아래 점선 상자(다른 사람·기록이라 따로 센다): Brain donors GSE174409 OUD vs control / Emergency cohort 1,200 visits, withdrawal on start / Molecular records single-drug assays, no people at all.
  - 맨 아래 붉은 글: 「ALSO THE PSYCHIATRIC AXIS — the brain donors are a separate psychiatric cohort」.
- **읽는 법(순서)**: ① 세 논문이 한 상자로 모인다. ② 그 상자의 사람은 22명(14 + 8)이다. ③ 아래 셋은 서로 다른 사람·기록이다. ④ 그래서 「논문 세 편」이 아니라 「통제된 사람 연구 하나」라고 센다.
- **그림 안에 적힌 숫자**: 22, 14, 8, 1,200, PMID 세 개.
- **그림이 말하지 않는 것**: 분석된 사람이 18명이라는 것(22 등록 중 18 분석은 그림 3 과 3.7 에서). 세 논문이 각각 무엇을 쟀는지의 자세한 내용.
- **주의**: 「세 편이 서로 확인해 주었다」로 쓰지 않는다. 한 번 잰 것을 세 편이 인용했다.


<!-- ===== fig05.md ===== -->

# 그림 5 카드 (fig05) — 짝지은 호흡 결과

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 3.1, 숫자 설명(식 1·2와 말 풀이) 바로 뒤. 정답지: `04_results_a.md` 그림 5 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig05.py`(옛 이름 stage05_exhibits.py 의 호흡 부분. 같은 파일이 OUD 그림도 만들므로 호흡 부분만 뗀다). 읽는 자료 `stage04_people.csv`(18줄)와 `group_results.csv`. 출력 `fig05.png`.
- **그림 속 영어 제목**: "Ventilation after the first fentanyl challenge". 부제: 「Each line joins one participant's two visits.」
- **그린 것**: 2행 × 3열 작은 그림 여섯 장. 열 = 무리(Healthy high n=5 / Healthy low n=5 / Tolerant n=8). 위 행 = 「Additional drop (%)」(덜 떨어진 정도), 아래 행 = 「Minimum ventilation (L/min)」(10분 안 가장 낮은 숨). 각 작은 그림에서 한 사람의 두 날(placebo, buprenorphine)을 선으로 이었다. placebo 는 파란 동그라미, buprenorphine 은 주황빛 네모.
- **그림 안 칸 아래에 적힌 숫자(평균 차이와 95% 신뢰구간)**: 위 행 +25.66 [15.49, 35.84] / +6.31 [−11.44, 24.06] / +29.92 [19.58, 40.26]. 아래 행 −4.71 [−8.05, −1.36] / −3.59 [−5.91, −1.26] / +0.78 [−4.94, 6.50].
- **그림 맨 아래 주석**: 「Differences: additional drop = placebo minus buprenorphine (percentage points); minimum ventilation = buprenorphine minus placebo (L/min). Minimum is the nadir within 10 minutes. Percentages use each participant's own visit baseline.」 그리고 「Before fentanyl, ventilation was already lower on the buprenorphine day … Healthy high −14.79 [−19.28, −10.30]; Healthy low −11.51 [−18.01, −5.00]; Tolerant −10.93 [−18.17, −3.69].」
- **읽는 법(순서)**: ① 위 행: 선이 오른쪽에서 내려가면 부프레노르핀 날에 덜 떨어진 것이다(두 날의 차이가 양수). ② 아래 행: 선이 내려가면 부프레노르핀 날의 가장 낮은 숨이 더 낮다. ③ 칸 아래 숫자가 그 무리의 평균 차이다. ④ 구간이 0 을 걸치면 방향을 말할 수 없다(Healthy low 위 행, Tolerant 아래 행).
- **그림이 말하지 않는 것**: 여섯 번 비교한 것의 보정(p 값 보정은 본문에 있다. 그림 안 구간은 보정하지 않은 값이다). 위험이나 안전. 날 순서의 영향(Tolerant 는 순서가 고정이다).
- **주의**: 위 행과 아래 행은 차이의 부호 방향이 서로 반대로 정의돼 있다(위 = 가짜약 − 부프레노르핀, 아래 = 부프레노르핀 − 가짜약). 본문에 옮길 때 「줄어드는 쪽」과 「더 낮은 쪽」으로 풀어 쓰고 부호만 베끼지 않는다.


<!-- ===== fig06.md ===== -->

# 그림 6 카드 (fig06) — 18명 중 12명은 두 가지 재는 법이 서로 다른 방향을 가리킨다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 3.1 의 끝(「우연이 아닌지 확인」 두 문단 뒤). 정답지: `04_results_a.md` 그림 6 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig06.py`(옛 이름 r35_discordance.py). 읽는 자료 `stage04_people.csv` 의 열 drop_difference_pp, minimum_difference_L_min, discordant(18줄). 출력 `fig06.png`.
- **그림 속 영어 제목**: "For twelve of eighteen people the two endpoints disagree".
- **그린 것**: 점 18개의 사분면 그림. 가로 = 「Additional drop, placebo minus buprenorphine (percentage points)」, 세로 = 「Lowest breath, buprenorphine minus placebo (L/min)」. 점 하나가 한 사람. 가로·세로 0 선이 있다.
  - 모양이 무리다: 동그라미 Healthy high, 네모 Healthy low, 세모 Tolerant. 색은 무리가 아니라 「그 사람의 두 지표가 같은 쪽을 가리키는가」다: 자주색 = 엇갈림(12명), 검정 = 그 밖.
  - 네 칸의 이름: 왼쪽 위 「bigger drop, higher breath」, 오른쪽 위 「smaller drop, higher breath」, 왼쪽 아래 「worse on both」, 오른쪽 아래(분홍 칠) 「smaller drop, yet a LOWER lowest breath — 12 of 18 people are in here」.
- **칸별 사람 수**: 오른쪽 아래 12(Healthy high 5/5, Healthy low 3/5, Tolerant 4/8), 오른쪽 위 4(모두 Tolerant), 왼쪽 아래 2(모두 Healthy low), 왼쪽 위 0. 합 18.
- **그림 아래 글**: 「Shape is the group; colour is only whether that person's two endpoints point the same way.」 「The zero lines are arithmetic, not clinical thresholds. Each point is one person, not a mean.」
- **읽는 법(순서)**: ① 점이 오른쪽에 있을수록 부프레노르핀 날에 숨이 덜 떨어졌다. ② 점이 아래에 있을수록 부프레노르핀 날의 가장 낮은 숨이 더 낮다. ③ 오른쪽 아래 분홍 칸이 「덜 떨어졌는데 가장 낮은 숨은 더 낮은」 사람들이다. ④ 12 를 센다.
- **그림이 말하지 않는 것**: 무리 평균, 위험·안전의 선, 어느 한 지표가 맞다는 판정.
- **주의**: 색과 모양의 역할을 바꾸지 않는다(색 = 엇갈림 여부, 모양 = 무리).


<!-- ===== fig07.md ===== -->

# 그림 7 카드 (fig07) — 두 약은 뮤에서 만나고 나머지 수용체에서는 갈라진다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 3.3 의 끝(표 2 와 그 설명 뒤). 정답지: `04_results_a.md` 그림 7 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig07.py`(옛 이름 r03_receptor_dumbbell.py). **숫자가 코드 안에 직접 적혀 있다**(옮길 때 BindingDB 입체 일치 기록 파일에서 읽도록 바꿀 것). 출력 `fig07.png`.
- **그림 속 영어 제목**: "The two drugs meet at mu and separate everywhere else".
- **그린 것**: 수용체 네 줄(Mu, Kappa, Delta, NOP). 줄마다 두 점을 가로로 놓고 선으로 이었다. 파란 점 buprenorphine, 주황 점 fentanyl. 가로축은 로그 눈금의 Ki(nmol/L) — **오른쪽일수록 덜 단단히 붙는다**.
- **줄별 값(Ki, nmol/L)**: Mu 부프 1.5 / 펜타닐 1.6 → 「same」, Kappa 0.71 / 255 → 「359x apart」, Delta 4.5 / 570 → 「127x apart」, NOP 부프 77 / 펜타닐 「fentanyl: no record」.
- **그림 아래 글**: 「Stereochemistry-matched records only. Mu n=5 and n=15; kappa n=6 and n=5; delta n=4 and n=7.」 「The single NOP record is one measurement, not an estimate.」
- **읽는 법(순서)**: ① 두 점이 겹치면 두 약의 붙는 세기가 같다(Mu). ② 선이 길면 많이 다르다(Kappa, Delta). ③ NOP 는 한쪽 점만 있다.
- **그림이 말하지 않는 것**: 켜는 정도(그건 표 2). 사람에서의 효과. 어느 수용체가 호흡에 쓰이는지.
- **주의**: 한글 문서판 그림에는 Mu 줄에 붉은 테두리가 있다. 이는 2026-12-14 사용자 요청(「SAME 이라고만 되어 있어 티가 안 난다, 빨간 테두리로 강조」)으로 한글 문서 안의 그림 파일에 직접 덧그린 것이고 코드에는 없다. **2026-12-15 사용자 결정: 영어 보고서 그림도 Mu 줄에 같은 붉은 테두리를 넣는다.** 테두리는 `fig07.py` 안에서 코드로 그린다(문서 안 그림에 덧그리지 않는다). 그림 안 글자나 숫자는 바뀌지 않는다. 그러니 이 카드의 설명은 테두리가 있는 그림 기준이다. 읽는 법 ①(두 점이 겹치면 같다)의 「Mu 줄」을 테두리로 둘러 강조했다. 「359배」는 부프레노르핀이 카파에 더 세게 붙는다는 말이 아니라 두 약의 **거리**다. 「5.2배」는 철회된 값이라 그림에 없다.


<!-- ===== fig08.md ===== -->

# 그림 8 카드 (fig08) — 측좌핵에서 여덟 중 일곱이 움직였고, 약물 표적은 움직이지 않았다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 3.5 의 끝(두 모형 문단 뒤). 정답지: `04_results_b.md` 그림 8 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig08.py`(옛 이름 r36_oud_expression.py). 읽는 자료 `oud_selected_sensitivity.csv`(16줄 = 8 유전자 × 2 부위). 출력 `fig08.png`.
- **그림 속 영어 제목**: "Seven of eight move in the accumbens; the drug target does not".
- **그린 것**: 유전자 여덟 줄(위에서부터 OPRM1, GNB2, GRK6, GRK2, CHRNB2, OGFR, ADRA2C, VGF). 줄마다 점 둘을 세로 0 선 양쪽으로 놓고 선으로 이었다. **동그라미 = 배외측 전전두피질(DLPFC), 네모 = 측좌핵(NAC)**. **속이 찬 점 = 부위별 BH 보정 FDR 이 0.05 미만**, 빈 점 = 넘지 못함. OPRM1 줄은 자주색 이름과 자주색 점이다.
- **그림 안에 적힌 말**: 「NAC: 7 of 8 filled」, 「DLPFC: 0 of 8」, 「circle = DLPFC, square = NAC, filled = regional BH FDR below 0.05」, 가로축 「adjusted coefficient on log2(1 + CPM), OUD minus control」.
- **그림 아래 글**: 「Every DLPFC marker is hollow: nothing there reached the threshold, so the regions are not interchangeable.」 「OLS coefficients, not count-model fold changes. The donors are not the respiratory participants.」 「OUD and overdose death cannot be separated in this donor sample.」
- **읽는 법(순서)**: ① 동그라미는 모두 비어 있다(전전두피질에서 아무것도 안 움직였다). ② 네모 중 일곱은 찬 점이고 0 의 왼쪽(줄어드는 쪽)이다. ③ OPRM1 의 네모만 비어 있다. ④ VGF 가 가장 왼쪽(−1.17)이다.
- **그림이 말하지 않는 것**: 일곱의 원인. 일곱이 약물 표적이라는 것. 진단만 넣은 모형의 결과(그림은 나이·성별 등을 보정한 모형 하나만 그렸다).
- **주의**: 이 그림은 「OPRM1 이 안 움직였다」를 그 둘레와 나란히 놓아 보이려고 그렸다. 「OPRM1 에 효과가 없다」가 아니다.


<!-- ===== fig09.md ===== -->

# 그림 9 카드 (fig09) — 드물었고, 아홉 건 모두 올랐다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 3.6 의 숫자 문단 뒤. 정답지: `04_results_b.md` 그림 9 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig09.py`(옛 이름 r40_withdrawal_cases.py). 읽는 자료 `withdrawal_cases_table2.csv`(9줄: 사례 번호, 기준 COWS, 최고 COWS). 출력 `fig09.png`.
- **그림 속 영어 제목**: "Rare, and every one of the nine rose".
- **그린 것**: 두 칸.
  - 왼쪽 「9 of 1,200 emergency patients」: 작은 네모 1,200칸의 격자에서 9칸만 자주색. 아래 「0.76% (95% CI 0.35 to 1.43)」와 「Rare. "Buprenorphine precipitates withdrawal" overstates it.」
  - 오른쪽 「Rises of 6 to 19 points」: 가로 두 점(before, peak), 세로 COWS 점수. 사례 하나가 선 하나. 사례 9 는 점선과 세모, 「case 9 is a floor: the record stops at above 30」(기준 29, 최고 30 초과).
- **그림 아래 글**: 「The same push that keeps fentanyl off the receptor starts the withdrawal. One mechanism, two directions.」 「All nine tested positive for fentanyl, seven for more than one drug, and all nine recovered.」 「A different set of people from the eighteen pairs. No nine-case mean was observed, so none is drawn.」
- **읽는 법(순서)**: ① 왼쪽: 1,200 중 9 는 드물다. ② 오른쪽: 그 아홉은 모두 올랐고 6~19점(사례 9 는 정확값 모름).
- **그림 안에 적힌 숫자**: 9, 1,200, 0.76%, 0.35~1.43, 6~19, 29, >30, 7(다른 약도 검출).
- **그림이 말하지 않는 것**: 부프레노르핀이 금단을 일으킨다는 인과, 위험률, 18명과의 비교.
- **주의**: 「all nine recovered」(아홉 모두 회복)는 그림 안 글이며 본문(3.6)에는 없다. 본문에 쓰려면 근거를 다시 확인해야 하므로 **본문에 옮기지 않는다**. 「드물다」와 「아홉 다 올랐다」를 둘 다 말한다.


<!-- ===== fig10.md ===== -->

# 그림 10 카드 (fig10) — 결론을 지탱하는 연결과 그렇지 않은 연결

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 4.1 의 끝. 정답지: `05_discussion.md` 그림 10 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig10.py`(옛 이름 r26_evidence_thickness.py). 읽는 자료 파일 없음(숫자가 코드 안에 직접 적혀 있다). 출력 `fig10.png`.
- **그림 속 영어 제목**: "The thinnest link is the one from the gene to the harm".
- **그린 것**: 가로 막대 네 개를 위에서 아래로. 막대 안 숫자는 그 연결 뒤에 쌓인 자료 수이고 **굵기는 숫자를 따른다**. 막대 위 작은 글은 연결의 종류(drug -> harm, drug -> gene, gene -> harm, our data).
  1. 「Both drugs are linked to respiratory failure」 — 26(오른쪽 글: fentanyl 19 papers, buprenorphine 7 papers).
  2. 「Both drugs bind OPRM1」 — 20(Ki records n=5 and n=15, PDB structure 8EF5).
  3. 「OPRM1 is linked to respiratory failure」 — **1**, 가는 선, 자주색 글씨 「one paper」.
  4. 「What we measured ourselves」 — 18(18 paired ventilation records).
- **그림 아래 글**: 「the number on each line is how many source items stand behind it (papers, records, structures); thickness follows it, but only the thin one is meant to be read by eye」 「The conclusion about breathing rests on the first and the last link, not on the third.」 「The third is used only as the connector of the shared-gene set, and its single paper is always named.」
- **읽는 법(순서)**: ① 숫자가 크면 막대가 굵다. ② 세 번째만 가늘다. ③ 결론은 첫째와 넷째 막대에서 나오고 가운데(세 번째)는 두 집합을 잇는 고리로만 쓴다.
- **그림이 말하지 않는 것**: 효과의 크기. 논문·기록·구조 한 건의 무게가 같다는 뜻도 아니다(「자료의 수」다).
- **주의**: 숫자를 합치지 않는다(26 + 20 + 18 은 의미 없다). 「one paper」의 논문 이름은 본문에 적지 않는다(참고문헌에만 있다).


<!-- ===== fig11.md ===== -->

# 그림 11 카드 (fig11) — 크기순 막대만으로는 개인차를 가릴 수 없다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 4.3, 첫 문단(질문을 둘로 나눈 문단) 뒤. 정답지: `05_discussion.md` 그림 11 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig11.py`(옛 이름 r43_response_vs_effect.py). 읽는 자료 `stage04_people.csv`(18줄, 열 drop_difference_pp). 출력 `fig11.png`.
- **그림 속 영어 제목**: "Ranking alone cannot show individual differences". 소제목 「Buprenorphine minus placebo, one bar per person, ranked」.
- **그린 것**: 세로 막대 18개를 작은 것부터 크기순으로. 막대 하나가 한 사람(가로 눈금은 사람 번호 105, 1104, 1207, 112, …, 208). 세로축 이름은 「protection (pp)」, 범위 대략 −12.6 ~ +38.5.
- **그림 안에 적힌 말(자주색)**: 「This shape cannot show individual differences in protection. Ranking turns within-person noise into apparent structure.」 아래 회색 글: 「Each person has one difference only. One difference mixes buprenorphine's protection with that day's noise, and the two cannot be told apart without a second pair of days.」
- **읽는 법(순서)**: ① 막대는 계단처럼 오른쪽으로 오른다. ② 그러나 이 모양은 잡음만 있어도 생긴다. ③ 그래서 계단은 개인차의 증거가 아니다. 이 그림은 「이렇게 읽지 말라」를 보이려는 그림이다.
- **그림이 말하지 않는 것**: 개인차가 있다는 것도, 없다는 것도.
- **주의**: **축 이름의 「protection」은 보고서 본문에서 「숨이 덜 떨어진 정도」(가짜약 날 하락폭 − 부프레노르핀 날 하락폭, 퍼센트포인트)로 풀어 쓴다.** 「보호」「보호 효과」라는 낱말을 본문의 결과로 쓰지 않는다. 막대 높이는 「높을수록 더 보호」가 아니다.


<!-- ===== fig12.md ===== -->

# 그림 12 카드 (fig12) — 부프레노르핀 1 mg 당 혈중 농도가 사람 사이에서 2.5배 차이가 난다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 4.3, 그림 11 설명 뒤. 정답지: `05_discussion.md` 그림 12 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig12.py`(옛 이름 r46_exposure_per_mg.py). 읽는 자료 `data/individual/zenodo_exposure_response.json`(18줄: 사람 번호, 무리, 농도 ÷ 용량, 가장 낮은 숨 차이, 하락폭 차이). 출력 `fig12.png`.
- **그림 속 영어 제목**: "Buprenorphine exposure per milligram varies 2.5-fold between people". 범례 세 개: Healthy high(진한 파랑), Healthy low(연한 파랑), Tolerant(갈색).
- **그린 것**: 두 칸.
  - 왼쪽: 사람 18명을 「농도 ÷ 용량」(ng/mL per mg given) 큰 순으로 위에서 아래로 늘어놓은 점 그림(줄 이름은 사람 번호 1104, 101, 1207, …, 206). 점은 무리 색. 가장 높은 값은 약 3.24(1104), 가장 낮은 값은 약 1.31(206). 자주색 글 「2.5-fold, CV 23%」.
  - 오른쪽: 가로 = 같은 농도 ÷ 용량(1.5~3.0), 세로 = 「protection (pp)」, 점 18개. 자주색 글 「r = −0.52」.
- **그림 아래 글**: 「Tolerant patients received up to thirty times the dose of healthy volunteers, so the two ends of the right panel are not exchangeable. The correlation is reported, not interpreted as cause.」
- **읽는 법(순서)**: ① 왼쪽: 같은 용량을 맞아도 몸에 남은 농도가 사람마다 달랐다(2.5배). ② 오른쪽: 농도가 높은 사람이 오히려 「protection」이 작은 쪽에 많았다(음의 상관). ③ 사람 18명뿐이고 무리마다 용량 범위가 다르다.
- **그림이 말하지 않는 것**: 원인, 펜타닐 농도(이 농도는 **부프레노르핀**의 것이다), 사람 안에서의 반복 측정.
- **주의**: 「protection」은 그림 11 과 같이 본문에서 「숨이 덜 떨어진 정도」로 풀어 쓴다. 상관은 예상(농도가 높을수록 더 보호)과 **반대 방향**이다. 그러나 근거로 쓰지 않는다.


<!-- ===== fig13.md ===== -->

# 그림 13 카드 (fig13) — 사람 사이 변동을, 검정된 모든 유전자를 배경으로 놓고 본 것

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 4.3 의 끝. 정답지: `05_discussion.md` 그림 13 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig13.py`(옛 이름 r47_cv_against_background.py). 읽는 자료 `geo_cv_genes.csv`(부위, 유전자 기호, 발현 가운뎃값 CPM, 변동계수 CV; 유전자마다 한 줄, 두 부위 합쳐 약 3만 4천 줄). 출력 `fig13.png`.
- **그림 속 영어 제목**: "Variation between people, against the background of every tested gene".
- **그린 것**: 점 그림 두 장(왼쪽 측좌핵 「NAC median CV 22.4%」, 오른쪽 전전두피질 「DLPFC median CV 16.8%」). 가로 = 20 명 기증자에 걸친 발현 가운뎃값(CPM, 로그 눈금), 세로 = 기증자 사이 변동계수(%). **회색 점 구름 = 검사한 유전자 전부**, 회색 곡선 = 발현량 구간별 CV 의 가운뎃값, 점선 = 그 부위 전체의 가운데 CV.
  - 이름표가 붙은 점: NAC — PDYN 53%(자주색), OPRM1 31%, ABCB1 26%, ARRB2 12%. DLPFC — PDYN 35%(자주색), OPRM1 17%, ABCB1 26%, ARRB2 10%.
- **그림 아래 글**: 「The grey curve is the median CV at each expression level: variability is normal, and it falls as expression rises. PDYN is the departure. ARRB2 is steadier than its neighbours. Neither is a case-control claim.」
- **읽는 법(순서)**: ① 곡선은 「발현량이 비슷한 유전자의 보통 변동」이다. ② 점이 곡선 근처면 그 유전자의 변동은 평범하다(OPRM1). ③ 점이 곡선보다 훨씬 위면 유난히 들쭉날쭉하다(PDYN). ④ 곡선보다 아래면 유난히 안정적이다(ARRB2).
- **그림이 말하지 않는 것**: 대조군과의 비교(기증자는 모두 아편 사용장애 20명이다). 이 변동이 숨이 덜 떨어지는 정도와 이어지는지. 부위끼리의 비교(부위마다 배경이 다르다).
- **주의**: 31%와 17% 는 부위가 다르다(측좌핵 31, 전전두피질 17). 부위를 빼고 쓰지 않는다. 본문 4.3 은 PDYN·ARRB2·OPRM1 만 말하고 ABCB1 은 말하지 않는다(그림에는 있으나 본문에 쓸 필요 없다).


<!-- ===== fig14.md ===== -->

# 그림 14 카드 (fig14) — 두 승인 라벨 모두 불면과 우울을 적는다

이 카드는 그림을 못 보는 Solar 를 위한 설명이다. 그림이 무엇을 그렸고 어떻게 읽는지, 그림 안에 어떤 글자와 숫자가 있는지를 적었다. 이 그림으로 무엇을 말할 수 있는지(정답 해석)는 `skill/answer_key/` 의 해당 항목에 있다.

- **놓는 자리**: 4.4, 표 6 과 「나머지 자료」 문단 뒤. 정답지: `05_discussion.md` 그림 14 항목.
- **만드는 코드와 자료**: 코드 `experiment/fig14.py`(옛 이름 r41_label_psychiatric.py). 읽는 자료 파일 없음(라벨에서 옮긴 숫자가 코드 안에 있다. 새 폴더에서는 라벨 원문을 `data/` 에 두고 읽게 바꿀 것). 출력 `fig14.png`.
- **그림 속 영어 제목**: "Both labels carry insomnia and depression".
- **그린 것**: 두 칸이 **같은 줄을 공유**한다.
  - 왼쪽 「Fentanyl label: rates, with placebo」: Insomnia 줄에 점 둘(placebo 7%, 약 10%), Depression 줄에 점 둘(placebo 0%, 약 1%). 범례 「orange = on the drug, ink = on placebo」.
  - 오른쪽 「Buprenorphine: the same two」: Insomnia 「no rate given」, Depression 「no rate given」, 가는 선 아래 Anxiety 「on this label only」.
- **그림 아래 글**: 「The two rows above the rule run straight across: those terms are on both labels. No number crosses the gap.」 「A term with no rate is not a rate of zero. Only the fentanyl label was written with a placebo column.」 「Rates come from a table, not from a test. Ten against seven is a difference in a document, not a result.」
- **읽는 법(순서)**: ① 선 위의 두 줄(불면, 우울)은 두 라벨에 모두 있다. ② 숫자는 펜타닐 쪽에만 있다. ③ 선 아래 불안은 부프레노르핀 라벨에만 있다.
- **그림 안에 적힌 숫자**: 10% / 7%, 1% / 0%.
- **그림이 말하지 않는 것**: 두 라벨의 비율 비교(부프레노르핀 쪽에 비율이 없다). 두 약이 증상을 일으켰다는 것. 가짜약과의 차이가 통계적으로 유의한지(검정한 값이 아니다).
- **주의**: 「no rate given」을 0 으로 읽지 않는다.


<!-- ===== table1.md ===== -->

# 표 1 카드 (table1) — 펜타닐·부프레노르핀 피 속 농도의 두 날 비

이 카드는 Solar 를 위한 것이다. **표는 Solar 가 쓰지 않는다. 우리가 만든 `report/assets/tables/tableN.csv` 를 배치할 때 정해진 자리에 끼운다.** Solar 는 표 위아래의 설명 글만 쓴다. 표의 줄 내용과 정답 해석은 `skill/answer_key/` 의 해당 항목에만 있고, 이 카드에는 읽는 법과 만드는 곳과 주의만 적는다(같은 내용을 두 군데 적으면 서로 어긋날 수 있어서다).

- **놓는 자리**: 3.2, 「표 위 한 줄」(「1 이면 두 날이 같다. 표의 부프레노르핀 줄은 분모가 부프레노르핀만 맞은 날이다」) 바로 아래. 정답지: `04_results_a.md` 표 1.
- **모양**: 머리글 1줄 + 3줄, 7열. 영어 머리글(고정, 7개): Analyte / Group / n / Window and metric / Numerator over denominator / Ratio of the two days / 95% CI. 「위 / 아래」(분자·분모)는 한 칸이다. 7열을 지킨다.
- **만드는 코드와 자료**: 코드 `experiment/table1.py`(옛 `check_pair_pk.py` 의 결과 읽기). 읽는 자료 `pk_first_summary.csv`(펜타닐 2줄: PART A 건강인, PART B 아편 내성)와 `pk_reverse_summary.csv`(부프레노르핀 1줄). 열: n, geomean_paired_ratio, CI95_low, CI95_high. 출력 `table1.csv`.
- **열 읽는 법**: 「두 날의 비」는 분자 날의 노출 ÷ 분모 날의 노출이다. 1 이면 같다. 「95% CI」는 참값이 있을 만한 범위다. 범위가 1 을 걸치면 두 날이 다르다고 말할 수 없다. 「노출 넓이」는 농도 곡선 아래 넓이, 「평균 농도」는 그 구간의 평균이다.
- **핵심 숫자**: 1.060 [0.911, 1.233] / 1.062 [0.976, 1.155] / 0.970 [0.866, 1.087]. n = 8, 8, 5.
- **표 옆 글에 꼭 들어갈 것**: 「95% CI」 풀이, 「범위가 1 을 걸친다」, 「농도가 달라졌다는 증거를 찾지 못했다」, 「윗끝 1.233 이라 약 23% 높을 가능성은 남는다」.
- **말하지 않는 것**: 「농도가 같다」, 「간 대사는 관여하지 않는다」.


<!-- ===== table2.md ===== -->

# 표 2 카드 (table2) — 같은 수용체를 두 약이 얼마나 켜는가

이 카드는 Solar 를 위한 것이다. **표는 Solar 가 쓰지 않는다. 우리가 만든 `report/assets/tables/tableN.csv` 를 배치할 때 정해진 자리에 끼운다.** Solar 는 표 위아래의 설명 글만 쓴다. 표의 줄 내용과 정답 해석은 `skill/answer_key/` 의 해당 항목에만 있고, 이 카드에는 읽는 법과 만드는 곳과 주의만 적는다(같은 내용을 두 군데 적으면 서로 어긋날 수 있어서다).

- **놓는 자리**: 3.3, 소제목 「같은 수용체인데 켜는 정도가 다르다」 바로 아래. 정답지: `04_results_a.md` 표 2.
- **모양**: 머리글 1줄 + 2줄, 3열. 영어 머리글(고정): Drug / G-alpha-i1 maximal activation (% DAMGO), mean ± SEM / G-alpha-oA maximal activation (% DAMGO), mean ± SEM.
- **만드는 코드와 자료**: 코드 `experiment/table2.py`(옛 `enhance_evidence.py`). 읽는 자료 `assay_source_rows.csv`(Saidak 등 2006 표 1을 옮긴 것: 약, 두 단백질의 최대 활성). EC50 열과 원문의 별표는 이 보고서가 뺐다(이유는 옛 `assay.md` 에 있다: 이 보고서는 원문 검정을 해석하지 않는다). 출력 `table2.csv`.
- **열 읽는 법**: 숫자는 DAMGO(수용체를 끝까지 켜는 기준 약)를 100 으로 놓은 최대 활성(%)이다. ± 뒤는 표준오차다(신뢰구간이 아니다). 두 단백질(Gα-i1, Gα-oA)은 수용체가 켜질 때 세포 안에서 신호를 받는 단백질이다.
- **핵심 숫자**: 펜타닐 69±4, 72±3 / 부프레노르핀 29±4, 48±2.
- **표 옆 글에 꼭 들어갈 것**: 사람 뮤 수용체를 HEK293 세포막에 발현시켜 각 약을 따로 넣고 쟀다는 것, DAMGO = 100, 표준오차, 「같은 자리에 붙으면서 절반만 켠다」(어림말).
- **말하지 않는 것**: 붙는 세기(Ki)와 켜는 정도를 섞기, 사람에서의 효과, 두 약을 섞은 값, 순위.


<!-- ===== table3.md ===== -->

# 표 3 카드 (table3) — ClinPGx 가 짚어준 변이 여섯 개

이 카드는 Solar 를 위한 것이다. **표는 Solar 가 쓰지 않는다. 우리가 만든 `report/assets/tables/tableN.csv` 를 배치할 때 정해진 자리에 끼운다.** Solar 는 표 위아래의 설명 글만 쓴다. 표의 줄 내용과 정답 해석은 `skill/answer_key/` 의 해당 항목에만 있고, 이 카드에는 읽는 법과 만드는 곳과 주의만 적는다(같은 내용을 두 군데 적으면 서로 어긋날 수 있어서다).

- **놓는 자리**: 3.4, 소제목 「ClinPGx 가 짚어준 변이 여섯 개」 아래 도입 문단 바로 뒤. 정답지: `04_results_b.md` 표 3.
- **모양**: 머리글 1줄 + 6줄, 4열. 영어 머리글(고정): Variant / Gene / Does it change the protein? / Prediction. 줄 순서는 정답지의 순서(rs1799971, rs1045642, rs2032582, rs4680, rs1128503, rs2242480)로 고정한다.
- **만드는 코드와 자료**: 코드 `experiment/table3.py`는 **새로 만든다**(옛 꾸러미에는 이 표를 만드는 코드가 없고, 자료만 있었다). 읽는 자료: 변이 여섯 개 = `data/pharmacogenomics/raw/` 의 ClinPGx 기록, 단백질 변화·예측 = `data/individual/vep_summary.json`(Ensembl VEP 요약: protein_changing, sift, polyphen). 출력 `table3.csv`.
- **열 읽는 법**: 「단백질이 바뀌나」는 VEP 의 protein_changing(바뀐다/바뀌지 않는다). 「예측」은 PolyPhen 위주의 한 줄이다(SIFT 와 PolyPhen 은 변이가 단백질에 해로운지 컴퓨터로 예측하는 도구). 예측 없음 = VEP 가 예측을 주지 않은 변이.
- **핵심 숫자**: 넷은 바뀌고 둘은 바뀌지 않는다. 숫자 열은 없다.
- **표 옆 글에 꼭 들어갈 것**: 「예측은 예측이지 사람에게서 잰 값이 아니다」, rs1799971 은 도구에 따라 엇갈린다, gnomAD 의 OPRM1 값(27 / 31.8 / 0.85 / 1.17)은 표 밖 문단에 있다.
- **말하지 않는 것**: 「해롭다/무해하다」 단정, 「위험 변이」, 우리 18명에게서 잰 값이라는 말.


<!-- ===== table4.md ===== -->

# 표 4 카드 (table4) — 아편 사용장애 뇌에서 OPRM1 은 달라졌나

이 카드는 Solar 를 위한 것이다. **표는 Solar 가 쓰지 않는다. 우리가 만든 `report/assets/tables/tableN.csv` 를 배치할 때 정해진 자리에 끼운다.** Solar 는 표 위아래의 설명 글만 쓴다. 표의 줄 내용과 정답 해석은 `skill/answer_key/` 의 해당 항목에만 있고, 이 카드에는 읽는 법과 만드는 곳과 주의만 적는다(같은 내용을 두 군데 적으면 서로 어긋날 수 있어서다).

- **놓는 자리**: 3.5, 첫 문단 바로 뒤(그림 8 앞). 정답지: `04_results_b.md` 표 4.
- **모양**: 머리글 1줄 + 2줄, 5열. 영어 머리글(고정): Region / OPRM1 adjusted expression difference (log2(1+CPM)) / OPRM1 FDR (BH) / Neuroactive ligand-receptor pathway (hsa04080), significant/tested / Morphine addiction pathway (hsa05032), significant/tested. 줄 순서: DLPFC, NAC.
- **만드는 코드와 자료**: 코드 `experiment/table4.py`(옛 `check_oud_expression.py` 의 결과 읽기). 읽는 자료 `oud_endpoint_overlap.csv`(OPRM1 행: adjusted_log2FC, adjusted_FDR)와 `oud_pathway_overlap.csv`(경로별 tested, BH_hits). 원자료는 GEO GSE174409(`oud_regional_de.csv.gz`). 출력 `table4.csv`.
- **열 읽는 법**: 「+0.06961」 같은 값은 발현량 차이(OUD 기증자 − 대조), 단위는 log2(1+CPM)이고 1 이 약 두 배다. FDR 은 여러 유전자를 한꺼번에 검정할 때 잘못 걸린 비율을 줄이도록 보정한 값이다(0.05 아래가 통과). 분수 「4/197」은 「달라진 유전자 / 뇌에서 발현되어 검사할 수 있었던 유전자」다.
- **핵심 숫자**: DLPFC +0.06961, 0.82851, 0/189, 0/76. NAC −0.20701, 0.53042, 4/197, 3/76.
- **표 옆 글에 꼭 들어갈 것**: 분수의 뜻(위쪽 칸의 0 은 유전자가 없다는 뜻이 아니다), log2(1+CPM) 과 FDR 풀이, 「두 모형(진단만 / 나이·성별 등 보정)을 둘 다 돌렸다」(`04_results_b.md` U2 참고).
- **말하지 않는 것**: 「OPRM1 이 줄었다/늘었다」, 「정상이다」, 경로에 유전자가 없다는 뜻으로 0 을 읽기.


<!-- ===== table5.md ===== -->

# 표 5 카드 (table5) — 연결로 말할 수 있게 된 아홉 가지

이 카드는 Solar 를 위한 것이다. **표는 Solar 가 쓰지 않는다. 우리가 만든 `report/assets/tables/tableN.csv` 를 배치할 때 정해진 자리에 끼운다.** Solar 는 표 위아래의 설명 글만 쓴다. 표의 줄 내용과 정답 해석은 `skill/answer_key/` 의 해당 항목에만 있고, 이 카드에는 읽는 법과 만드는 곳과 주의만 적는다(같은 내용을 두 군데 적으면 서로 어긋날 수 있어서다).

- **놓는 자리**: 3.7, 도입 문단 바로 뒤(3장의 끝). 정답지: `04_results_b.md` 표 5.
- **모양**: 머리글 1줄 + 9줄, 3열. 영어 머리글(고정): # / What can now be said / Basis. 번호 1~9 의 순서가 고정이다(본문이 「3.7 의 6번」처럼 번호로 가리킨다).
- **만드는 코드와 자료**: 코드 `experiment/table5.py`는 **새로 만든다**. 옛 꾸러미에는 이 표를 만드는 코드가 없고, 한글 문서에 손으로 쓴 표였다. 줄의 재료: 1·2·3·5·7·8번은 `data/source_map/outcomes.csv`(결과 6줄: did_not_join, same_receptor, shared_node, psychiatric, between_people, who_measured)의 문장과 숫자, 4번은 `pk_first_summary.csv`(1.06, 1.06), 6번은 `oud_pathway_overlap.csv`·`oud_endpoint_overlap.csv`, 9번은 `withdrawal_change.csv`와 응급실 논문 기록. 출력 `table5.csv`.
- **열 읽는 법**: 「What can now be said」는 한 줄 결론, 「Basis」는 어느 자원과 어느 자원을 이어서 그 말이 나왔는지와 핵심 숫자다.
- **핵심 숫자**: 줄마다 정답지에 있다(1 빈손 / 2 102·70 / 3 13·14·6 / 4 1.06 / 5 22·8·748·64 / 6 40명 / 7 세 변이 / 8 14·8·22·18 / 9 1,200·9·6~19).
- **주의**: 그림 3 의 「6 findings」와 이 표의 9줄은 서로 다른 목록이다(섞지 않는다). 이 표는 새 결과를 더하지 않고 앞 절의 결과를 자원 연결 기준으로 다시 묶은 것이다.
- **표 옆 글에 꼭 들어갈 것**: 「한 줄이 하나이고 오른쪽 칸은 어느 자원을 이어서 나온 말인지」, 「빈손으로 끝난 연결도 한 줄 넣었다」.
- **말하지 않는 것**: 줄 추가·삭제, 4번·6번을 「영향이 없다」로 쓰기(「차이를 찾지 못했다」), 5번을 「일으킨다」로 쓰기.


<!-- ===== table6.md ===== -->

# 표 6 카드 (table6) — 이 짝과 정신질환이 맞닿는 여섯 자리

이 카드는 Solar 를 위한 것이다. **표는 Solar 가 쓰지 않는다. 우리가 만든 `report/assets/tables/tableN.csv` 를 배치할 때 정해진 자리에 끼운다.** Solar 는 표 위아래의 설명 글만 쓴다. 표의 줄 내용과 정답 해석은 `skill/answer_key/` 의 해당 항목에만 있고, 이 카드에는 읽는 법과 만드는 곳과 주의만 적는다(같은 내용을 두 군데 적으면 서로 어긋날 수 있어서다).

- **놓는 자리**: 4.4, 첫 문단(질문과 자료의 한계) 바로 뒤. 정답지: `05_discussion.md` 표 6.
- **모양**: 머리글 1줄 + 6줄, 2열. 영어 머리글(고정): Where it meets / What came out. 줄 머리표 ①~⑥ 의 순서가 고정이다(본문의 「①②④」, 「③⑥」과 3.5 의 「4.4 표의 ⑥」이 가리킨다).
- **만드는 코드와 자료**: 코드 `experiment/table6.py`는 **새로 만든다**(옛 꾸러미에 이 표를 만드는 코드가 없다). 줄의 재료: ① CTD 의 OPRM1 질환 목록(`gene_diseases.csv`: 22개 중 「Mental disorder」 8개), ② Open Targets 요약(`opentargets_summary.json`: 748개, 정신질환 64개), ③ WHO ATC 코드(`data/source_map/source_items.csv`), ④ CTD 의 약-질환 목록(`chem_diseases_buprenorphine.csv` 59개 중 12, `chem_diseases_fentanyl.csv` 100개 중 8), ⑤ FAERS(openFDA) 우울 신고 비율, ⑥ 승인 라벨과 응급실 논문 기록. 출력 `table6.csv`.
- **열 읽는 법**: 「What came out」 칸의 마지막에 그 줄이 말하지 않는 것(견줄 바탕이 없다, 서류상의 분류다, 검정한 값이 아니다 등)이 한 문장 붙어 있다.
- **핵심 숫자**: ① 22 중 8 ② 748 중 64 ③ 분류 코드(표 칸에만 쓴다, 본문 문장에는 쓰지 않는다) ④ 59 중 12, 100 중 8 ⑤ 2.93% / 2.94% ⑥ 1,200 중 9.
- **주의(자료 확인이 덜 된 곳)**: ② 의 점수 0.69·0.64·0.61 과 ④ 의 「더 좁은 기준 9개와 2개」, ⑤ 의 신고 건수(125,690 / 116,100)는 원자료로 다시 세지 못했다(`05_discussion.md` 의 「____」). 새 폴더로 옮길 때 원자료를 함께 옮기거나, 옮길 수 없으면 그 숫자를 뺀다.
- **표 옆 글에 꼭 들어갈 것**: 「표의 여섯 줄은 무게가 같지 않다」(견줄 바탕 없는 ①②④, 문서에 적힌 ③⑥, 차이가 없던 ⑤), 마지막 문장은 「…가능성이 있는 자리가 나왔다는 것이다」.
- **말하지 않는 것**: 「정신질환을 일으킨다」, 「OPRM1 이 정신질환 유전자다」, ⑤ 를 「안전하다」로 쓰기, 점수를 확률로 쓰기.
