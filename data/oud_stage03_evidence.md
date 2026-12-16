# 3단계 · OUD 뇌 조직과 저환기 근거 (조회 및 분석 2026-11-07)

## 자료가 답할 수 있는 질문
OUD 진단 기증자와 대조 기증자의 사후 뇌 조직에서 관찰된 발현 차이를 구한다. 저환기의 임상 유전학 및 호흡회로 실험은 별도 경로로 추적한 뒤 약물표와 교차한다. GSE174409는 두 약의 단독·병용군 실험이 아니며 호흡 연구 참가자와 연결할 개인 키가 없다.

## 입력과 시료 대조
[GEO 원기록](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE174409), [시료 메타데이터](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE174nnn/GSE174409/matrix/GSE174409_series_matrix.txt.gz), [공탁 발현 파일 2개](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE174nnn/GSE174409/suppl/), [Seney 등 연구 설계·그림 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8463497/). 단일 연구의 세부 파일만 저장했다.
- 40명(장기 OUD 20명, 대조 20명), 우측 배외측 전전두피질 DLPFC/BA9와 측좌핵 NAc의 bulk RNA-seq. 시료 80개/GSM 80개. 영역당 40명, 각 기증자·영역당 GSM 1개. 원저는 성별 및 가능한 범위에서 연령을 맞춰 대조군 선정. 메타데이터에는 연구용 donor ID라는 별도 열이 없어 HN/HBA 뒤 공통 숫자를 **공개 시료명의 기증자 연결용 번호**로 사용했다. 40쌍 모두 진단·성별·연령·race·PMI·사망시간 일치를 검사. 서로 다른 영역은 생물학적 반복 조직이다. 각 영역의 모델 내 동일인 중복 없음. 개인별 case-control 매칭 ID는 가정하지 않았다.
- raw 60,676 Ensembl 행 × 80열. 제공자가 filtered로 올린 15,042 × 80 행렬은 GEO 처리 설명의 log2CPM 표기와 달리 모든 셀이 raw 행의 정수 카운트와 정확히 같았다. 스크립트가 매번 이 사실을 검사한다. 유전자명 대조에는 Ensembl ID → HGNC 공식 symbol/Entrez/UniProt을 사용했다. [HGNC 원본](https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt) 중 원시 행렬에 있는 ID만 남기고 네 필드 저장. 하나의 Ensembl ID에 복수 symbol이 대응하면 전 유전자 표에서 symbol을 비워 두고 ID로 보존한다.
- 분석 가능 항목은 진단, 성별, 연령, 기록된 race, 사후 경과시간(PMI), 평균 뇌 pH, rpf_rin, 조직 보관 개월. RIN은 두 영역에 동일하게 기록된 rpf_rin 필드다. 시료별 별도 NAc RNA 품질 측정으로 취급하지 않는다. 사망시간/보정시간, 담배(Y/N/U), 혈액독성검사, 약물, 염증·감염, 사망 종류/원인도 메타데이터에 있다. 선택한 공변량은 80행에서 완전. 염증·감염 자유문에 빈 셀이 있고 약물·독성검사는 다중 문자열이며 흡연 U는 불명. 세포 구성비·별도 배치 열 없음. 연령·성별 외 covariate 선정은 본 과제의 선택.
- OUD의 사망 원인 20/20이 과다복용(복합 18, 펜타닐 1, 헤로인 1), 대조군 0/20. OUD와 급성 임종 상태를 이 표본으로 따로 추정할 수 없다. 기록 race도 OUD White 19/20, 대조 13/20으로 불균형. 공변량 보정 후에도 잔여 교란과 세포 구성 차이가 가능하다.

## 통계와 교차검증
각 영역에서 원시 전체 카운트 열합을 분모로 CPM을 계산하고 CPM>1인 사람이 40명 중 21명 이상인 유전자만 검정. 종속변수 log2(1+CPM), 독립변수 OUD(대조=0), 성별, 기록 race, 연령·PMI·pH·rpf_rin·조직보관 개월. 연속 변수는 영역 내 표준화. OLS의 진단 계수를 adjusted_log2FC로 기록했다(공변량이 같을 때의 로그 발현 차이, 산술평균 카운트 비율과 구분). 설계행렬의 완전순위를 검사하고 HC3 이분산 강건 표준오차와 잔차 자유도 31의 양측 t 근사로 p를 계산. 영역별 전체 검정 유전자에 BH 보정하고 FDR<0.05로 집계. 민감도 분석은 같은 유전자에 진단만 넣고 별도 BH. CSV의 unadjusted_FDR은 **공변량 미보정 모델의 BH 보정값**이다. 영역 간 효과 차이에 대한 상호작용 검정은 수행하지 않았다. CPM 정규화는 조직의 전반적인 RNA 구성 차이를 완전히 제거하지 않는다.

