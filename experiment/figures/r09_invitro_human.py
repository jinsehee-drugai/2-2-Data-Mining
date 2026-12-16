"""R9. The bridge from a dish to a person. Form: flow.
This is a chain of reasoning, not a comparison, so it gets boxes and arrows.
Source: 최종정리_16절_확정본.md 16-2 (14).
NOTE 0.089 nM here is the HUMAN mu K_D, which is valid. It is not the discarded
kappa Ki of the same digits (PROJECT_STATUS.md warns these are two numbers)."""
from style2 import getthis, canvas, box, arrow, save, BUP, INK, GREY, PALE, WIDTH

H = 4.5
f, a = canvas(H)
a.text(3.5, H - .26, 'A number measured in people lands on the dish value',
       ha='center', fontsize=12, weight='bold', color=INK)
box(a, .25, 2.86, 2.9, .86,
    'Measured in people\nkon 0.246 mL/ng/min\n(95% CI 0.160-0.332)', BUP, PALE, 9.2)
box(a, 3.85, 2.86, 2.9, .86,
    'koff 0.0102 per min\nhalf-life 68 min', BUP, PALE, 9.2)
arrow(a, 3.18, 3.29, 3.82, 3.29, BUP)
arrow(a, 5.30, 2.82, 5.30, 2.30, BUP)
box(a, 2.15, 1.42, 3.20, .84, 'K_D = koff / kon\n= 0.089 nmol/L', BUP, PALE, 10)
arrow(a, 3.75, 1.38, 3.75, .96, GREY)
a.text(3.75, .72, 'measured in cells:  0.08 (CHO)   and   0.14 (SK-N-SH)',
       ha='center', fontsize=9.6, color=INK)
a.text(3.75, .44, 'the human value sits between them',
       ha='center', fontsize=9.6, color=BUP, weight='bold')
a.text(3.5, .13, 'This is why the dish numbers elsewhere in the report are treated '
                 'as relevant to people.',
       ha='center', fontsize=8.8, color=GREY)
getthis(f, 'PMID 35316224 (Olofsen 2022, full text); in-vitro values from the same record | receipts: SOURCES.md R09')
save(f, 'r09_invitro_human')
