"""R13. What the fifteen respiratory-insufficiency genes actually are.
Form: unit squares grouped by kind. Fifteen is small enough to draw every one,
and drawing them shows that only two are opioid genes - which a percentage would
have hidden. Source: 연결_종합_20261211.md 제5부; denominator_20261211/UNIPROT_RECEIPTS.json"""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from style2 import getthis, save, title, BUP, INK, GREY, FAINT, WIDTH

GROUPS = [('Opioid receptor or peptide', ['OPRM1', 'PDYN'], BUP),
          ('Neural and developmental', ['MAPT', 'MECP2', 'TBCD', 'TRH'], FAINT),
          ('Structural and ciliary', ['FBLN5', 'IFT80', 'LZTFL1'], FAINT),
          ('Channel, metabolic, blood',
           ['CACNA1S', 'IGF1R', 'MGME1', 'PLAT', 'SLC23A1', 'ABO'], FAINT)]

f, ax = plt.subplots(figsize=(WIDTH, 5.04))
ax.set_xlim(0, 7); ax.set_ylim(-.95, 4.3); ax.axis('off')
y = 3.42
for head, genes, c in GROUPS:
    ax.text(.08, y + .30, f'{head}   ({len(genes)})', fontsize=9.5, color=INK)
    for i, g in enumerate(genes):
        x = .08 + i * 1.11
        ax.add_patch(Rectangle((x, y - .30), 1.00, .46, facecolor=c,
                               edgecolor='none'))
        ax.text(x + .50, y - .07, g, ha='center', va='center', fontsize=8.6,
                color='white' if c is BUP else INK, weight='bold' if c is BUP else 'normal')
    y -= .88
ax.text(.08, .10, 'Only two of the fifteen are opioid genes, and only OPRM1 is '
                  'one of our six.', fontsize=9.5, color=INK)
ax.text(.08, -.22, 'PDYN was never touched by either drug in the forward search. '
                  'The OPRM1 link to breathing\nrests on a single paper, which is '
                  'named every time it is used.',
        fontsize=8.8, color=GREY, va='top', linespacing=1.5)
f.suptitle('The denominator is fifteen genes, and most of them are not opioid genes',
           fontsize=11.5, weight='bold', color=INK, y=.975)
f.subplots_adjust(left=.015, right=.985, top=0.907, bottom=0.086)
getthis(f, 'UniProt P35372, then its curated disease links | receipts: SOURCES.md R13')
save(f, 'r13_denominator')
