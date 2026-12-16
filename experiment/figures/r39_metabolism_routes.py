"""R39. The two breakdown routes, with the shared enzyme drawn once.

The old figure wrote CYP3A4 twice, as a label on each of two separate arrows.
That hides the entire reason the figure exists: it is ONE enzyme, and sharing
it is mechanism B of this interaction. Here CYP3A4 is a single box with two
arrows in and two out, so the sharing is the thing you see first.

R10's lower panel gives the 65/30 split as a part-to-whole bar. It does not
show where those parts go, and it does not show fentanyl's side at all.

The asymmetry was MEASURED, not assumed, and that is worth its own line: the
fentanyl paper tested CYP2C8 and found no correlation with it.

Colour: the two drug boxes and the arrows leaving them are drug identity, which
is what drug colour is for. The enzymes and metabolites are neither drug, so
they are ink. Nothing else is coloured.

Source: PROJECT_STATUS.md:1179 (Picard 2005, PMID 15743975 - CYP3A4 ~65%,
CYP2C8 ~30%), :1258 (PMID 8886601 - fentanyl r2=0.876 with CYP3A4 protein,
F=56.46 p<0.001; CYP2C8/2C9/2C19/2E1 no correlation), :774 (FDA buprenorphine
SPL - norbuprenorphine the only known active metabolite, respiratory depressant
in rats only at >=50x observed concentrations), :917 (norfentanyl inactive).
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from style2 import save, title, BUP, FENT, INK, GREY, FAINT, PALE, WIDTH

f = plt.figure(figsize=(WIDTH, 6.44))
ax = f.add_axes([0, 0.053, 1, 0.947]); ax.set_xlim(0, 10); ax.set_ylim(0, 10.6)
ax.axis('off')


def card(x, y, w, h, s, ec, fc=PALE, fs=9.2, lw=1.4, weight='normal'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=.06',
                                lw=lw, ec=ec, fc=fc))
    ax.text(x + w / 2, y + h / 2, s, ha='center', va='center', fontsize=fs,
            color=INK, linespacing=1.45, weight=weight)


def flow(p0, p1, c, lw=1.6):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=13,
                                 lw=lw, color=c, shrinkA=1, shrinkB=3))


card(.25, 7.95, 2.25, .92, 'Buprenorphine', BUP, weight='bold')
card(.25, 4.05, 2.25, .92, 'Fentanyl', FENT, weight='bold')
card(7.50, 7.95, 2.25, .92, 'Norbuprenorphine', INK, 'white')
card(7.50, 4.05, 2.25, .92, 'Norfentanyl', INK, 'white')

card(3.90, 7.95, 2.20, .92, 'CYP2C8', INK, 'white')
# Drawn once, deliberately: two arrows in and two out are the mechanism.
card(3.90, 5.45, 2.20, 1.25, 'CYP3A4\nthe only shared step', INK, '#E8EFF3',
     fs=9.2, lw=2.1)

flow((2.50, 8.62), (3.90, 8.52), BUP)
flow((2.50, 8.18), (3.90, 6.62), BUP)
flow((2.50, 4.62), (3.90, 5.72), FENT)
flow((6.10, 8.48), (7.50, 8.56), INK, 1.4)
flow((6.10, 6.58), (7.50, 8.10), INK, 1.4)
flow((6.10, 5.68), (7.50, 4.70), INK, 1.4)

BOX = dict(facecolor='white', edgecolor='none', pad=1.6)
ax.text(3.18, 8.86, 'about 30%', ha='center', fontsize=8.6, color=BUP, bbox=BOX)
ax.text(3.20, 7.38, 'about 65%', ha='center', fontsize=8.6, color=BUP, bbox=BOX)
ax.text(3.24, 5.20, 'all of it', ha='center', fontsize=8.6, color=FENT, bbox=BOX)

ax.text(8.48, 7.66, 'the only known active metabolite,\nbut depresses breathing '
                    'in rats\nonly at 50x the concentration seen',
        ha='center', va='top', fontsize=7.4, color=GREY, linespacing=1.5)
ax.text(8.62, 3.76, 'no opioid activity', ha='center', va='top',
        fontsize=7.8, color=GREY)

ax.plot([.25, 9.75], [2.86, 2.86], color=FAINT, lw=1.2)
ax.text(5.0, 2.36, 'The asymmetry was tested, not assumed',
        ha='center', fontsize=9.6, color=INK, weight='bold')
ax.text(5.0, 1.78, 'The fentanyl study put CYP2C8 on the bench beside CYP3A4. '
                   'Norfentanyl output tracked CYP3A4 protein\n'
                   'across ten human livers (r2 = 0.876, F = 56.46, p < 0.001) '
                   'and tracked CYP2C8, 2C9, 2C19 and 2E1 not at all.',
        ha='center', va='top', fontsize=8.4, color=INK, linespacing=1.6)

title(f, 'Two routes out, and one enzyme standing in both of them',
      'Glucuronidation is left out: a buprenorphine-only route '
      '(UGT1A1, 2B7; 1A3 for the metabolite).',
      'Percentages are in-vitro contributions to metabolite formation, not '
      'the fraction of a dose cleared in a person.',
      path='PMID 15743975 and 8886601; FDA buprenorphine SPL for the metabolite | receipts: SOURCES.md R39')
save(f, 'r39_metabolism_routes')
