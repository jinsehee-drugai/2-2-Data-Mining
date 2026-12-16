"""R14. How many conditions each shared gene is linked to. Form: ranked bars.
This one is a genuine magnitude comparison on one axis, which is exactly where
bars belong. A gene tied to 36 conditions is not evidence about ours.
2026-12-12: a long bar here means the gene is LESS useful, the opposite of how
a bar reads. The axis now says which way is worse, and each bar carries the
grade the text gives it. The colouring was also wrong: PDYN was drawn like our
genes although it is in neither drug's list - that is the point of showing it.
Source: 연결_종합_20261211.md 제5부; PROJECT_STATUS.md lines 874-875"""
import matplotlib.pyplot as plt
from style2 import save, title, ranked, BUP, INK, GREY, FAINT, WIDTH

DATA = [('CYP3A4', 7), ('PDYN', 21), ('OPRM1', 22),
        ('MAPK1', 31), ('MAPK3', 31), ('IL2', 36)]
GRADE = {'CYP3A4': ('claim-grade', BUP), 'OPRM1': ('claim-grade', BUP),
         'PDYN': ('in neither drug list', GREY),
         'MAPK1': ('supporting only', FAINT), 'MAPK3': ('supporting only', FAINT),
         'IL2': ('supporting only', FAINT)}
cols = [GRADE[n][1] for n, _ in DATA]
f, ax = plt.subplots(figsize=(WIDTH, 4.34))
ranked(ax, [d[0] for d in DATA], [d[1] for d in DATA], cols)
for i, (n, v) in enumerate(DATA):
    ax.text(v + .8, i, str(v), va='center', fontsize=10, color=INK)
    g, c = GRADE[n]
    ax.text(44, i, g, va='center', fontsize=8.6, color=c if c is not FAINT else GREY)
ax.set_xlim(0, 68); ax.set_xticks([0, 10, 20, 30, 40])
ax.annotate('', xy=(40, -.92), xytext=(4, -.92),
            arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1.1))
ax.text(22, -1.22, 'linked to more conditions  =  explains ours less',
        ha='center', fontsize=8.6, color=GREY)
ax.set_ylim(-1.5, 5.6)
ax.set_xlabel('conditions this gene is linked to in CTD', fontsize=9, color=GREY)
# The axis stops where the data stops; the extra width is only the grade column.
ax.spines['bottom'].set_bounds(0, 40)
title(f, 'A gene linked to everything explains nothing in particular',
      'MAPK1, MAPK3 and IL2 sit near the top, so their appearance in our overlap '
      'was downgraded to supporting.',
      'PDYN is in neither drug\'s gene list. It is drawn to show the set was not '
      'chosen to fit.',
      path='CTD, count of direct-evidence disease links per gene | receipts: SOURCES.md R14')
f.subplots_adjust(left=.115, right=.985, top=0.857, bottom=0.313)
save(f, 'r14_specificity')
