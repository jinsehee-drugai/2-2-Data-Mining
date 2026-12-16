"""R36. The eight OUD genes, both brain regions. Form: paired dots on one axis,
fill carrying significance.

R15 draws OPRM1 alone. Alone, "OPRM1 was not significant" reads as a null
result. Beside the other seven it reads as what it is: in the nucleus accumbens
SEVEN of eight genes move and the one that does not is the drug target.

Form: both regions on one axis because the quantity and its units are the same
(adjusted coefficient on log2(1+CPM)). Fill, not colour, carries FDR < 0.05 -
a threshold is a yes/no, and fill is the honest encoding for a yes/no.

Colour: regions are not drugs, so no drug colour. Ink for everything, and the
one ALERT mark is the gene that misses the threshold where the others clear it.

Source: github_submission_01/reproduce/experiment/enhancement/
oud_selected_sensitivity.csv (16 rows, read at draw time)
"""
import csv, io, pathlib
import matplotlib.pyplot as plt
from style2 import save, title, bare, INK, GREY, FAINT, ALERT, WIDTH

ROOT = pathlib.Path(__file__).resolve().parent
ROWS = list(csv.DictReader(io.open(
    ROOT.parent / 'enhancement'
    / 'oud_selected_sensitivity.csv', encoding='utf-8')))
assert len(ROWS) == 16, len(ROWS)

D = {(r['region'], r['symbol']): (float(r['adjusted_log2pCPM_coefficient']),
                                  float(r['adjusted_FDR'])) for r in ROWS}
GENES = sorted({r['symbol'] for r in ROWS},
               key=lambda g: D[('NAC', g)][0])          # most negative at the bottom

f, ax = plt.subplots(figsize=(WIDTH, 5.16))
for i, g in enumerate(GENES):
    dl, fl = D[('DLPFC', g)]
    na, fa = D[('NAC', g)]
    c = ALERT if g == 'OPRM1' else INK
    ax.plot([dl, na], [i, i], color=FAINT, lw=3, solid_capstyle='round', zorder=1)
    for v, q, m in ((dl, fl, 'o'), (na, fa, 's')):
        hit = q < .05
        ax.plot([v], [i], m, ms=9, zorder=3,
                color=c if hit else 'white', mec=c, mew=1.6)
    ax.text(-1.33, i, g, ha='right', va='center', fontsize=9.4,
            color=c, weight='bold' if g == 'OPRM1' else 'normal')

ax.axvline(0, color=GREY, lw=1.1)
ax.set_xlim(-1.30, .36); ax.set_ylim(-1.56, len(GENES) - .3)
ax.set_yticks([])
ax.set_xticks([-1.2, -.8, -.4, 0, .4])
ax.set_xlabel('adjusted coefficient on log2(1 + CPM), OUD minus control',
              fontsize=9, color=GREY)
# The claim is about the THRESHOLD, which fill carries, while position carries
# effect size and is read first. OPRM1 and GNB2 sit almost on top of each other
# and differ only in fill. So the counts are printed, loud, as text.
ax.text(-1.30, -.70, 'NAC:  7 of 8 filled', fontsize=9.6, color=INK,
        weight='bold')
ax.text(-.56, -.70, 'DLPFC:  0 of 8', fontsize=9.6, color=INK, weight='bold')
ax.text(-1.30, -1.22, 'circle = DLPFC    square = NAC    filled = regional BH '
                      'FDR below 0.05', fontsize=8.6, color=GREY)
bare(ax)
title(f, 'Seven of eight move in the accumbens; the drug target does not',
      'Every DLPFC marker is hollow: nothing there reached the threshold, so '
      'the regions are not interchangeable.',
      'OLS coefficients, not count-model fold changes. The donors are not the '
      'respiratory participants.',
      'OUD and overdose death cannot be separated in this donor sample.',
      path='GEO GSE174409; run r36_oud_expression.py over oud_selected_sensitivity.csv, 16 rows | receipts: SOURCES.md R36',
      also='opioid use disorder brain tissue')
f.subplots_adjust(left=.165, right=.985, top=0.871, bottom=0.327)
save(f, 'r36_oud_expression')
