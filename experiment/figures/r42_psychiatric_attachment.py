"""R42. Where the psychiatric evidence attaches. Form: a four-row crosswalk.

The psychiatric bonus is not a separate study and must not be drawn as one.
Ten figures in this report already stand on it - eight on addicted-brain
tissue, one on the drug classification, one on searching backwards from
withdrawal - and not one of them said so on its face. That is the same defect
the form audit caught nine times: the claim living outside the figure.

So this figure does not add evidence. It names what the evidence already in
the report is also doing, and where each piece attaches to the main argument.
Figure numbers on the left are the figures that carry that row.

The withdrawal row is drawn heaviest because it is the only one load-bearing
in both directions: it is mechanism C happening in people, which makes it the
interaction's clinical result AND the psychiatric link at once.

Source: PROJECT_STATUS.md:640 and :1530 (the decision not to separate this),
:898 (the order of the reasons, after the first was found thin), :1557.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from style2 import save, title, INK, GREY, FAINT, ALERT, PALE, WIDTH

H, STRIP = 6.5, .34
f = plt.figure(figsize=(WIDTH, H + STRIP))
ax = f.add_axes([0, STRIP / (H + STRIP), 1, 1 - STRIP / (H + STRIP)])
ax.set_xlim(0, 10); ax.set_ylim(0, 11.6); ax.axis('off')

ROWS = [
    ('The pair only meets in addiction care',
     'buprenorphine is classed twice: painkiller (N02AE01)\n'
     'AND dependence treatment (N07BC01). Fentanyl is\nwhat the patient was '
     'already exposed to.', 'R01',
     'Why this pair at all.\nThe premise of the\nwhole report.', False),
    ('Our own expression data is addicted brain',
     'GSE174409: 40 post-mortem donors, DSM diagnosis.\n'
     'Every expression result in this report comes from it.',
     'R11  R15  R16  R17  R31  R32  R36  R38',
     'The expression axis.\nIt has no other\ntissue to stand on.', False),
    ('Withdrawal is the interaction, seen in a clinic',
     '9 of 1,200 emergency patients, all fentanyl-positive.\n'
     'Genes found by searching backwards from withdrawal.',
     'R12      R40 is new',
     'Mechanism C, in people.\nBOTH sides need this\nrow.', True),
    ('Both regulators wrote it down',
     'Insomnia and depression appear in the approved\nlabels of both drugs.',
     'R41 is new', 'The regulatory record,\nbeside DDInter and DUR.', False),
]

for i, (head, body, figs, right, heavy) in enumerate(ROWS):
    y = 8.55 - i * 2.12
    c = ALERT if heavy else INK
    ax.add_patch(FancyBboxPatch((.22, y), 5.42, 1.86, boxstyle='round,pad=.05',
                                lw=1.9 if heavy else 1.2, ec=c,
                                fc='#FCF4F7' if heavy else PALE))
    ax.text(.44, y + 1.56, head, fontsize=9.5, color=c, weight='bold',
            va='center')
    ax.text(.44, y + .80, body, fontsize=7.9, color=INK, va='center',
            linespacing=1.55)
    ax.text(.44, y + .20, figs, fontsize=8.4, color=GREY, va='center',
            weight='bold')
    ax.add_patch(FancyArrowPatch((5.70, y + .93), (6.64, y + .93),
                                 arrowstyle='-|>', mutation_scale=12,
                                 lw=1.9 if heavy else 1.1, color=c,
                                 shrinkA=0, shrinkB=1))
    ax.add_patch(FancyBboxPatch((6.70, y + .12), 3.08, 1.62,
                                boxstyle='round,pad=.05',
                                lw=1.9 if heavy else 1.2, ec=c, fc='white'))
    ax.text(8.24, y + .93, right, ha='center', va='center', fontsize=8.2,
            color=INK, linespacing=1.6)

ax.text(2.93, 10.78, 'What the psychiatric axis is made of', ha='center',
        fontsize=9, color=GREY)
ax.text(8.24, 10.78, 'Where it attaches', ha='center', fontsize=9, color=GREY)

title(f, 'Not a separate chapter: ten figures already carry this',
      'Nothing here is new evidence. It names what evidence already in the '
      'report is also doing, and where.',
      'The third row is heaviest: the only one both arguments need, and the '
      'same mechanism read two ways.',
      'Ten of these twelve figures were already in the report. Only R40 and '
      'R41 were drawn for this axis.',
      path='no single external key: this maps figures already in this report '
           '| receipts: SOURCES.md R42')
save(f, 'r42_psychiatric_attachment')
