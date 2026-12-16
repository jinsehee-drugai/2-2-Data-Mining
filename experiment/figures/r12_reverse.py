"""R12. Starting from the harm instead of the drug. Form: a row per condition,
with the gene that came back drawn as the mark.

2026-12-12: this used to be four meters of 1-of-15, 2-of-59, 1-of-109, 1-of-115.
Four almost empty bars say "there is hardly any overlap", which is the opposite
of the title. The share was never the claim - WHICH gene came back was, and the
same name coming back three times out of four is what the figure is for. The
track is now a container for the condition's gene set, not a quantity, and the
gene names are the loudest thing on it. The small shares are still stated,
because 1 of 109 is weak and the figure must not hide that either.
Source: 연결_종합_20261211.md 제3부; harm_first_20261211/RECEIPTS.json"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import save, title, BUP, INK, GREY, FAINT, PALE, ALERT, WIDTH

ROWS = [('Respiratory Insufficiency', 'D012131', 15, ['OPRM1']),
        ('Substance Withdrawal Syndrome', 'D013375', 59, ['MAPK1', 'MAPK3']),
        ('Seizures', 'D012640', 109, ['OPRM1']),
        ('Substance-Related Disorders', 'D019966', 115, ['OPRM1'])]

f, ax = plt.subplots(figsize=(WIDTH, 4.94))
ax.set_xlim(0, 1); ax.set_ylim(-1.78, 4.10); ax.axis('off')
ax.text(.015, 3.78, 'condition, searched first', fontsize=8.4, color=GREY)
ax.text(.355, 3.78, 'genes CTD returns', fontsize=8.4, color=GREY)
ax.text(.565, 3.78, 'of those, ours', fontsize=8.4, color=GREY)

for i, (name, mesh, n, hits) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    ax.text(.015, y + .30, name, fontsize=9.8, color=INK)
    ax.text(.015, y - .01, mesh, fontsize=8.2, color=GREY)
    # A container, not a meter: its width says nothing, the count inside does.
    ax.add_patch(FancyBboxPatch((.355, y + .07), .175, .30,
                                boxstyle='round,pad=0,rounding_size=.016',
                                facecolor=FAINT, lw=0))
    ax.text(.4425, y + .22, f'{n}', ha='center', va='center', fontsize=11,
            color=INK, weight='bold')
    x = .565
    for g in hits:
        w = .105 if len(g) <= 5 else .115
        ax.add_patch(FancyBboxPatch((x, y + .07), w, .30,
                                    boxstyle='round,pad=0,rounding_size=.016',
                                    facecolor=PALE, edgecolor=BUP, lw=1.3))
        ax.text(x + w / 2, y + .22, g, ha='center', va='center', fontsize=9.6,
                color=BUP, weight='bold')
        x += w + .014
    ax.text(x + .018, y + .22, f'{len(hits)} of {n}', va='center',
            fontsize=8.6, color=GREY)

ax.text(.015, -.52, 'OPRM1 comes back in three of the four, and the searches started '
                    'from the condition,\nso the overlap could not be arranged by '
                    'choosing the drugs first.',
        fontsize=9.4, color=INK, va='center', linespacing=1.55)
ax.text(.015, -1.32, 'One gene out of 109 or 115 is weak on its own. Only the '
                    'respiratory row is used as a claim;\nthe other three are '
                    'reported as the repetition they are, and nothing more.',
        fontsize=8.6, color=ALERT, va='center', linespacing=1.5)
title(f, 'Searching backwards from the harm lands on the same genes',
      'The grey box holds how many genes CTD returns for that condition. Its '
      'width is not a quantity.',
      'Respiratory insufficiency has the smallest gene set, and the one gene in '
      'it that is ours is OPRM1.',
      path='CTD, searched backwards from MeSH D012131, D013375, D012640, D019966 | receipts: SOURCES.md R12',
      also='withdrawal and substance use are the conditions searched')
f.subplots_adjust(left=.015, right=.985, top=0.884, bottom=0.213)
save(f, 'r12_reverse')
