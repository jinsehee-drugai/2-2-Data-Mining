"""R40. Precipitated withdrawal: rare, and every one of the nine got worse.

This is the clinical result of mechanism C happening in people, and it is the
one human dataset that belongs to BOTH the interaction argument and the
psychiatric one. Nothing in the set had drawn it.

2026-12-12 re-check: the title had read "not mild". Mild is a COWS severity
band and no band appears anywhere in this project's files, so that was clinical
knowledge smuggled in from outside the record. The title now says what the
figure shows, and the panel states the rises in points, which IS recorded
(PROJECT_STATUS.md:1581).

Two panels because the finding has two halves that pull against each other, and
reporting either alone misleads. Left: 9 of 1,200 is rare, so "buprenorphine
precipitates withdrawal" overstates it. Right: in those nine it is not mild.
A single number cannot hold both.

Form: a unit field for the rate, because 0.76% written as text reads as a
number while 9 lit squares in 1,200 reads as rare. Paired slopes for the nine,
the same form as R34, because each line is one person measured twice.

Case 9 is censored: the record gives 29 -> above 30, so only a lower bound
exists. It is drawn as a bound, not as a value.

Source: real_final/data/withdrawal_cases_table2.csv (9 rows, read at draw
time); rate and cohort from PROJECT_STATUS.md:1169 (PMID 36995717).
"""
import csv, io, pathlib
import matplotlib.pyplot as plt
from style2 import save, title, bare, unit_field, INK, GREY, FAINT, ALERT, WIDTH

ROOT = pathlib.Path(__file__).resolve().parent
ROWS = list(csv.DictReader(io.open(
    ROOT / 'data' / 'withdrawal_cases_table2.csv', encoding='utf-8')))
assert len(ROWS) == 9, len(ROWS)
TOTAL, LIT = 1200, len(ROWS)

f, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, 4.5),
                           gridspec_kw={'width_ratios': [1.1, 1], 'wspace': .30})

w, h = unit_field(a1, TOTAL, LIT, cols=40, s=.10, g=.025, lit_c=ALERT)
a1.set_xlim(-.1, w + .1); a1.set_ylim(-1.35, h + .62)
a1.text(0, h + .50, f'{LIT} of {TOTAL:,} emergency patients', fontsize=9.6,
        color=INK, weight='bold', va='bottom')
a1.text(0, -.42, '0.76%   (95% CI 0.35 to 1.43)', fontsize=9.2, color=ALERT,
        weight='bold')
a1.text(0, -.96, 'Rare. "Buprenorphine precipitates withdrawal"\noverstates it.',
        fontsize=8.6, color=GREY, va='top', linespacing=1.5)
a1.axis('off')

for r in ROWS:
    b = float(r['baseline_COWS']); raw = r['peak_COWS']
    cens = raw.startswith('>')
    p = float(raw.lstrip('>')) + 1 if cens else float(raw)
    # Case 9 rose too; the dashes mark that we only know a bound, not that the
    # rise is in doubt. Faint would have said the opposite.
    a2.plot([0, 1], [b, p], color=ALERT, lw=1.5,
            ls=(0, (2.4, 1.8)) if cens else '-', zorder=1)
    a2.plot([0], [b], 'o', ms=6, color=INK, mec='white', mew=1, zorder=3)
    if cens:
        # An open triangle, not a filled dot: the value is a floor, not a point.
        a2.plot([1], [p], '^', ms=9, color='white', mec=ALERT, mew=1.8, zorder=4)
        a2.text(1.09, p + 2.2, 'case 9 is a floor:\nthe record stops at\n'
                               'above 30', fontsize=7.8, color=GREY,
                va='top', linespacing=1.55)
    else:
        a2.plot([1], [p], 'o', ms=6, color=ALERT, mec='white', mew=1, zorder=3)
a2.set_xlim(-.30, 2.05); a2.set_ylim(5, 37)
a2.set_xticks([0, 1]); a2.set_xticklabels(['before', 'peak'], fontsize=8.8)
a2.set_ylabel('COWS score', fontsize=9, color=GREY)
a2.tick_params(axis='y', labelsize=8)
a2.set_title('Rises of 6 to 19 points', loc='left', fontsize=9.4, color=INK,
             pad=8)
bare(a2)

title(f, 'Rare, and every one of the nine rose',
      'The same push that keeps fentanyl off the receptor starts the '
      'withdrawal. One mechanism, two directions.',
      'All nine tested positive for fentanyl, seven for more than one drug, '
      'and all nine recovered.',
      'A different set of people from the eighteen pairs. No nine-case mean '
      'was observed, so none is drawn.',
      path='PMID 36995717; run r40_withdrawal_cases.py over '
           'withdrawal_cases_table2.csv, 9 rows | receipts: SOURCES.md R40')
f.subplots_adjust(left=.055, right=.985, top=.845, bottom=.285)
save(f, 'r40_withdrawal_cases')
