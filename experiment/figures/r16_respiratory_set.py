"""R16. Testing our own endpoint against the background rate. Form: meter against
a baseline marker. The claim is "below what chance would give", so the baseline
has to be IN the picture, not in the caption.
Source: 최종정리_16절_확정본.md 16-3"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import getthis, save, title, BUP, INK, GREY, FAINT, ALERT, WIDTH

ROWS = [('DLPFC', 4.35, 0, 12), ('Nucleus accumbens', 12.47, 1, 13)]
f, ax = plt.subplots(figsize=(WIDTH, 4.24))
ax.set_xlim(0, 1); ax.set_ylim(-1.30, 2.0); ax.axis('off')
X0, XW, SCALE = .02, .60, 20.0
for i, (region, base, hit, n) in enumerate(ROWS):
    y = 1 - i
    obs = hit / n * 100
    ax.text(X0, y + .40, region, fontsize=10, color=INK)
    ax.add_patch(FancyBboxPatch((X0, y + .04), XW, .20,
                                boxstyle='round,pad=0,rounding_size=.02',
                                facecolor=FAINT, lw=0))
    if obs > 0:
        ax.add_patch(FancyBboxPatch((X0, y + .04), XW * obs / SCALE, .20,
                                    boxstyle='round,pad=0,rounding_size=.02',
                                    facecolor=BUP, lw=0))
    bx = X0 + XW * base / SCALE
    ax.plot([bx, bx], [y - .10, y + .28], color=ALERT, lw=2)
    ax.text(bx, y - .14, f'{base}% expected by chance', fontsize=8.4,
            color=ALERT, ha='center', va='top')
    ax.text(X0 + XW + .03, y + .145, f'{hit} of {n}', fontsize=11,
            weight='bold', color=INK, va='center')
    ax.text(X0 + XW + .145, y + .145, f'= {obs:.1f}% found', fontsize=9.5,
            color=GREY, va='center')
ax.text(X0, -.62, 'Both regions came in at or below the rate chance alone would give.',
        fontsize=9.5, color=INK)
ax.text(X0, -.92, 'This negative result is why the respiratory evidence in this report '
                  'comes from breathing\nmeasurements rather than from gene expression. '
                  'It justifies the design; it does not weaken it.',
        fontsize=8.8, color=GREY, va='top', linespacing=1.5)
f.suptitle('Our own endpoint did not light up in brain tissue',
           fontsize=12, weight='bold', color=INK, y=.975)
f.subplots_adjust(left=.015, right=.985, top=0.913, bottom=0.122)
getthis(f, 'GEO GSE174409, respiratory gene set against the whole-transcriptome baseline | receipts: SOURCES.md R16',
         also='opioid use disorder brain tissue')
save(f, 'r16_respiratory_set')
