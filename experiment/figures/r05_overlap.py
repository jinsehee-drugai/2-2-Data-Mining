"""R5. What the two drugs share on the gene side and the pathway side.
Form: area-proportional Venn (an Euler diagram).

2026-12-12: the first version sized the circles to 122 and 199 but drew them at
a fixed separation, so the lens had no relation to 82. Half the diagram was to
scale and half was decoration, which is worse than a diagram that is to scale in
neither. The separation is now solved for, so the lens area really is 82 - the
convention for a two-set Euler diagram, and the reason a Venn is the right form
at two sets (beyond three, an UpSet plot replaces it).
Source: 연결_종합_20261211.md 제2부 and 제4부."""
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from style2 import save, title, BUP, FENT, INK, GREY, WIDTH


def lens(r1, r2, d):
    """Area shared by two circles whose centres are d apart."""
    if d >= r1 + r2:
        return 0.0
    if d <= abs(r1 - r2):
        return math.pi * min(r1, r2) ** 2
    a1 = r1 ** 2 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    a2 = r2 ** 2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    a3 = .5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) *
                        (d - r1 + r2) * (d + r1 + r2))
    return a1 + a2 - a3


def solve_d(r1, r2, target):
    """Separation that makes the shared area equal target. Bisection: the lens
    shrinks monotonically as the circles move apart, so this always converges."""
    lo, hi = abs(r1 - r2), r1 + r2
    for _ in range(80):
        mid = (lo + hi) / 2
        if lens(r1, r2, mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def venn(ax, nb, nf, nc, head, rmax=2.70):
    k = math.pi * rmax ** 2 / max(nb, nf)          # area per item
    rb, rf = math.sqrt(nb * k / math.pi), math.sqrt(nf * k / math.pi)
    d = solve_d(rb, rf, nc * k)
    cb, cf = 5.0 - d / 2, 5.0 + d / 2
    ax.set(xlim=(0, 10), ylim=(0, 10)); ax.axis('off')
    ax.add_patch(Circle((cb, 6.0), rb, facecolor=BUP, alpha=.26, edgecolor=BUP, lw=1.3))
    ax.add_patch(Circle((cf, 6.0), rf, facecolor=FENT, alpha=.26, edgecolor=FENT, lw=1.3))
    # Each label sits in the middle of its own horizontal span.
    xl = ((cb - rb) + (cf - rf)) / 2
    xr = ((cb + rb) + (cf + rf)) / 2
    xm = ((cf - rf) + (cb + rb)) / 2
    ax.text(xl, 6.0, str(nb - nc), ha='center', va='center', fontsize=13, color=INK)
    ax.text(xr, 6.0, str(nf - nc), ha='center', va='center', fontsize=13, color=INK)
    ax.text(xm, 6.0, str(nc), ha='center', va='center', fontsize=14,
            weight='bold', color=INK)
    ax.text(xl, 5.10, 'only', ha='center', fontsize=8.5, color=GREY)
    ax.text(xr, 5.10, 'only', ha='center', fontsize=8.5, color=GREY)
    ax.text(xm, 5.10, 'shared', ha='center', fontsize=8.5, color=GREY)
    ax.text(5.0, 9.75, head, ha='center', fontsize=10.5, color=INK)
    # Kept over the circle centres: at the circle EDGE the label ran off the
    # panel once the separation stopped being hand-set.
    ax.text(min(max(cb, 2.2), 7.8), 5.85 + rb + .35, f'Buprenorphine {nb}',
            ha='center', fontsize=9.5, color=BUP)
    ax.text(min(max(cf, 2.2), 7.8), 6.0 - rf - .62, f'Fentanyl {nf}',
            ha='center', fontsize=9.5, color=FENT)


f, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, 4.54))
venn(a1, 13, 14, 6, 'Genes  (CTD curated)')
venn(a2, 122, 199, 82, 'Pathways  (CTD enriched)')
a1.text(5.0, 1.80, 'OPRM1  CYP3A4  MAPK1\nMAPK3  IL2  IL4',
        ha='center', va='center', fontsize=9, color=INK)
a2.text(5.0, 1.80, '82 of 122 and 82 of 199\nare the same pathways',
        ha='center', va='center', fontsize=9, color=INK)
title(f, 'Six genes and eighty-two pathways are common to both drugs',
      'Circle areas and the shared area are both to scale, so the lens really is '
      '6 of 13 and 82 of 122.',
      'The six shared genes are the join used in the next section; every one of '
      'them is placed there.',
      'Genes entered CTD as symbols and came back with NCBI GeneIDs.',
      path='CTD, queried by chemical, returned as NCBI GeneID | receipts: SOURCES.md R05')
f.subplots_adjust(left=.015, right=.985, top=0.931, bottom=0.292)
save(f, 'r05_overlap')
