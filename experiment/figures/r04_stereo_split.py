"""R4. Why the direct Ki join was withheld. Form: dot strip, with the discarded
median drawn hollow and hatched rather than coloured - colour is reserved for
values the figure actually uses.
Source: bindingdb_probe_20261210/RESULT.md; real_final/data/provenance.md:6-7;
        연결_종합_20261211.md 제16부 (the 5.2x comparison was withdrawn)."""
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, INK, GREY, FAINT, WIDTH

SETS = [('mu  OPRM1',    [0.21, 1.5, 1.5, 1.5, 1.6], 1.5,
         [0.09, 0.3, 0.41, 0.41, 0.41, 0.41, 0.41, 1.5], 0.41),
        ('kappa  OPRK1', [0.04, 0.067, 0.62, 0.8, 0.8, 2.5], 0.71,
         [0.04, 0.07, 0.089, 0.089, 2.5], 0.089)]

f, axes = plt.subplots(2, 1, figsize=(WIDTH, 5.24), gridspec_kw={'hspace': .78})
for ax, (name, ok, mok, no, mno) in zip(axes, SETS):
    ax.scatter(ok, [1] * len(ok), s=52, color=BUP, zorder=3, clip_on=False)
    ax.plot([mok, mok], [.72, 1.28], color=BUP, lw=2.6, zorder=4)
    ax.text(mok, 1.46, f'median {mok:g}', ha='center', fontsize=9.5, color=BUP)
    ax.scatter(no, [0] * len(no), s=52, facecolor='white', edgecolor=GREY,
               hatch='////', lw=1.1, zorder=3, clip_on=False)
    ax.plot([mno, mno], [-.28, .28], color=GREY, lw=2.2, ls=(0, (2, 1.6)), zorder=4)
    ax.text(mno, -.52, f'median {mno:g}  not used', ha='center', fontsize=9.5, color=GREY)
    ax.set_xscale('log'); ax.set_xlim(.03, 4.5); ax.set_ylim(-.75, 1.75)
    ax.set_yticks([0, 1]); ax.set_yticklabels(['other set', 'matched set'], fontsize=9.5)
    ax.set_title(name, fontsize=10.5, color=INK, loc='left', pad=14)
    ax.set_xticks([.1, 1]); ax.set_xticklabels(['0.1', '1'])
    bare(ax); ax.grid(axis='x', color=FAINT, lw=.6, alpha=.6); ax.set_axisbelow(True)
axes[1].set_xlabel('Ki, nmol/L (log scale)', fontsize=9, color=GREY)
title(f, 'The same drug is filed twice, and the two filings disagree',
      '102 records match the skeleton; 70 of those also match the PubChem '
      'stereochemistry.',
      'The 5.2x mu comparison came from the hatched set and was withdrawn. '
      'Matched against matched is 1.07x.',
      path='BindingDB, split by full InChIKey; stereocentre 29 is the only one that differs | receipts: SOURCES.md R04')
f.subplots_adjust(left=.135, right=.985, top=0.874, bottom=0.275)
save(f, 'r04_stereo_split')
