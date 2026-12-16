"""R37. What STRING actually returned. Form: a grid where emptiness is the result.

Nothing in the set covers STRING. The finding is an ABSENCE and it has two
parts: most of the physical network was never returned at all, and of the
channels that were, almost every one is zero.

Form: not a heat map. A sequential colour ramp would spend the palette's one
quantity channel on scores that are mostly zero, and pale blue reads as "a
little bit of evidence" when the honest reading is "none". So a returned score
is a dot sized by that score with the number printed, a returned-but-zero cell
is left blank, and a cell that was never returned is greyed and marked NR. The
page then shows what the query found: very little.

Source: github_submission_01/reproduce/experiment/enhancement/oprm1_detail.csv
(14 rows, read at draw time). STRING 12.5, human 9606, required_score=0.
"""
import csv, io, pathlib
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from style2 import save, title, INK, GREY, FAINT, ALERT, PALE, WIDTH

ROOT = pathlib.Path(__file__).resolve().parent
ROWS = list(csv.DictReader(io.open(
    ROOT.parent / 'enhancement'
    / 'oprm1_detail.csv', encoding='utf-8')))
assert len(ROWS) == 14, len(ROWS)
D = {(r['partner'], r['network']): r for r in ROWS}

PARTNERS = ['GRK2', 'GRK6', 'OGFR', 'GNB2', 'CHRNB2', 'ADRA2C', 'VGF']
COLS = [('score', 'Combined'), ('nscore', 'Neighbour'), ('fscore', 'Fusion'),
        ('pscore', 'Co-occur.'), ('ascore', 'Coexpr.'), ('escore', 'Experim.'),
        ('dscore', 'Curated'), ('tscore', 'Text')]

f, axes = plt.subplots(2, 1, figsize=(WIDTH, 6.64), gridspec_kw={'hspace': .38})
for ax, net, head in ((axes[0], 'functional', 'A   Functional network'),
                      (axes[1], 'physical', 'B   Physical network')):
    n = nc = 0          # n: channel cells. nc: partners with a combined score.
    for j, (k, _) in enumerate(COLS):
        for i, p in enumerate(PARTNERS):
            y = len(PARTNERS) - 1 - i
            r = D[(p, net)]
            if r['returned'] != '1':
                ax.add_patch(Rectangle((j + .06, y - .38), .88, .76,
                                       facecolor=FAINT, lw=0))
                ax.text(j + .5, y, 'NR', ha='center', va='center',
                        fontsize=7.4, color=GREY)
                continue
            v = float(r[k])
            if v == 0:
                continue                      # returned, and nothing in it
            if j == 0:
                nc += 1
            else:
                n += 1
            ax.plot([j + .5], [y], 'o', ms=4 + v * 15, color=INK,
                    mec='white', mew=1, alpha=.22, zorder=1)
            ax.text(j + .5, y, f'{v:.3f}', ha='center', va='center',
                    fontsize=7.4, color=INK, zorder=3)
    ax.axvline(1, color=GREY, lw=1.1)         # combined score is not a channel
    ax.set_xlim(0, len(COLS)); ax.set_ylim(-.75, len(PARTNERS) - .4)
    ax.set_xticks([j + .5 for j in range(len(COLS))])
    ax.set_xticklabels([c[1] for c in COLS], fontsize=7.4, rotation=22, ha='right')
    ax.set_yticks(range(len(PARTNERS)))
    ax.set_yticklabels(PARTNERS[::-1], fontsize=8.4)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    # Counted over the seven CHANNELS only. Combined is a summary of them, so
    # counting it among them inflated the total and contradicted the footnote
    # directly below the figure.
    ax.set_title(f'{head}      {n} of 49 channel cells,  {nc} of 7 combined',
                 fontsize=9.0, color=INK, loc='left', pad=9)

title(f, 'Most of what STRING was asked for came back empty',
      'Blank = returned, that channel scores zero.  NR = no edge returned.  '
      'Counts cover the seven channels only.',
      'The line after Combined marks it off: it is a summary, not an eighth '
      'channel, and not their sum.',
      'A curated score is not a measured binding. Missing edges are not '
      'biological absence.',
      path='STRING 12.5, species 9606, OPRM1, required_score=0; oprm1_detail.csv, 14 rows | receipts: SOURCES.md R37')
f.subplots_adjust(left=.115, right=.985, top=0.891, bottom=0.255)
save(f, 'r37_string_channels')
