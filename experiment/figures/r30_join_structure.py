"""R30. How the two searches were joined. Form: converging flow.
The figure for the "how did you connect the databases" criterion. The shape is
the argument: two searches start at opposite ends and are made to meet, and the
harm-side search never saw the drug names.
Keys are listed once, below the arrows they belong to, rather than printed on
each arrow - on a 7-inch canvas that is the difference between legible and not.
2026-12-12, after auditing this figure the way the other 29 were audited:
two faults, both in the part the figure exists for.
(1) The left arrows were labelled "full InChIKey, then PubChem CID". That is
the key that fixes WHICH DRUG was queried, not the key the arrow carries - the
arrow carries a gene list, and the two lists meet on gene symbol. R31 and R32
both say so. Both labels now end at the same key, because that is exactly why
the two searches CAN meet.
(2) The largest box on the canvas held the least: "6 shared genes" and nothing
else, while the six names sat in an 8.4pt footnote. They are in the box now.
Source: 연결_종합_20261211.md 제1·2·3·8부; 배점2번_점검.md"""
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from style2 import getthis, canvas, save, BUP, FENT, INK, GREY, FAINT, ALERT, PALE, WIDTH

H = 6.7
f, a = canvas(H)
a.text(3.5, H - .24, 'Two searches that start at opposite ends and are made to meet',
       ha='center', fontsize=11.6, weight='bold', color=INK)

def card(x, y, w, h, t, c, fill=PALE, fs=8.6, lw=1.2):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=.012',
                               facecolor=fill, edgecolor=c, lw=lw))
    a.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs,
           color=INK, linespacing=1.4)

a.text(.90, H - .62, 'Starting from the drug', ha='center', fontsize=9.5,
       color=INK, weight='bold')
a.text(.90, H - .82, 'the harm was never named', ha='center', fontsize=7.8, color=GREY)
a.text(6.10, H - .62, 'Starting from the harm', ha='center', fontsize=9.5,
       color=INK, weight='bold')
a.text(6.10, H - .82, 'the drugs were never named', ha='center', fontsize=7.8, color=GREY)

CW = 1.68
card(.06, 4.52, CW, .52, 'Buprenorphine   13 genes', BUP)
card(.06, 3.86, CW, .52, 'Fentanyl   14 genes', FENT)
HARM = [('Respiratory insufficiency\n15 genes    D012131', 5.08, ALERT, 1.5),
        ('Substance withdrawal\n59 genes    D013375', 4.52, GREY, 1.2),
        ('Seizures\n109 genes    D012640', 3.96, GREY, 1.2),
        ('Substance-related\n115 genes    D019966', 3.40, GREY, 1.2)]
for t, y, c, lw in HARM:
    card(5.26, y, CW, .46, t, c, PALE, 7.8, lw)

card(2.42, 3.78, 2.16, 1.30,
     'Where they meet\n\nOPRM1   CYP3A4\nMAPK1   MAPK3\nIL2   IL4\n\n'
     'joined on gene symbol', INK, 'white', 8.8, 1.6)

def arr(x0, y0, x1, y1, c, ls='-'):
    a.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>',
                                mutation_scale=12, lw=1.5, color=c, ls=ls,
                                shrinkA=2, shrinkB=3))
arr(1.78, 4.78, 2.38, 4.70, BUP)
arr(1.78, 4.12, 2.38, 4.26, FENT)
for i, (_, y, _, _) in enumerate(HARM):
    arr(5.22, y + .23, 4.62, 4.78 - i * .22, GREY, '-' if i == 0 else (0, (3, 2)))

a.add_patch(FancyArrowPatch((3.50, 3.88), (3.50, 3.42), arrowstyle='-|>',
                            mutation_scale=12, lw=1.6, color=INK))
card(.90, 2.18, 5.20, 1.18,
     'OPRM1 passes all three\n\n'
     'binding   Ki 1.5 and 1.6\n'
     'harm   1 of the 15 respiratory genes\n'
     'individual difference   rs1799971', BUP, PALE, 8.8, 1.5)

a.plot([.06, 6.94], [1.96, 1.96], color=FAINT, lw=1)
a.text(.06, 1.76, 'What each arrow was joined with', fontsize=9, color=INK, weight='bold')
a.text(.20, 1.52, 'left arrows:  InChIKey fixes the drug, then gene symbol',
       fontsize=8.6, color=BUP)
a.text(.20, 1.30, 'right arrows:  MeSH condition ID, then gene symbol', fontsize=8.6, color=GREY)
a.text(4.34, 1.52, 'solid = identifier match', fontsize=8.4, color=INK)
a.text(4.34, 1.30, 'dashed = one gene in a large set',
       fontsize=8.4, color=GREY)

a.text(.06, 1.00, 'Between databases the chain runs on numbers, never on names:',
       fontsize=9, color=INK)
a.text(.20, .74, 'UniProt P35372   →   NCBI Gene 4988   →   KEGG hsa04080 and hsa05032',
       fontsize=9.5, color=BUP, weight='bold')
a.text(.06, .44, 'Both drugs bind the same receptor, and that receptor is one of the '
                 'fifteen respiratory genes.', fontsize=9, color=INK)
a.text(.06, .22, 'All six were placed in the sections that follow; IL4 was the '
                 'one dropped.', fontsize=8.4, color=GREY)
a.text(.06, .04, 'The harm-side queries ran from condition to gene without the drugs, '
                 'so the overlap was not arranged.', fontsize=8.4, color=GREY)
getthis(f, 'no single external key: this figure is about which key joins the two sides | receipts: SOURCES.md R30')
save(f, 'r30_join_structure')
