"""R34. The eighteen pairs themselves. Form: paired slope plot, one line per person.

The set cited "18 paired ventilation records" four times and never drew them.
They are this project's own primary data, so they get a figure.

Form: a slope plot is the convention for a within-subject paired design - the
line IS the pairing, and a reader can see which people move against the group.
Bars of group means cannot do that: they hide that one healthy-low participant
got WORSE on buprenorphine, and that the tolerant minima go both ways.

Colour: every visit received fentanyl. The visits differ in what was given
BEFORE it, so ink marks "nothing added" and blue marks buprenorphine. No drug
colour is borrowed for a study arm - the same rule as R21.

Source: real_final/experiment/stage04_people.csv (18 rows, read at draw time)
"""
import csv, io, pathlib
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, INK, GREY, FAINT, WIDTH

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / 'data' / 'stage04_people.csv'
ROWS = list(csv.DictReader(io.open(SRC, encoding='utf-8')))
assert len(ROWS) == 18, len(ROWS)

GROUPS = ['Healthy high', 'Healthy low', 'Tolerant']
# Ticks are set rather than left to the locator: auto ticks put a value far
# outside the data on one row and it collided with the axis title.
# 2026-12-12 re-check: every row fell from placebo to buprenorphine, so the
# page read as "everything got worse". In the middle row a fall is the OPPOSITE
# - less of the extra drop fentanyl caused. The direction is now on each axis.
METRICS = [('pre_P', 'pre_B', 'Ventilation before fentanyl\nL/min\n'
            '(down = lowered)', [10, 20, 30]),
           ('drop_pct_P', 'drop_pct_B', 'Additional drop\n% of baseline\n'
            '(down = LESS harm)', [25, 50, 75]),
           ('min_P', 'min_B', 'Lowest minute ventilation\nL/min\n'
            '(down = worse)', [5, 10, 15, 20])]

f, axes = plt.subplots(3, 3, figsize=(WIDTH, 7.84),
                       gridspec_kw={'hspace': .52, 'wspace': .30})
for r, (kp, kb, ylab, yt) in enumerate(METRICS):
    vals = [float(x[k]) for x in ROWS for k in (kp, kb)]
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * .16
    for c, g in enumerate(GROUPS):
        ax = axes[r][c]
        sub = [x for x in ROWS if x['group'] == g]
        for x in sub:
            p, b = float(x[kp]), float(x[kb])
            ax.plot([0, 1], [p, b], color=FAINT, lw=1.1, zorder=1)
            ax.plot([0], [p], 'o', ms=6, color=INK, mec='white', mew=1, zorder=3)
            ax.plot([1], [b], 'o', ms=6, color=BUP, mec='white', mew=1, zorder=3)
        ax.set_xlim(-.42, 1.42); ax.set_ylim(lo - pad, hi + pad)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(['placebo', 'bupren.'], fontsize=7.6)
        # One scale per row, labelled once. Three copies of the same axis
        # invite a reader to compare panels that are already on one scale, and
        # the repeated tick labels collided across the narrow gaps.
        ax.set_yticks(yt)
        if c == 0:
            ax.tick_params(axis='y', labelsize=7.4)
            ax.set_ylabel(ylab, fontsize=7.8, color=GREY, linespacing=1.4, labelpad=6)
        else:
            ax.set_yticks([])
        if r == 0:
            ax.set_title(f'{g}  (n = {len(sub)})', fontsize=9, color=INK,
                         loc='center', pad=7)
        bare(ax)

title(f, 'Eighteen pairs, and they do not all move the same way',
      'A fall is not one thing: in the middle row it means LESS harm, in the '
      'other two it is worse.',
      'Every visit received fentanyl. The visits differ in what came before it, '
      'so colour names only that.',
      'One healthy-low participant drops FURTHER on buprenorphine, and the '
      'tolerant minima move both ways.',
      path='run r34_paired_people.py; it reads stage04_people.csv, 18 rows, at draw time | receipts: SOURCES.md R34')
f.subplots_adjust(left=.155, right=.985, top=0.909, bottom=0.239)
save(f, 'r34_paired_people')
