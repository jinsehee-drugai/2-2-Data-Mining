"""R27. Our clinical data as the current point of a 45-year line. Form: timeline.
Events are spaced evenly for readability; the real span is 1979 to 2026, and the
figure says so rather than implying even spacing is real.
Source: 보고서_반영안_최종.md 제1부 ①"""
import numpy as np, matplotlib.pyplot as plt
from style2 import save, title, BUP, FENT, INK, GREY, FAINT, WIDTH

EV = [('1979', 'proposed as a\nfentanyl antagonist'), ('1981', 'binding site\ncharacterised'),
      ('1985', 'displacement measured\nin rat brain'), ('1986', 'seen in surgical\npatients'),
      ('2020-22', 'our clinical trial\n18 paired records'),
      ('2025', 'mechanism:\ninsurmountable\nantagonism'), ('2026', 'structure and\ncomputation')]
f, ax = plt.subplots(figsize=(WIDTH, 4.24))
x = np.arange(len(EV))
ax.plot([-.45, len(EV) - .55], [0, 0], color=FAINT, lw=2.2)
for xi, (yr, label) in zip(x, EV):
    ours = yr == '2020-22'
    c = FENT if ours else BUP
    sgn = 1 if xi % 2 == 0 else -1
    ax.plot([xi, xi], [0, sgn * .22], color=c, lw=1.3)
    ax.plot([xi], [0], 'o', ms=13 if ours else 8, color=c, mec='white', mew=1.8, zorder=3)
    ax.text(xi, sgn * .30, yr, ha='center', va='bottom' if sgn > 0 else 'top',
            fontsize=9.5, color=c, weight='bold')
    ax.text(xi, sgn * .47, label, ha='center', va='bottom' if sgn > 0 else 'top',
            fontsize=8.2, color=c, linespacing=1.4)
ax.set_xlim(-.75, len(EV) - .25); ax.set_ylim(-1.15, 1.15); ax.axis('off')
ax.annotate('', xy=(0, .06), xytext=(6, .06),
            arrowprops=dict(arrowstyle='<->', color=GREY, lw=1))
ax.text(3, .10, '45 years', ha='center', fontsize=9.5, color=GREY)
title(f, 'A 45-year line, and our measurement is its current point',
      'Novelty is claimed as a position in this line, not as being first.',
      'Events are spaced evenly here; the real span runs 1979 to 2026. '
      'The 1986 report is in German.',
      path='no single external key: the papers are dated from their own records | receipts: SOURCES.md R27')
f.subplots_adjust(left=.015, right=.985, top=0.894, bottom=0.223)
save(f, 'r27_timeline')
