"""R28. Whichever drug arrives first decides the outcome. Form: before-and-after
dots on a shared percentage axis, since both panels really are percentages of
fentanyl bound - the one place in this set where two panels may share a scale.
Source: 보고서_반영안_최종.md 제1부 ④ (Boas & Villiger 1985, rat brain)"""
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, WIDTH

f, ax = plt.subplots(figsize=(WIDTH, 4.54))
ROWS = [('Buprenorphine 45 min first', 20, 3, 'given together', 'buprenorphine first', BUP),
        ('Fentanyl first, then 2 hours', 100, 9, 'at the start', 'after 2 hours', FENT)]
for i, (head, a, b, la, lb, c) in enumerate(ROWS):
    y = (len(ROWS) - 1 - i) * 1.5   # room for the dropped caption
    ax.plot([a, b], [y, y], color=FAINT, lw=5, solid_capstyle='round', zorder=1)
    ax.plot([a], [y], 'o', ms=11, color=FAINT, mec=GREY, mew=1.6, zorder=3)
    ax.plot([b], [y], 'o', ms=12, color=c, mec='white', mew=2, zorder=3)
    ax.text(a, y + .22, f'{a}%', ha='center', fontsize=10, color=GREY)
    ax.text(b, y + .22, f'{b}%', ha='center', fontsize=10.5, color=c, weight='bold')
    # Close dots give overlapping captions, so the lower value drops a line.
    near = abs(a - b) < 34
    ax.text(a, y - .26, la, ha='center', fontsize=8.2, color=GREY)
    ax.text(b, y - (.50 if near else .26), lb, ha='center', fontsize=8.2, color=c)
    ax.text(0, y + .52, head, fontsize=9.5, color=INK,
            transform=ax.get_yaxis_transform())
ax.set_xlim(-6, 112); ax.set_ylim(-1.05, 2.45)
ax.set_yticks([]); ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xlabel('fentanyl bound, % ', fontsize=9, color=GREY)
bare(ax); ax.grid(axis='x', color=FAINT, lw=.6, alpha=.6); ax.set_axisbelow(True)
title(f, 'The order of arrival decides the result',
      'Fentanyl needs 10 minutes to bind and buprenorphine 30, but buprenorphine '
      'then stays far longer.',
      'Rat brain, one paper, same conditions throughout. Not measured in people.',
      path='Boas and Villiger 1985, rat brain | receipts: SOURCES.md R28')
f.subplots_adjust(left=.035, right=.985, top=0.866, bottom=0.274)
save(f, 'r28_order')
