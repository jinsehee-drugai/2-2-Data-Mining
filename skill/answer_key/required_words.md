# 문단마다 꼭 들어갈 낱말 (코드가 점검한다)

쓰임: 초록(A1~A5)과 결론(B1~B4)은 한 줄로 줄이기 쉬워서 「할 말」이 빠진다. 이 표는 문단마다 영어 글에 꼭 나와야 하는 낱말(앞부분만 맞아도 된다)을 적은 것이다. `experiment/key_coverage.py` 가 읽는다. 글을 쓸 때도 이 낱말이 그 문단에 들어가게 쓴다.
읽는 법: `- 항목 @문단번호 = 낱말 ; 낱말 ; …` 줄마다 세미콜론으로 나뉜 낱말은 **모두** 그 문단에 있어야 한다. `/` 로 이은 것은 둘 중 하나면 된다. 문단 번호는 초록은 1~5, 5장 결론은 1~4(항목 B1~B4)이다.
근거는 각 항목의 「할 말」이다. 낱말은 낱말 모양이 달라도 걸리게 앞부분만 적었다(psychiatr = psychiatric, psychiatry).

## 초록
- A1 @1 = blood ; individual/differ ; psychiatr/mental ; receptor ; direction/smaller ; lowest ; already
- A3 @3 = ClinPGx ; tolerant ; placebo ; random/order ; choose/chose/chosen
- A4 @4 = blood ; individual/differ ; OPRM1 ; order/fixed ; respiratory ; psychiatr/mental ; left/remain ; expression
- A5 @5 = receptor ; psychiatr/mental ; possib ; liver ; twice ; blood

## 5장 결론
- B1 @1 = fixed ; order
- B2 @2 = interval ; floor ; brain ; KPIC ; enzyme ; receptor
- B3 @3 = individual/differ ; possib
- B4 @4 = exclude

## 절 전체에서 (`@sec절번호`: 그 절 어디에 있어도 된다)
- E3 @sec2.2 = source_map ; edges.csv
- E7 @sec2.2 = baboon
- I9 @sec1 = did not exclude
- I8 @sec1 = adverse-event/adverse event ; pathway ; absence/no usable/none
- D4 @sec2.1 = each line/each row ; question
- N2 @sec4.4 = ①②④/rows 1, 2 and 4/first, second and fourth ; compar
- R0-2 @sec3 = separately ; rank
- S1-5 @sec3.1 = firmly ; experiment/enhancement/multiplicity.md
- T6 @sec3.4 = candidate ; ABCB1 ; investigated
- Z2 @sec4.2 = beneficial/favourable ; fits ; cannot/not tell ; document/monograph/leaflet/drug information
- Z2-2 @sec4.2 = antagonism ; mixed ; lowest ; beneficial
- D2 @sec2.1 = not opened ; found nothing
- V1 @sec3.6 = inventing/invent
- M1 @sec4.4 = 18
- D3 @sec2.1 = identification ; 15
- R0-3 @sec3 = 22 ; donor/brain ; emergency
- U2 @sec3.5 = diagnosis ; GNB2 ; adjust
- P1 @sec4.3 = noise ; twice ; possib
- S1-4 @sec3.1 = rank ; 0.05
- Y5 @sec4.1 = 22 disease/22 other disease/22 disorder/22 condition/twenty-two ; test/statistic
- Y7 @sec4.1 = addition/additive/antagon ; direction
- I4 @sec1 = oxycodone
- E4 @sec2.2 = returned 8/returns 8/8 hit/8 entr/8 record/8 result/fentanyl 8/fentanyl had 8/fentanyl, 8/eight
