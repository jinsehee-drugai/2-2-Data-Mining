"""R41. What the two regulators wrote under "psychiatric".

The fourth axis tying this pair to the psychiatric bonus is not ours at all:
both approved labels carry insomnia and depression. Nothing in the set drew it.

The two labels are NOT comparable and the figure must not pretend they are.
The fentanyl label gives rates against placebo. The buprenorphine label gives
terms and no rates. Drawing four bars would invent two of them, so the right
panel is a list with the absence marked, not a bar at zero. A missing rate and
a rate of zero are different things, and only one of them is in the document.

What survives the asymmetry is the overlap: insomnia and depression appear on
both. That is the claim, and it needs no numbers from the buprenorphine side.

2026-12-12 form re-check: the title claimed the overlap and the form showed the
difference - two panels, split apart, loudest message "these cannot be
compared". Which two terms overlapped was nowhere on the page, and anxiety,
which is on one label only, sat in the same list as the two that are on both.
Fixed by ALIGNMENT: the right panel now shares the left panel's rows, so a term
on both labels sits on one line across the figure, and anxiety drops below a
rule as the one that does not.

Source: PROJECT_STATUS.md:775 and :917 (FDA label adverse_reactions sections,
fentanyl and buprenorphine).
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, ALERT, WIDTH

f, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, 4.2),
                           gridspec_kw={'width_ratios': [1.32, 1], 'wspace': .42})

ROWS = [('Insomnia', 10, 7), ('Depression', 1, 0)]
for i, (nm, drug, plac) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    a1.plot([plac, drug], [y, y], color=FAINT, lw=4, solid_capstyle='round',
            zorder=1)
    a1.plot([plac], [y], 'o', ms=10, color=INK, mec='white', mew=1.6, zorder=3)
    a1.plot([drug], [y], 'o', ms=10, color=FENT, mec='white', mew=1.6, zorder=3)
    a1.text(drug, y + .30, f'{drug}%', ha='center', fontsize=9.4, color=FENT,
            weight='bold')
    a1.text(plac, y - .40, f'{plac}%', ha='center', fontsize=9.4, color=INK)
    a1.text(-1.5, y, nm, ha='right', va='center', fontsize=9.6, color=INK)
a1.set_xlim(-1.3, 12.6); a1.set_ylim(-.95, 1.72)
a1.set_xticks([0, 5, 10]); a1.set_xticklabels(['0%', '5%', '10%'], fontsize=8.2)
a1.set_yticks([])
a1.set_title('Fentanyl label: rates, with placebo', fontsize=9.4, color=INK,
             loc='left', pad=8)
a1.text(12.4, -.78, 'orange = on the drug,  ink = on placebo', ha='right',
        fontsize=8.2, color=GREY)
bare(a1)

# Rows share the left panel's y, so a term on BOTH labels reads across the page
# on one line. That is the claim, and alignment is what carries it.
for nm, y in (('Insomnia', 1), ('Depression', 0), ('Anxiety', -.72)):
    a2.text(.04, y, nm, fontsize=9.6, color=INK, va='center')
    if y >= 0:
        a2.text(.97, y, 'no rate given', ha='right', fontsize=8.4, color=GREY,
                va='center')
    if y >= 0:
        # Under the row, not through it. Drawn at the text's y it read as a
        # strikethrough across both the term and its value.
        a2.plot([.02, .98], [y - .26, y - .26], color=FAINT, lw=1.2, zorder=0)
a2.plot([.02, .98], [-.42, -.42], color=INK, lw=1.0)
a2.text(.97, -.72, 'on this label only', ha='right', fontsize=8.2,
        color=INK, va='center')
a2.set_xlim(0, 1); a2.set_ylim(-1.02, 1.72)
a2.set_title('Buprenorphine: the same two',
             fontsize=9.0, color=INK, loc='left', pad=8)
a2.set_xticks([]); a2.set_yticks([])
a2.axis('off')

title(f, 'Both labels carry insomnia and depression',
      'The two rows above the rule run straight across: those terms are on '
      'both labels. No number crosses the gap.',
      'A term with no rate is not a rate of zero. Only the fentanyl label was '
      'written with a placebo column.',
      'Rates come from a table, not from a test. Ten against seven is a '
      'difference in a document, not a result.',
      path='FDA Structured Product Labels, adverse reactions section, both '
           'drugs | receipts: SOURCES.md R41')
f.subplots_adjust(left=.135, right=.975, top=.835, bottom=.265)
save(f, 'r41_label_psychiatric')
