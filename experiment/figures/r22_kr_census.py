"""R22. What kind of interaction the Korean database actually records.
Form: segmented bars of mechanism type. The finding is categorical, not a
magnitude: every entry is about blood levels or sedation, and none is about
competition at the receptor.
Only query-result counts are used from this source; its prose is not quoted.
2026-12-12: the finding is an ABSENCE, and the figure stated it in bold text
while the two things that DO exist were drawn as bars. A zero drawn as a
sentence beside two bars reads as a footnote, not as the result. The absence now
gets a row of its own, on the same track width, left empty.
Source: kpic_ddi_20261211/약학정보원_상호작용DB.md"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import save, title, BUP, FENT, INK, GREY, FAINT, ALERT, WIDTH

SHADES_B = ['#1A74A8', '#4E97C2', '#8FBDD8']
SHADES_F = ['#C2600F', '#D98A42', '#E8B588']
ROWS = [('Buprenorphine   32 of 43 entries classified',
         [('benzodiazepine (sedation)', 21), ('protease inhibitor (CYP3A4)', 9),
          ('cimetidine (CYP3A4)', 2)], SHADES_B, 32),
        ('Fentanyl   25 of 25 entries classified',
         [('CYP3A4 route', 18), ('barbiturate (sedation)', 5),
          ('amiodarone (mechanism unknown)', 2)], SHADES_F, 25)]

f, ax = plt.subplots(figsize=(WIDTH, 5.64))
ax.set_xlim(0, 1); ax.set_ylim(-2.18, 2.05); ax.axis('off')
for i, (head, segs, shades, tot) in enumerate(ROWS):
    y = 1 - i
    ax.text(.015, y + .40, head, fontsize=9.8, color=INK)
    x = .015
    for (nm, v), c in zip(segs, shades):
        w = v / tot * .66
        ax.add_patch(FancyBboxPatch((x, y + .06), w, .19,
                                    boxstyle='round,pad=0,rounding_size=.012',
                                    facecolor=c, lw=0))
        if v >= 5:
            ax.text(x + w / 2, y + .155, str(v), ha='center', va='center',
                    fontsize=9.5, color='white', weight='bold')
        x += w + .004
    ax.text(.015, y - .10, '   '.join(f'{v} {nm}' for nm, v in segs),
            fontsize=7.6, color=GREY, va='center')
# The third row: same track, nothing in it.
ax.text(.015, -.42, 'Antagonism at the receptor   0 of 43 and 0 of 25',
        fontsize=9.8, color=ALERT)
ax.add_patch(FancyBboxPatch((.015, -.76), .66, .19,
                            boxstyle='round,pad=0,rounding_size=.012',
                            facecolor='white', edgecolor=ALERT, lw=1.3, ls=(0, (3, 2))))
ax.text(.345, -.665, 'empty', ha='center', va='center', fontsize=9,
        color=ALERT, weight='bold')
ax.text(.015, -1.00, 'no opioid-with-opioid pair is listed at all', fontsize=7.6,
        color=GREY, va='center')

ax.text(.015, -1.36, 'Diazepam and midazolam are listed as contraindicated; '
                     'the receptor is not mentioned.', fontsize=8.8, color=INK)
ax.text(.015, -1.80, 'Eleven buprenorphine entries ran through CYP3A4 and twenty-one '
                    'through sedation; eleven of the forty-three\nreturned no '
                    'classifiable mechanism, so the bar is drawn to 32 rather than 43.',
        fontsize=8.5, color=GREY, va='center', linespacing=1.5)
title(f, 'The national database records blood levels and sedation, not the receptor',
      'Both drugs bind the same receptor, and that is the one interaction no '
      'entry describes.',
      'Counts only: the entries themselves are not quoted here.',
      path='KPIC drug-interaction database; query-result counts only, prose not quoted | receipts: SOURCES.md R22')
f.subplots_adjust(left=.015, right=.985, top=0.901, bottom=0.187)
save(f, 'r22_kr_census')
