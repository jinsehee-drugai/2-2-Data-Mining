"""R15. What the brain-tissue comparison actually found. Form: lollipop against zero.
Every value is negative, so the zero line is the reference the reader needs; a
lollipop keeps that line the loudest thing on the axis instead of burying it
under eight bar bodies.
Source: 최종정리_16절_확정본.md 16-3 (GSE174409, nucleus accumbens)."""
import matplotlib.pyplot as plt
from style2 import save, title, lollipop, BUP, INK, GREY, FAINT, ALERT, WIDTH

DATA = [('VGF', -1.102, '2.4e-05'), ('ADRA2C', -0.627, '3.4e-05'),
        ('OGFR', -0.383, '2.9e-03'), ('CHRNB2', -0.331, '1.4e-03'),
        ('GRK2', -0.258, '9.5e-04'), ('GRK6', -0.254, '3.3e-03'),
        ('GNB2', -0.224, '2.9e-02'), ('OPRM1', -0.147, '0.55  not significant')]
f, ax = plt.subplots(figsize=(WIDTH, 4.54))
cols = [FAINT if n == 'OPRM1' else BUP for n, _, _ in DATA]
for i, (n, v, p) in enumerate(DATA):
    y = len(DATA) - 1 - i
    c = FAINT if n == 'OPRM1' else BUP
    ax.plot([0, v], [y, y], color=FAINT, lw=3, solid_capstyle='round')
    ax.plot([v], [y], 'o', ms=10, color=c, mec='white', mew=1.6, zorder=3)
    ax.text(.03, y, f'padj {p}', va='center', fontsize=8.6,
            color=GREY if n != 'OPRM1' else ALERT)
ax.axvline(0, color=INK, lw=1.1)
ax.set_yticks(range(len(DATA)))
ax.set_yticklabels([d[0] for d in DATA][::-1], fontsize=9.5, color=INK)
ax.set_xlim(-1.30, .72); ax.set_ylim(-.7, 7.7)
ax.set_xticks([-1.0, -0.5, 0]); ax.set_xlabel('log2 fold change, opioid use disorder '
                                              'versus control', fontsize=9, color=GREY)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color(FAINT); ax.tick_params(length=0, labelsize=9.5)
title(f, 'The receptor gene itself did not move',
      'Seven genes around the receptor changed. OPRM1 did not, in either region '
      '(FDR 0.530 and 0.829).',
      'All four opioid receptor genes came back not significant, so the receptor '
      'axis rests on binding, not expression.',
      path='GEO GSE174409, nucleus accumbens and DLPFC | receipts: SOURCES.md R15',
      also='opioid use disorder brain tissue')
f.subplots_adjust(left=.115, right=.985, top=0.875, bottom=0.274)
save(f, 'r15_expression')
