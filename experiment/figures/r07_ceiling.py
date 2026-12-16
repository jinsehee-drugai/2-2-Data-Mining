"""R7. Two results from the same fit: buprenorphine is the more potent, and the
difference that matters is at the floor, not in the shape of the curve.
Form: lines for the dose-response (a curve is a curve), then a floor panel,
because drawing both curves on one axis makes them meet at the bottom and hides
the very thing the figure is about.
2026-12-12: the floor panel used to label 4.5 "ceiling" and 4.0 "no ceiling" in
bold. Those were the loudest marks on it, and they said the opposite of the
footnote, which reports the two floors as not distinguishable. The bold now sits
on the thing that actually differs - whether apnoea happened - and the two
floors are drawn as the matching pair they are.
Source: five_more_papers_read.md (Dahan 2005, PMID 15833777, 48 people)."""
import numpy as np, matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, ALERT, WIDTH

d = np.logspace(-1.3, 1.3, 400)
def vent(v0, emax, ed50, g): return v0 - emax * d ** g / (ed50 ** g + d ** g)

f, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, 4.74),
                           gridspec_kw={'width_ratios': [1.45, 1], 'wspace': .45})
a1.plot(d, vent(24.5, 20.0, 0.9, 3.0), color=BUP, lw=2.4, label='Buprenorphine')
a1.plot(d, vent(24.1, 20.1, 1.5, 2.0), color=FENT, lw=2.4, label='Fentanyl')
a1.plot([0.9, 0.9], [2.2, 14.5], color=BUP, lw=1, alpha=.55)
a1.plot([1.5, 1.5], [2.2, 14.1], color=FENT, lw=1, alpha=.55)
a1.text(0.80, 1.1, 'ED50 0.9', ha='right', fontsize=9, color=BUP)
a1.text(1.70, 1.1, 'ED50 1.5', ha='left', fontsize=9, color=FENT)
a1.set_xscale('log'); a1.set_xlim(.05, 20); a1.set_ylim(0, 27)
a1.set_xticks([.1, 1, 10]); a1.set_xticklabels(['0.1', '1', '10'])
a1.set_xlabel('dose, ug (log scale)', fontsize=9, color=GREY)
a1.set_ylabel('minute ventilation, L/min', fontsize=9, color=GREY)
a1.legend(loc='upper right', frameon=False, fontsize=9.5)
a1.set_title('Lower ED50 = more potent', fontsize=10.5, color=INK, loc='left', pad=8)
bare(a1)

a2.axhspan(-.7, .7, color=ALERT, alpha=.10, zorder=0)
a2.axhline(0, color=ALERT, lw=1.5)
a2.text(1.55, -1.05, 'zero = apnoea', ha='right', fontsize=9, color=ALERT)
a2.plot([0, 1], [4.5, 4.0], color=FAINT, lw=3, solid_capstyle='round', zorder=1)
for x, v, c, obs in ((0, 4.5, BUP, '0'), (1, 4.0, FENT, '4')):
    a2.plot([x, x], [0, v], color=FAINT, lw=4, solid_capstyle='round', zorder=1)
    a2.plot([x], [v], 'o', ms=12, color=c, mec='white', mew=2, zorder=3)
    a2.text(x, v + .8, f'{v}', ha='center', fontsize=10.5, color=INK)
    a2.text(x, -2.9, obs, ha='center', fontsize=17, color=c, weight='bold')
a2.text(.5, 7.0, 'the two floors are not\ndistinguishable', ha='center',
        fontsize=8.8, color=GREY, linespacing=1.4)
a2.text(.5, -4.5, 'subjects with apnoea', ha='center', fontsize=9, color=INK)
a2.set_xlim(-.6, 1.6); a2.set_ylim(-5.6, 9.5)
a2.set_xticks([0, 1]); a2.set_xticklabels(['Buprenorphine', 'Fentanyl'], fontsize=9)
a2.set_ylabel('lowest ventilation reached, L/min', fontsize=9, color=GREY)
a2.set_title('Apnoea, not the floor', fontsize=10.5, color=INK, loc='left', pad=8)
bare(a2)
title(f, 'The ceiling is a floor above zero, not a flatter curve',
      'Buprenorphine stops at 4.5 L/min, above zero. Fentanyl reaches 4.0, '
      'not distinguishable from it.',
      'Maximum effect lasted 117 minutes for buprenorphine and 4.8 for fentanyl.',
      path='PMID 15833777 (Dahan 2005, 48 people) | receipts: SOURCES.md R07')
f.subplots_adjust(left=.095, right=.985, top=0.847, bottom=0.281)
save(f, 'r07_ceiling')
