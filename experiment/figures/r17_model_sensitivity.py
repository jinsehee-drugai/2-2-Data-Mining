"""R17. How much the answer depends on the model chosen. Form: paired dots.
Two methods on the same data, one row per analysis. The gap is the finding, and
the agreement figure beside it says how little the disagreement mattered.
Source: 최종정리_16절_확정본.md 16-3"""
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, INK, GREY, FAINT, WIDTH

ROWS = [('DLPFC, adjusted', 15, 739, 16977, .980),
        ('DLPFC, unadjusted', 289, 844, 16977, .966),
        ('NAC, adjusted', 499, 2192, 17580, .924),
        ('NAC, unadjusted', 1173, 1868, 17580, .922)]
f, ax = plt.subplots(figsize=(WIDTH, 4.24))
for i, (nm, ols, nb, tested, agree) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    ax.plot([ols, nb], [y, y], color=FAINT, lw=5, solid_capstyle='round', zorder=1)
    ax.plot([ols], [y], 'o', ms=11, color=FAINT, mec=GREY, mew=1.6, zorder=3)
    ax.plot([nb], [y], 'o', ms=11, color=BUP, mec='white', mew=1.8, zorder=3)
    # When the two values are close on the log axis their labels fuse
    # ('1,1731,868'), so the lower one drops below the row.
    near = nb / ols < 2.2
    ax.text(ols, y - (.34 if near else -.26), f'{ols:,}', ha='center',
            fontsize=8.8, color=GREY)
    ax.text(nb, y + .26, f'{nb:,}', ha='center', fontsize=8.8, color=BUP)
    ax.text(1.005, y, f'{agree*100:.1f}% agree', fontsize=8.8, color=INK,
            va='center', transform=ax.get_yaxis_transform())
ax.set_xscale('log'); ax.set_xlim(9, 3400); ax.set_ylim(-.7, 3.75)
ax.set_yticks(range(len(ROWS)))
ax.set_yticklabels([r[0] for r in ROWS][::-1], fontsize=9.5, color=INK)
ax.set_xticks([10, 100, 1000]); ax.set_xticklabels(['10', '100', '1,000'])
ax.set_xlabel('genes called significant (log scale)', fontsize=9, color=GREY)
bare(ax); ax.grid(axis='x', color=FAINT, lw=.6, alpha=.6); ax.set_axisbelow(True)
ax.plot([], [], 'o', ms=10, color=FAINT, mec=GREY, mew=1.6, label='linear model')
ax.plot([], [], 'o', ms=10, color=BUP, label='negative binomial')
ax.legend(loc='upper left', bbox_to_anchor=(0, 1.15), ncol=2, frameon=False,
          fontsize=9.5, handletextpad=.4, columnspacing=1.6)
title(f, 'The count of significant genes depends heavily on the model',
      'The two methods disagree by up to fiftyfold on how many genes are '
      'significant.',
      'They still agree on 92 to 98 per cent of individual calls, which is why '
      'the conclusions do not move.',
      path='GEO GSE174409, the same contrast under two model specifications | receipts: SOURCES.md R17',
      also='opioid use disorder brain tissue')
f.subplots_adjust(left=.205, right=.855, top=0.821, bottom=0.287)
save(f, 'r17_model_sensitivity')
