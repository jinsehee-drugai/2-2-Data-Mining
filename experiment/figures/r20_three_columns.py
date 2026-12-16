"""R20. Three measures from one experiment that do not agree. Form: dots against
zero, one panel per measure, because the three use different units and a shared
axis would be a dual-axis chart in disguise.
The middle panel is the REDUCTION in the fall, not the fall, and its subtraction
runs the other way - that is stated on the panel, not only in the caption.
2026-12-12: two faults found by looking at the rendered file. The group labels
were close enough to read as one word ("HealthyHealthyTolerant"), and three
panels drawn alike invited a height comparison the units do not allow - the
middle panel reaches +30 while the others sit within +-5. The middle panel now
carries a tint and a tag so it is not read as the same kind of measurement.
Source: 연결_종합_20261211.md 제10부 (lines 257-259)"""
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, INK, GREY, FAINT, ALERT, WIDTH

GROUPS = ['Healthy\nhigh', 'Healthy\nlow', 'Tolerant']
PANELS = [('Ventilation\nbefore fentanyl', [-14.79, -11.51, -10.93],
           'buprenorphine minus placebo, L/min', (-17.5, 2.5)),
          ('How much smaller\nthe extra fall was', [25.66, 6.31, 29.92],
           'placebo minus buprenorphine, points', (-3, 40)),
          ('Lowest point\nreached', [-4.71, -3.59, 0.78],
           'buprenorphine minus placebo, L/min', (-6.5, 2.5))]

f, axes = plt.subplots(1, 3, figsize=(WIDTH, 4.64), gridspec_kw={'wspace': .38})
for k, (ax, (head, vals, unit, ylim)) in enumerate(zip(axes, PANELS)):
    if k == 1:
        ax.set_facecolor('#F7F2F5')
        ax.text(.5, .985, 'a different quantity', transform=ax.transAxes,
                ha='center', va='top', fontsize=7.4, color=ALERT)
    for i, v in enumerate(vals):
        c = BUP if v > 0 else ALERT
        ax.plot([i, i], [0, v], color=FAINT, lw=3, solid_capstyle='round', zorder=1)
        ax.plot([i], [v], 'o', ms=10, color=c, mec='white', mew=1.6, zorder=3)
        ax.text(i, v + (ylim[1] - ylim[0]) * (.055 if v > 0 else -.085),
                f'{v:+.2f}', ha='center', fontsize=8.6, color=c,
                va='bottom' if v > 0 else 'top')
    ax.axhline(0, color=INK, lw=1.1)
    ax.set_xlim(-.5, 2.5); ax.set_ylim(*ylim)
    ax.set_xticks(range(3)); ax.set_xticklabels(GROUPS, fontsize=6.9)
    ax.set_title(head, fontsize=9.2, color=INK, loc='left', pad=8, linespacing=1.35)
    ax.set_ylabel(unit, fontsize=7.4, color=GREY)
    bare(ax)
title(f, 'Three measures from the same experiment, and they do not agree',
      'The middle panel is the reduction in the fall, not the fall itself, so a '
      'higher dot means less harm.',
      'Blue favours buprenorphine, plum does not. The tolerant +0.78 is a '
      'hypothesis: duration was not measured.',
      path='our own reanalysis of the Moss recordings, PMID 35085249 | receipts: SOURCES.md R20')
f.subplots_adjust(left=.095, right=.985, top=0.791, bottom=0.328)
save(f, 'r20_three_columns')
