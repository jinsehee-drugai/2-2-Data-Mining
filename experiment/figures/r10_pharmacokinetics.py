"""R10. Getting to the brain, and getting broken down.
Forms: paired dots for the two-drug comparisons (each row scaled to its own larger
value, because minutes, a ratio and logP cannot share an axis - the dual-axis
alternative is the one thing never to do), then a segmented bar for one drug's
clearance split, which is a part-to-whole and not a comparison.
2026-12-12: the bar length always did encode something real - how many times
apart the two drugs are on that row - but nothing on the figure said so, so a
reader had to infer the encoding from the values. The multiple is now printed on
each bar, and the direction of row 1 is stated, since lower means faster there.
Excluded on purpose: protein binding and patch half-life. They come from a
secondary Korean drug-information site whose prose is not quoted here, and the
record itself marks them unverified (pdf_20261211/성분정보_대조.md:71).
Source: five_more_papers_read.md:31-32,40; new_human_evidence.md:71-72;
        real_final/data/pk_2c_evidence.md"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, WIDTH

f, (a1, a2) = plt.subplots(2, 1, figsize=(WIDTH, 5.84),
                           gridspec_kw={'height_ratios': [1.4, 1], 'hspace': .22})

ROWS = [('Brain catch-up time, min\n(lower = arrives sooner)', 75.3, 16.4,
         'another study of the same quantity: 251 and 6.9'),
        ('Brain to plasma ratio', 7, 4, None),
        ('Fat solubility, logP', 4.98, 2.3, None)]
for i, (nm, b, ft, note) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    hi = max(b, ft)
    a1.plot([min(b, ft) / hi, 1], [y, y], color=FAINT, lw=5,
            solid_capstyle='round', zorder=1)
    for v, c in ((b, BUP), (ft, FENT)):
        a1.plot([v / hi], [y], 'o', ms=12, color=c, mec='white', mew=2, zorder=3)
        a1.text(v / hi, y + .20, f'{v:g}', ha='center', fontsize=9.5, color=c)
    a1.text((min(b, ft) / hi + 1) / 2, y - .18, f'{hi / min(b, ft):.1f}x apart',
            ha='center', va='center', fontsize=8, color=INK,
            bbox=dict(facecolor='white', edgecolor='none', pad=1.4))
a1.set_xlim(-.05, 1.12); a1.set_ylim(-.55, 2.45)
a1.set_xticks([])
a1.set_yticks(range(len(ROWS)))
a1.set_yticklabels([r[0] for r in ROWS][::-1], fontsize=9.2, color=INK)
bare(a1)
a1.spines['bottom'].set_visible(False)
a1.set_title('Bar length = how many times apart. Units differ by row.',
             fontsize=8.8, color=GREY, loc='left', pad=6)

a2.set_xlim(0, 1); a2.set_ylim(0, 1); a2.axis('off')
SEG = [('CYP3A4', 65, BUP), ('CYP2C8', 30, '#7FB0CC'), ('not specified', 5, FAINT)]
x = .0
for nm, pct, c in SEG:
    a2.add_patch(FancyBboxPatch((x, .60), pct / 100 * .66, .17,
                                boxstyle='round,pad=0,rounding_size=.012',
                                facecolor=c, lw=0))
    if pct >= 30:
        a2.text(x + pct / 200 * .66, .685, f'{nm}  {pct}%', ha='center',
                va='center', fontsize=9.2, color='white', weight='bold')
    x += pct / 100 * .66 + .005
a2.text(0, .86, 'Buprenorphine clearance, split by enzyme', fontsize=9.5, color=INK)
a2.text(.69, .685, 'rest not specified', va='center', fontsize=8.4, color=GREY)
a2.text(0, .36, 'Fentanyl uses CYP3A4 alone, and its clearance tracks that '
                'enzyme: r2 = 0.876.', fontsize=9.2, color=FENT)
a2.text(0, .20, 'Buprenorphine makes an active metabolite, norbuprenorphine.\n'
                'Norfentanyl is inactive.', fontsize=9, color=GREY,
        va='top', linespacing=1.5)
title(f, 'Fentanyl arrives first; buprenorphine stays and leaves two ways',
      'A shared enzyme is why their blood levels can interact before their '
      'receptors ever do.',
      'Protein binding and patch half-life were left out: the source marks '
      'them unverified.',
      'Another study of brain catch-up time gives 251 and 6.9 minutes for the '
      'same pair.',
      path='PMID 15743975 and 8886601 for the enzyme split; brain-entry and logP in the receipts | receipts: SOURCES.md R10')
f.subplots_adjust(left=.255, right=.985, top=0.882, bottom=0.223)
save(f, 'r10_pharmacokinetics')
