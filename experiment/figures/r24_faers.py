"""R24. The reporting signal, with its own background. Form: meter against a
baseline marker plus an uncertainty extension.
1.50% means nothing without 0.61%, so the background is drawn, not captioned.
Source: 16-2 (13); faers_probe_20261210/"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import save, title, BUP, INK, GREY, FAINT, ALERT, WIDTH

f, ax = plt.subplots(figsize=(WIDTH, 3.84))
ax.set_xlim(0, 1); ax.set_ylim(-1.18, 1.35); ax.axis('off')
X0, XW, SCALE = .015, .62, 2.4

ax.text(X0, 1.12, '4,851 reports name both drugs', fontsize=10.5, weight='bold', color=INK)
ax.add_patch(FancyBboxPatch((X0, .60), XW, .22,
                            boxstyle='round,pad=0,rounding_size=.02',
                            facecolor=FAINT, lw=0))
ax.add_patch(FancyBboxPatch((X0, .60), XW * 1.50 / SCALE, .22,
                            boxstyle='round,pad=0,rounding_size=.02',
                            facecolor=BUP, lw=0))
ax.plot([X0 + XW * 1.90 / SCALE, X0 + XW * 1.90 / SCALE], [.56, .86],
        color=BUP, lw=1.6, ls=(0, (2, 1.8)))
ax.text(X0 + XW * 1.90 / SCALE + .012, .71, 'upper bound 1.90%', fontsize=8.2,
        color=BUP, va='center')
ax.text(X0 + XW * 1.50 / SCALE * .72, .71, '1.50%', ha='center', va='center',
        fontsize=10, color='white', weight='bold')
ax.text(X0, .26, '73 of them carry a term that flags an interaction',
        fontsize=9, color=INK)

bx = X0 + XW * 0.61 / SCALE
ax.plot([bx, bx], [.555, .865], color=ALERT, lw=2.2)
ax.text(bx, .885, '0.61% background', fontsize=8.6, color=ALERT,
        ha='center', va='bottom')

ax.text(X0, -.14, 'Above background, but on 73 reports.', fontsize=10,
        color=INK, weight='bold')
ax.text(X0, -.44, 'A report is a suspicion, not a diagnosis, and no one knows how '
                  'many such pairs went unreported.',
        fontsize=8.8, color=GREY)
ax.text(X0, -.70, 'The denominator is reports, not patients, so this cannot be read '
                  'as a rate of harm.',
        fontsize=8.8, color=GREY)
ax.text(X0, -1.02, 'Upper bound counts every ambiguous term as a flag: 92 of 4,851.',
        fontsize=8.5, color=GREY)
title(f, 'A reporting signal, drawn against its own background',
      path='openFDA FAERS, co-reporting counts for the two drugs | receipts: SOURCES.md R24')
f.subplots_adjust(left=.015, right=.985, top=0.895, bottom=0.116)
save(f, 'r24_faers')
