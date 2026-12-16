# 숫자와 이름의 짝 (코드가 점검한다)

쓰임: 숫자는 맞는데 엉뚱한 무리나 날에 붙는 실수를 잡는 표다. `experiment/key_coverage.py` 가 읽는다. 글을 쓸 때도 이 짝을 지킨다.
읽는 법: `## family` 한 묶음 안에서, 각 줄은 「숫자 = 그 숫자가 붙어야 할 낱말(여러 개면 | 로 이음)」이다.
코드는 영어 문장 하나에서 숫자에 가장 가까운 낱말이 맞는지 보고, 문장이 두 숫자를 같은 순서로 늘어놓은 경우(A 대 B, 각각 a 대 b)도 맞는 것으로 본다. 둘 다 아니면 틀린 짝으로 알린다.
짝의 근거는 정답지의 해당 항목에 있다. 새 짝을 넣을 때는 그 항목 줄 번호를 적는다.

## family: breathing-before-fentanyl (A1: 13.3 대 25.4 L/분, 부프레노르핀 날 대 가짜약 날)
- 13.3 = buprenorphine
- 25.4 = placebo

## family: drop-difference-by-group (A4, B1: 25.66 건강인, 29.92 아편 내성)
- 25.66 = healthy
- 29.92 = tolerant | opioid-tolerant | opioid tolerance

## family: four-branches-of-35-sites (D3: 식별 9, 상호작용 17, 정신질환 14, 개인차 10)
- 9 = identif | identit
- 17 = interact
- 14 = psychiatr | mental
- 10 = individual | differ | variab

## family: gene-counts-by-model strict (U2: 보정한 모형 499개, 진단만 넣은 모형 1,173개. strict 는 두 숫자가 함께 나오면 두 이름이 모두 있어야 한다)
- 499 = adjusted
- 1173 = diagnosis
