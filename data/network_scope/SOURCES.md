# network_scope — 두 네트워크 관점의 범위 확인

이 폴더는 보고서의 "Scope of the two network perspectives" 절이 인용하는 자료다.
질문: 발현 패턴(LINCS) 관점과 경로(AOP) 관점이 이 두 약과 이 종점에 자료를 가지고 있는가.

## LINCS — 두 판본 모두 두 약이 없다

| 파일 | 무엇 |
|---|---|
| `lincs_phase1_two_drugs.csv` | 1기 GSE92742 조회 결과에서 우리 두 약 두 행만 뽑은 것 |
| `raw/GSE70138_pert_info.txt.gz` | 2기 GSE70138 화합물 목록 원본 (2,170개, HTTP 200) |
| `../../experiment/network_scope/screen_lincs_phase1.py` | 1기 조회 코드. InChIKey · PubChem CID · 물질명 세 가지로 맞춘다 |
| `../../experiment/network_scope/recheck.py` | 2기 조회와 AOP 재조회 코드 |

1기: FENTANYL (CID 3345) 시그니처 **0**, BUPRENORPHINE (CID 644073) **0**.
2기: 이름 부분일치와 InChIKey 골격 접두(`PJMPHNIQZUBGLI` / `RMRJXGBAOAMLHD`) 둘로 찾아 **각 0건**.

**범위**: LINCS 1기·2기의 화합물 목록 기준이다. clue.io 의 LINCS 2020 배포본은 조회하지 않았다.
「LINCS 에 전혀 없다」로 쓰지 않는다.

## AOP-Wiki — 수용체 경로는 있고, 이 종점은 없다

`aop_lincs_receipts.json` 에 SPARQL 질의 5건과 응답이 그대로 있다.
종점 `https://aopwiki.rdf.bigcat-bioinformatics.org/sparql`, 키 불필요, 전부 HTTP 200.

| 확인 | 값 | 원자료 |
|---|---|---|
| 전체 AOP | 604 | `raw/total_aops.json` |
| 뮤 수용체 작용(KE 1425)이 든 AOP | **233 · 234 둘뿐**, 양쪽 모두 결과가 Analgesia | `raw/ke1425_aops.json` |
| 호흡 관련 핵심사건을 가진 AOP (용어 14개) | 7개 — 16 · 94 · 320 · 377 · 473 · 481 · 546. **개시 사건은 전부 오피오이드와 무관** | `raw/respiratory_ke_broad.json` |
| 호흡 관련 결과(AO)를 가진 AOP | 4개 — 39 · 196 · 377 · 481 | `raw/respiratory_ao.json` |
| 제목에 "respiratory depression" 이 든 핵심사건 | **없다.** "depression" 이 든 것은 `Increased, depression`(기분) 하나 | `raw/ke_depression.json` |

검색 용어는 연구 질문에서 나온 것이고 결과를 보고 고른 것이 아니다. 목록은 `recheck.py` 의 `RESP`.

## AOP network — 우리 경로는 고립돼 있지 않다 (2026-12-12 추가)

교안 p.7 은 한 핵심사건이 여러 AOP 에 들어가면 그것을 AOP network 라고 한다.
`aop_network_receipts.json` 에 질의 9건, 전부 HTTP 200. 코드 `../../experiment/network_scope/aop_network.py`.

AOP 233·234 의 핵심사건 일곱 개 중 **다섯 개가 다른 AOP 와 공유된다.**

| 공유 핵심사건 | 같이 수록한 AOP |
|---|---|
| 1426 Release of G Proteins | **235 · 236** |
| 1427 Opening of GIRK K channels | **235** |
| 763 hyperpolarisation, neuron | **235** · 113 |
| 1429 Inhibition of N-type Ca channels | **236** |
| 1430 Inhibition of neurotransmitter vesicle release | **236** |

| 이웃 AOP | 제목 | 결과(AO) | 스트레서 |
|---|---|---|---|
| **235** | Serotonin 1A Receptor Agonism leading to Anti-depressant Activity **via K Channel Opening** | Anti-depressant Activity | 0 |
| **236** | 같은 시작, **via Ca Channel Inhibition** | Anti-depressant Activity | 0 |
| 113 | Glutamate-gated chloride channel activation leading to acute mortality | Increased Mortality · Decreased, population | 0 |

**읽는 법과 한계**
- 235·236 은 우리 두 AOP 와 **구조가 쌍둥이다** — 같은 시작 수용체 종류, K 채널 가지와 Ca 채널 가지, 같은 전달 단계.
- 공유되는 것은 **전달 장치(G 단백질·GIRK·과분극·N형 Ca·소포 방출)** 이고 일반적인 신호 단계다.
  **세로토닌 작용제와의 약물 상호작용 근거로 쓰지 않는다.**
- 이웃 AOP 셋 모두 **스트레서 0건**이다. 그래서 「공유 노드에 물질을 올려 세는」 교안 p.7 의 다음 단계는
  AOP-Wiki 안에서는 할 수 없다. 우리는 그 셈을 CTD 에서 했다.
- 기록할 가치가 있는 지점: 뇌 자료에서 공여자군 차이가 나온 **유일한 유전자 GNB2 가 공유 사건 1426 위에 있다.**
