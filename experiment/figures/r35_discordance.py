"""R35. The two endpoints disagree, person by person. Form: quadrant scatter.

R20 makes this point with three group means. Three means cannot show that it
holds for TWELVE OF EIGHTEEN individuals, nor that six people go the other way.

The old report drew this scatter and left its whole meaning in the caption:
"lower-right points have a smaller percentage drop but lower absolute minimum".
The quadrant is the finding, so the quadrant is drawn and counted here.

Colour: not by group. Colour carries the finding - whether that person's two
endpoints disagree. Group is carried by marker shape, which is free. Drug
colours are not borrowed for a study group.

Source: real_final/experiment/stage04_people.csv, columns drop_difference_pp,
minimum_difference_L_min and discordant (18 rows, read at draw time)
"""
import csv, io, pathlib
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from style2 import save, title, bare, INK, GREY, FAINT, ALERT, WIDTH

ROOT = pathlib.Path(__file__).resolve().parent
ROWS = list(csv.DictReader(io.open(
    ROOT / 'data' / 'stage04_people.csv', encoding='utf-8')))
assert len(ROWS) == 18, len(ROWS)

MARK = {'Healthy high': 'o', 'Healthy low': 's', 'Tolerant': '^'}
XLO, XHI, YLO, YHI = -23, 47, -14.6, 15.5

f, ax = plt.subplots(figsize=(WIDTH, 5.54))
# The quadrant that is the finding: drop got smaller, minimum got lower.
ax.add_patch(Rectangle((0, YLO), XHI, -YLO, facecolor='#FBEFF4', lw=0, zorder=0))
ax.axhline(0, color=GREY, lw=1.1, zorder=1)
ax.axvline(0, color=GREY, lw=1.1, zorder=1)

disc = 0
for x in ROWS:
    dx, dy = float(x['drop_difference_pp']), float(x['minimum_difference_L_min'])
    d = x['discordant'] == 'True'
    disc += d
    ax.plot([dx], [dy], MARK[x['group']], ms=9,
            color=ALERT if d else INK, mec='white', mew=1.3, zorder=3)

# Below the lowest point, not beside it: centred in the quadrant the labels
# sat on top of the data they describe.
ax.text(XHI - 1.4, YLO + 2.7, 'smaller drop, yet a LOWER lowest breath',
        ha='right', fontsize=8.8, color=ALERT)
ax.text(XHI - 1.4, YLO + .7, f'{disc} of 18 people are in here',
        ha='right', fontsize=9.8, color=ALERT, weight='bold')
ax.text(XHI - 1.4, YHI - 1.2, 'smaller drop, higher breath',
        ha='right', fontsize=8.8, color=GREY)
# Bottom-left, not top: "worse on both" means both differences negative, and
# that is where its two points actually are. It had been labelling an empty
# quadrant.
ax.text(XLO + 1.4, YLO + .7, 'worse on both',
        ha='left', fontsize=8.8, color=GREY)
ax.text(XLO + 1.4, YHI - 1.2, 'bigger drop, higher breath',
        ha='left', fontsize=8.8, color=GREY)

for m, g in MARK.items():
    pass
hs = [plt.Line2D([], [], marker=m, ls='', ms=8, color=GREY, mec='white')
      for m in MARK.values()]
ax.legend(hs, list(MARK), loc='lower left', bbox_to_anchor=(0, 1.01), ncol=3,
          frameon=False, fontsize=8.6, handletextpad=.35, columnspacing=1.6)

ax.set_xlim(XLO, XHI); ax.set_ylim(YLO, YHI)
ax.set_xticks([-20, -10, 0, 10, 20, 30, 40]); ax.set_yticks([-10, -5, 0, 5, 10])
ax.set_xlabel('Additional drop, placebo minus buprenorphine (percentage points)',
              fontsize=9, color=GREY)
ax.set_ylabel('Lowest breath, buprenorphine\nminus placebo (L/min)',
              fontsize=9, color=GREY, linespacing=1.4)
bare(ax)
title(f, 'For twelve of eighteen people the two endpoints disagree',
      'Shape is the group; colour is only whether that person\'s two endpoints '
      'point the same way.',
      'The zero lines are arithmetic, not clinical thresholds. Each point is '
      'one person, not a mean.',
      'Source: stage04_people.csv, column "discordant". Read at draw time, '
      'not transcribed.',
      path='run r35_discordance.py; same 18 rows, column discordant | receipts: SOURCES.md R35')
f.subplots_adjust(left=.145, right=.985, top=0.855, bottom=0.291)
save(f, 'r35_discordance')
