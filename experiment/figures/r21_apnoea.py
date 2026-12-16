"""R21. The two apnoea endpoints, kept apart. Form: unit icons, one square per
person. With denominators of 4, 6, 8 and 10 a percentage hides how few people a
claim rests on; drawing each person keeps that visible, and makes it obvious that
the odds ratio comes from a 4-person and an 8-person group, not from "the same 8".
2026-12-12: the placebo arm used to be drawn in the fentanyl orange, so orange
meant "placebo" here and "fentanyl" everywhere else. Both arms in fact received
fentanyl - the arms differ in what was given BEFORE it - so colour now marks
what was added: ink for nothing, blue for buprenorphine. No drug colour is
borrowed for a study arm.
Source: 최종정리_16절_확정본.md; PROJECT_STATUS.md correction index line 20"""
import matplotlib.pyplot as plt
from style2 import getthis, save, unit_icons, BUP, INK, GREY, FAINT, ALERT, WIDTH

f, ax = plt.subplots(figsize=(WIDTH, 5.69))
ax.set_xlim(0, 7); ax.set_ylim(0, 5.35); ax.axis('off')
ax.text(.08, 5.14, 'Endpoint 1  —  persistent apnoea, the kind needing verbal stimulation',
        fontsize=10, weight='bold', color=INK)
ROWS = [('Healthy, 3rd fentanyl dose', 'placebo', 6, 5, INK, 4.26),
        ('', 'buprenorphine', 10, 3, BUP, 3.74),
        ('Tolerant patients, 4th dose', 'placebo', 4, 3, INK, 3.08),
        ('', 'buprenorphine', 8, 0, BUP, 2.56)]
for head, arm, n, k, c, y in ROWS:
    if head:
        ax.text(.08, y + .30, head, fontsize=9, color=INK)
    ax.text(.08, y, arm, fontsize=8.6, color=GREY, va='center')
    unit_icons(ax, 1.62, y - .085, n, k, c)
    ax.text(4.50, y, f'{k} of {n}', fontsize=9.5, color=INK, va='center',
            weight='bold' if k == 0 else 'normal')
ax.text(5.35, 2.56, 'none', fontsize=9.5, color=BUP, va='center', weight='bold')
ax.text(1.62, 2.22, 'filled = apnoea happened', fontsize=8.2, color=GREY)
ax.text(.08, 4.86, 'Every arm received fentanyl. The arms differ in what was given '
                   'before it, so the label and the colour name only that.',
        fontsize=8.2, color=GREY)

ax.text(.08, 1.84, 'Odds ratio 0.07  (95% CI 0.0-0.3, p = 0.001)', fontsize=9.5,
        color=INK, weight='bold')
ax.text(.08, 1.58, 'computed from 3 of 4 against 0 of 8 — the two tolerant rows above, '
                   'with different denominators',
        fontsize=8.6, color=ALERT)
ax.text(.08, 1.30, 'Reaching the 4th dose at all differed: 4 of 8 got there on placebo, '
                   '8 of 8 on buprenorphine.',
        fontsize=8.6, color=GREY)

ax.plot([.08, 6.9], [1.06, 1.06], color=FAINT, lw=1)
ax.text(.08, .82, 'Endpoint 2  —  apnoea reported as an adverse event (no stimulation required)',
        fontsize=10, weight='bold', color=INK)
ax.text(.08, .56, 'Tolerant patients:  88% on placebo  ( = 7 of 8 )   against   '
                  '13% on buprenorphine', fontsize=9, color=INK)
ax.text(.08, .28, 'The sentence "7 of 8 became 0 of 8, the same 8 people, odds ratio '
                  '0.07" combines the two endpoints.', fontsize=8.6, color=ALERT)
ax.text(.08, .06, 'It is not used: the 7 is endpoint 2, the 0 is endpoint 1, and the '
                  'odds ratio has denominators 4 and 8.', fontsize=8.6, color=GREY)
f.suptitle('Two different apnoea endpoints, never added together',
           fontsize=12, weight='bold', color=INK, y=.978)
f.subplots_adjust(left=.015, right=.985, top=0.929, bottom=0.074)
getthis(f, 'PMID 35085249 (Moss 2022); the two apnoea endpoints are counted separately | receipts: SOURCES.md R21')
save(f, 'r21_apnoea')