|영역|검정 유전자|주 분석 FDR 통과|공변량 제외 모델 FDR 통과|OPRM1 log2FC / FDR|PHOX2B|
|---|---:|---:|---:|---|---|
|DLPFC|16,977|15|289|+0.06961 / 0.82851|저발현 제외|
|NAc|17,580|499|1,173|−0.20701 / 0.53042|저발현 제외|

PHOX2B는 원시 행렬에 있지만 두 영역 모두 CPM>1인 시료가 0개였다. OPRM1은 두 영역 모두 검정됐고 BH 기준에 도달하지 않았다. 원저는 covariate selection을 동반한 limma와 corrected p 및 |log2FC| 크기 문턱을 사용, Fig.1에서 DLPFC 567, NAc 1,306개를 보고했다. 우리 수치는 독립 재분석의 결과로 표기한다. 두 분석에서 NAc의 발견 수가 더 많지만 같은 기증자 자료이고, 검정 개수·모델·선별 기준이 달라 이 수를 독립 재현 횟수나 영역별 손상 정도로 해석할 수 없다.

## 저환기에서 출발한 독립 경로
기존 OLS/HPO 저환기 용어 HP:0002791에서 선천성 중추 저환기와 약물 관련 호흡억제를 분리해 원저를 추적했다. 검색어 “central hypoventilation PHOX2B Amiel mutations”, “opioid respiratory depression preBotzinger conditional deletion”. 두 경로를 선별한 제한 검색이며 모든 호흡 관련 유전자를 열거하지 않았다.
- 선천성 중추 저환기 → PHOX2B → PHOX2B 전사인자(Q99453). 사람 원저에서 29명 중 18명에게 새로 생긴 이형접합 변이가 확인됐다. 별도 변이 생쥐 실험은 뇌간 parafacial 뉴런 소실과 CO₂ 반응 결여를 보여준다. 유전성 질환 변이 근거와 성인 사후 조직 mRNA는 서로 다른 측정이다. [사람 유전학](https://pubmed.ncbi.nlm.nih.gov/12640453/) · [변이 생쥐](https://pubmed.ncbi.nlm.nih.gov/18198276/)
- 오피오이드 유발 호흡억제 → 생쥐 Oprm1 → 뇌간 preBötzinger 및 parabrachial/Kölliker-Fuse 회로. 부위별 수용체 제거 실험에서 모르핀의 호흡 억제가 약해졌다. 사람 상동 유전자는 OPRM1, 단백질은 P35372. 이 연결은 기존 두 약의 표적과 겹친다. 동물 뇌간 회로와 GEO의 사람 DLPFC/NAc는 종·영역·실험 처치가 다르다. 이 회로의 직접 근거는 생쥐 실험이다. [원저·그림 2–4](https://doi.org/10.7554/eLife.52694)

## 경로 연결의 실제 범위
기존 target_pathways.csv의 두 KEGG ID에 대해 [hsa04080](https://rest.kegg.jp/link/hsa/hsa04080), [hsa05032](https://rest.kegg.jp/link/hsa/hsa05032)의 사람 Entrez 구성원 목록을 저장했다. OPRM1(4988)은 양쪽에 포함된다. 구성원 → HGNC Ensembl → 영역별 전체 BH 유의표로 교차했다. DLPFC는 각 0/189, 0/76. NAc는 4/197(OGFR, VGF, CHRNB2, ADRA2C), 3/76(GNB2, GRK2, GRK6). 분모는 발현 문턱을 통과해 실제 검정한 해당 경로 유전자 수. OGFR와 OPRM1은 서로 다른 유전자다. 이는 구성원 겹침 수이며 경로 농축·활성도·병용 인과관계를 검정한 값이 아니다.

## 재현과 파일
프로젝트 루트에서 Python 3.12 및 requirements.txt 환경으로 python experiment/check_oud_expression.py 실행. 기본값은 읽기 전용. --save는 파생표와 oud_expression.png를 재생성한다. 소스 해시는 data/gse174409_sha256.txt 참조.
- experiment/oud_samples.csv는 시료-GSM-기증자 연결 및 공변량, oud_regional_de.csv.gz는 **검정한 모든 유전자**의 두 모델 계수·명목 p·BH 값이다.
- experiment/oud_endpoint_overlap.csv는 두 표적의 영역별 검사 상태, oud_pathway_overlap.csv는 경로별 분모와 일치 Ensembl ID를 보존한다. 검산은 네 결과표의 전체 행을 대조한다. 그림은 주 모델 결과에서 다시 그릴 수 있다.
- 목적은 OUD와 분자 결과의 연관성을 기술하는 것이다. 이 데이터에는 두 약의 병용군·무처치 대조 설계, 개인별 호흡값 또는 금단 점수와 연결할 ID가 없다. 유전자 FDR은 1단계 호흡 결과의 다중검정 보정과 별도다.
