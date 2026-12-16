"""R11 replaces G11. Same numbers, different form.
The claim is "we tested 361 pathways and not one survived correction".
A bar chart of four named pathways cannot show that, because the 357 that are
not drawn are the whole point. A unit field draws every tested pathway as one
square, so the reader sees the size of the search and the emptiness of the result.
Nothing here is simulated: each square is one counted pathway. Position inside
the field carries no quantity - only the counts are real.
Source: oud_gene_lookup_20261210/RESULT_PATHWAY.md"""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from style2 import getthis, save, BUP, INK, GREY, FAINT, ALERT, WIDTH

TOTAL, LOOSE, PASSED, EXPECTED = 361, 25, 0, 18
COLS, S, G = 38, .148, .035

f, ax = plt.subplots(figsize=(WIDTH, 4.64))
rows = (TOTAL + COLS - 1) // COLS
for i in range(TOTAL):
    r, c = divmod(i, COLS)
    ax.add_patch(Rectangle((c * (S + G), (rows - 1 - r) * (S + G)), S, S,
                           facecolor=BUP if i < LOOSE else FAINT, lw=0))
W = COLS * (S + G) - G
H = rows * (S + G) - G
ax.set_xlim(-.06, W + .06); ax.set_ylim(-1.52, H + .78)
ax.axis('off')

ax.text(0, H + .60, f'{TOTAL} pathways tested', fontsize=11, weight='bold', color=INK)
ax.add_patch(Rectangle((0, H + .20), S, S, facecolor=BUP, lw=0))
ax.text(S + .09, H + .27, f'{LOOSE} reached p < 0.05 before correction '
                          f'— about {EXPECTED} are expected by chance alone',
        fontsize=9, color=INK)

ax.plot([0, W], [-.42, -.42], color=FAINT, lw=1)
ax.text(0, -.80, f'{PASSED}', fontsize=30, weight='bold', color=ALERT, va='center')
ax.text(.52, -.72, 'survived correction for multiple testing', fontsize=10.5,
        color=INK, va='center')
ax.text(.52, -1.05, 'every pathway came back at FDR 1.000, in both brain regions',
        fontsize=9, color=GREY, va='center')
ax.text(0, -1.40, 'Membership of 5 or more genes was required, which is why 361 of '
                  '373 KEGG pathways were testable.',
        fontsize=8.5, color=GREY, va='center')

f.suptitle('A negative result, drawn at the size of the search',
           fontsize=12, weight='bold', color=INK, y=.975)
f.subplots_adjust(left=.025, right=.975, top=0.907, bottom=0.101)
getthis(f, 'GEO GSE174409 tested against KEGG hsa05032 and hsa04080 | receipts: SOURCES.md R11',
         also='the tissue tested is addicted brain')
save(f, 'r11_pathway_field')
