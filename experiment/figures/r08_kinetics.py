"""R8. How long each drug stays on the receptor. Form: decay lines for the paired
measurement, then a range strip for the cross-method spread - a spread is a range,
not a bar, and drawing it as one number would hide why the single number is unsafe.
Source: efficacy_20261211/Villiger1981_뇌줄기와온도.md; PDF_우선3편.md:71-79;
        최종정리_16절_확정본.md 16-2 (14)."""
import numpy as np, matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, WIDTH

t = np.linspace(0, 240, 500)
f, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, 4.34),
                           gridspec_kw={'width_ratios': [1.25, 1], 'wspace': .42})
for th, c in ((166.4, BUP), (6.8, FENT)):
    a1.plot(t, 100 * .5 ** (t / th), color=c, lw=2.4)
a1.text(112, 72, 'Buprenorphine\n166.4 min', fontsize=9, color=BUP)
a1.text(112, 16, 'Fentanyl\n6.8 min', fontsize=9, color=FENT)
a1.axvline(60, color=GREY, ls='--', lw=1.1)
a1.text(63, 97, 'at 1 hour', fontsize=9, color=GREY)
for th, c, lab, dy in ((166.4, BUP, '78%', 8), (6.8, FENT, '0.2%', 7)):
    v = 100 * .5 ** (60 / th)
    a1.plot([60], [v], 'o', ms=8, color=c, mec='white', mew=1.5, zorder=3)
    a1.text(66, v + dy, lab, fontsize=10, color=c)
a1.set_xlim(0, 240); a1.set_ylim(-7, 106)
a1.set_xticks([0, 60, 120, 180, 240])
a1.set_xlabel('minutes after binding', fontsize=9, color=GREY)
a1.set_ylabel('still bound, %', fontsize=9, color=GREY)
a1.set_title('One paper, one set of conditions', fontsize=10.5, color=INK, loc='left', pad=8)
bare(a1)

SPREAD = [('Villiger 1981', 40, 43), ('Boas & Villiger 1985', 166.4, 166.4),
          ('koff with GDP', 239, 239), ('Bidlack 2018', 200, 1380)]
for i, (nm, lo, hi) in enumerate(SPREAD):
    y = len(SPREAD) - 1 - i
    if hi > lo:
        a2.plot([lo, hi], [y, y], color=BUP, lw=5, solid_capstyle='round', alpha=.55)
        a2.text((lo * hi) ** .5, y + .26, f'{lo:g}-{hi:g}', ha='center', fontsize=8.8, color=INK)
    else:
        a2.plot([lo], [y], 'o', ms=10, color=BUP, mec='white', mew=1.6)
        a2.text(lo, y + .26, f'{lo:g}', ha='center', fontsize=8.8, color=INK)
    a2.text(30, y - .30, nm, fontsize=8.4, color=GREY)
a2.set_xscale('log'); a2.set_xlim(25, 2200); a2.set_ylim(-.75, 3.8)
a2.set_yticks([]); a2.set_xticks([100, 1000]); a2.set_xticklabels(['100', '1,000'])
a2.set_xlabel('buprenorphine half-life, min', fontsize=9, color=GREY)
a2.set_title('Across methods', fontsize=10.5, color=INK, loc='left', pad=8)
bare(a2)
title(f, 'The pair is comparable only inside one experiment',
      'Only the left panel is a fair comparison: both drugs, same preparation, same '
      'temperature, same paper.',
      'Across methods buprenorphine alone spans 40 to 1,380 minutes, so a single '
      'number is never quoted.',
      path='Villiger 1981, rat brainstem; human koff from Olofsen 2022, PMID 35316224 | receipts: SOURCES.md R08')
f.subplots_adjust(left=.085, right=.985, top=0.848, bottom=0.286)
save(f, 'r08_kinetics')
