"""R6. Same site, different switch. Form: paired dots with intervals.
The finding is not "0.91 is bigger than 0.56" but that one estimate is tight and
the other is almost uninformative (0.19 to 1.62). Bars cannot show an interval,
so bars were the wrong form here.
2026-12-12: the title says "held consistently" and the interval widths do show
it, but the quantity behind the word - 5.6% against 40.3% between people - was
only in a footnote. It is now on the row it describes.
Source: 최종정리_16절_확정본.md 16-2 (1) and (14)."""
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, WIDTH

f, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, 4.34), gridspec_kw={'wspace': .40})

a1.plot([29, 69], [0, 0], color=FAINT, lw=5, solid_capstyle='round', zorder=1)
a1.plot([29], [0], 'o', ms=13, color=BUP, mec='white', mew=2, zorder=3)
a1.plot([69], [0], 'o', ms=13, color=FENT, mec='white', mew=2, zorder=3)
a1.text(29, .34, '29%', ha='center', fontsize=11, color=INK)
a1.text(69, .34, '69%', ha='center', fontsize=11, color=INK)
a1.text(29, -.42, 'buprenorphine', ha='center', fontsize=9, color=BUP)
a1.text(69, -.42, 'fentanyl', ha='center', fontsize=9, color=FENT)
a1.set_xlim(0, 100); a1.set_ylim(-1, 1); a1.set_yticks([])
a1.set_xticks([0, 50, 100]); a1.set_xlabel('Emax, % of full response', fontsize=9, color=GREY)
a1.set_title('In vitro', fontsize=10.5, color=INK, loc='left', pad=10)
bare(a1)

for y, v, lo, hi, c, nm, cv in ((1, .56, .50, .62, BUP, 'buprenorphine', 5.6),
                                (0, .91, .19, 1.62, FENT, 'fentanyl', 40.3)):
    a2.plot([lo, hi], [y, y], color=c, lw=3, solid_capstyle='round', alpha=.45)
    a2.plot([lo, lo, None, hi, hi], [y - .11, y + .11, None, y - .11, y + .11],
            color=c, lw=1.6)
    a2.plot([v], [y], 'o', ms=11, color=c, mec='white', mew=1.8, zorder=3)
    a2.text(v, y + .26, f'{v:.2f}', ha='center', fontsize=10.5, color=INK)
    a2.text(0, y - .28, f'{nm}   {lo:.2f} to {hi:.2f}', fontsize=8.6, color=GREY)
    a2.text(0, y - .48, f'varies {cv}% between people', fontsize=9, color=c,
            weight='bold')
a2.axvline(1.0, color=GREY, ls='--', lw=1.2)
a2.text(1.02, 1.52, 'full agonist', fontsize=9, color=GREY)
a2.set_xlim(0, 1.75); a2.set_ylim(-.80, 1.72); a2.set_yticks([])
a2.set_xticks([0, .5, 1.0, 1.5])
a2.set_xlabel('intrinsic activity, 95% CI', fontsize=9, color=GREY)
a2.set_title('In people', fontsize=10.5, color=INK, loc='left', pad=10)
bare(a2)
title(f, 'One switch is held part-way, and held consistently',
      'The fentanyl interval crosses 1.0, so that estimate alone cannot settle '
      'whether it is a full agonist.',
      path='no single external key: this is our reading of two papers | receipts: SOURCES.md R06')
f.subplots_adjust(left=.045, right=.985, top=0.848, bottom=0.286)
save(f, 'r06_efficacy')
