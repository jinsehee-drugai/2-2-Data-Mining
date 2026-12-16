"""R38. Three papers, one cohort. Form: convergence onto a drawn population.

R31 says this in a footnote. It is too important for a footnote: it decides how
many human studies this report is allowed to claim. Counting these three as
three would triple the apparent human evidence base.

Form: the three citations converge on ONE pool, and the pool is drawn as the
people it actually contains - 14 opioid-naive and 8 tolerant. A reader counts
them. Boxes joined by a bracket (the old version) show that something is
shared without showing how little there is.

Colour: papers and donors are not drugs, so no drug colour. Ink throughout;
ALERT only on the count that is easy to get wrong.

Source: PROJECT_STATUS.md:1144 (Algera 2020 PMID 32865832 -> Moss 2022
35085249 -> Olofsen 2022 35316224, same 14 + 8). Separate-source list:
PROJECT_STATUS.md:859, 842.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from style2 import save, title, INK, GREY, FAINT, ALERT, PALE, WIDTH

f = plt.figure(figsize=(WIDTH, 7.24))
ax = f.add_axes([0, 0.047, 1, 0.953]); ax.set_xlim(0, 10); ax.set_ylim(0, 11.1)
ax.axis('off')


def card(x, y, w, h, s, ec, fc=PALE, fs=8.6, lh=1.5, lw=1.3, ls='solid'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=.055',
                                lw=lw, ec=ec, fc=fc, ls=ls))
    ax.text(x + w / 2, y + h / 2, s, ha='center', va='center', fontsize=fs,
            color=INK, linespacing=lh)


PAPERS = [(.42, 'Algera 2021\nPMID 32865832\nfentanyl alone'),
          (3.62, 'Moss 2022\nPMID 35085249\nmeasured respiration'),
          (6.82, 'Olofsen 2022\nPMID 35316224\nreceptor model')]
for x, s in PAPERS:
    card(x, 8.55, 2.76, 1.42, s, INK)
    ax.add_patch(FancyArrowPatch((x + 1.38, 8.47), (5.0, 7.42),
                                 arrowstyle='-|>', mutation_scale=11,
                                 lw=1.2, color=GREY, shrinkA=0, shrinkB=2))

# The pool, drawn as the people in it.
ax.add_patch(FancyBboxPatch((.42, 4.78), 9.16, 2.56, boxstyle='round,pad=.07',
                            lw=1.7, ec=ALERT, fc='#FCF4F7'))
ax.text(5.0, 7.03, 'ONE set of participants', ha='center', fontsize=10.4,
        color=ALERT, weight='bold')


def people(x0, y0, n, per_row=7):
    for i in range(n):
        cx = x0 + (i % per_row) * .40
        cy = y0 - (i // per_row) * .50
        ax.add_patch(plt.Circle((cx, cy + .13), .095, color=INK, lw=0))
        ax.add_patch(FancyBboxPatch((cx - .105, cy - .26), .21, .30,
                                    boxstyle='round,pad=.02', lw=0, fc=INK))


people(1.28, 6.14, 14)
ax.text(2.46, 5.12, '14 opioid-naive', ha='center', fontsize=9, color=INK)
ax.plot([5.30, 5.30], [5.02, 6.56], color=FAINT, lw=1.6)
people(6.40, 6.14, 8, per_row=4)
ax.text(6.94, 5.12, '8 opioid-tolerant', ha='center', fontsize=9, color=INK)

ax.text(5.0, 4.36, 'Three citations. One study. Counted once.',
        ha='center', fontsize=10, color=ALERT, weight='bold')

ax.plot([.42, 9.58], [4.12, 4.12], color=FAINT, lw=1.2)
ax.text(5.0, 3.76, 'Everything below is a different set of people or records, '
                   'and is counted separately', ha='center', fontsize=8.8,
        color=GREY)

SEP = [(.42, 'Brain donors\nGSE174409\nOUD vs control'),
       (3.62, 'Emergency cohort\n1,200 visits\nwithdrawal on start'),
       (6.82, 'Molecular records\nsingle-drug assays\nno people at all')]
for x, s in SEP:
    card(x, 2.22, 2.76, 1.30, s, GREY, 'white', ls=(0, (4, 2.4)))

title(f, 'Three papers that look independent are one set of twenty-two people',
      'No participant-level link joins the top block to the bottom one. '
      'Nothing below shares a person with it.',
      'Algera gave fentanyl alone, Moss gave it on buprenorphine, Olofsen '
      'modelled those same recordings.',
      'This is why the report claims one controlled human study, not three.',
      path='PMID 32865832, 35085249 and 35316224 | receipts: SOURCES.md R38',
      also='the brain donors are a separate psychiatric cohort')
save(f, 'r38_one_cohort')
