"""R25. Where each of the six shared genes landed, including the one dropped.
Form: card table. A placement is a classification, not a quantity.
Source: 연결_종합_20261211.md 제4부"""
from style2 import getthis, canvas, save, BUP, INK, GREY, FAINT, ALERT, PALE, WIDTH
from matplotlib.patches import FancyBboxPatch

ROWS = [('OPRM1', '1 of the 15 respiratory\ninsufficiency genes', 'Receptor', 'core', BUP),
        ('MAPK1  MAPK3', '2 of the 59 withdrawal\ngenes', 'Signalling', 'supporting', GREY),
        ('CYP3A4', 'no link to any\nharm set', 'Metabolism', 'negative', GREY),
        ('IL2', 'major depressive\ndisorder', 'Psychiatric', 'supporting', GREY),
        ('IL4', 'respiratory hypersensitivity,\nan asthma type', 'none', 'dropped', ALERT)]
H = 6.0
f, a = canvas(H)
a.text(3.5, H - .24, 'All six shared genes were placed, and one of them was dropped',
       ha='center', fontsize=11.6, weight='bold', color=INK)
for x, t in ((.14, 'Gene'), (1.66, 'Where it meets a harm'), (4.26, 'Axis'), (5.40, 'Verdict')):
    a.text(x, H - .74, t, fontsize=9, color=GREY)
y = H - .92
for gene, where, axis, verdict, c in ROWS:
    y -= .76
    a.add_patch(FancyBboxPatch((.10, y), 1.44, .66, boxstyle='round,pad=.015',
                               facecolor=PALE if c is not ALERT else '#FBEFF4',
                               edgecolor=c, lw=1.2))
    a.text(.82, y + .33, gene, ha='center', va='center', fontsize=9.5,
           color=INK, weight='bold')
    a.text(1.66, y + .33, where, va='center', fontsize=9, color=INK, linespacing=1.4)
    a.text(4.26, y + .33, axis, va='center', fontsize=9, color=INK)
    a.text(5.40, y + .33, verdict, va='center', fontsize=10, color=c,
           weight='bold' if verdict in ('core', 'dropped') else 'normal')
a.text(3.5, .76, 'A gene that leads nowhere is still a result. IL4 points to an '
                 'asthma-type condition,\nwhich is not our endpoint, so it was set '
                 'aside rather than stretched to fit.',
       ha='center', va='center', fontsize=9.5, color=INK, linespacing=1.45)
a.text(3.5, .18, 'MAPK1 and MAPK3 were downgraded after counting how many '
                 'conditions they touch.',
       ha='center', va='center', fontsize=8.8, color=GREY)
getthis(f, 'CTD curated gene lists for both drugs, joined on gene symbol | receipts: SOURCES.md R25')
save(f, 'r25_six_genes')
