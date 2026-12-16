"""r55 - sheet one of two: how the resources were joined.

The split between this figure and r56 is not a matter of taste. Ghoniem,
Fekete and Castagliola ran a controlled experiment comparing node-link
diagrams with adjacency matrices and found node-link better on SMALL networks
and matrices better on LARGE ones. Our material is two sizes at once: the
joining is small - 11 resources, 7 handoffs - and the coverage is large - 33
resources against 4 questions. r54 put both on one sheet and the small thing
drowned, which is what the figure's reader said before this one was drawn.

So the joining is drawn here as a node-link figure, with as little furniture
as it can carry: no status borders, no question marks, no colour key to learn.
Four chains, read left to right. The thing that travels is printed on the
arrow, because that is the whole claim.

Everything the figure drops - what was read from each resource, which question
it served, whether it was quoted - is on sheet two, r56, which is a matrix.
"""
import csv, os, textwrap
from style2 import (canvas, getthis, save, box, arrow,
                    BUP, FENT, INK, GREY, FAINT, PALE, WIDTH)

HERE = os.path.dirname(os.path.abspath(__file__))
for c in ['../../github_submission_01/reproduce/data/source_map/',
          '../../data/source_map/',
          '../../../github_submission_01/reproduce/data/source_map/']:
    if os.path.isfile(os.path.join(HERE, c, 'sources.csv')):
        BASE = os.path.join(HERE, c); break
else:
    raise SystemExit('sources.csv not found')
N_SRC = sum(1 for _ in csv.DictReader(open(BASE + 'sources.csv', encoding='utf-8')))
EDG = [e for e in csv.DictReader(open(BASE + 'edges.csv', encoding='utf-8'))
       if e['from_db'] != e['to_db']]
LINKED = len({e['from_db'] for e in EDG} | {e['to_db'] for e in EDG})

H = 6.40
f, a = canvas(H)

a.text(.12, H - .36, 'Sheet 1 of 2 \u2014 where one resource\u2019s answer\n'
       'became the next resource\u2019s question', fontsize=11.4, color=INK,
       weight='bold', va='center', linespacing=1.5)
a.text(.12, H - 1.02,
       f'{len(EDG)} such handoffs exist, joining {LINKED} of the {N_SRC} resources. '
       f'Each is drawn only because the receipts\nshow that identifier inside the request URL. The other {N_SRC-LINKED} resources were opened by typing\na name, so nothing could flow into them; they are on sheet 2.',
       fontsize=8.0, color=GREY, va='center', linespacing=1.75)

XK, WK = .12, 1.30
XA, WA = 1.92, 1.30
XB, WB = 4.30, 1.58
BH = .40

CHAINS = [
    dict(y=3.74, c=BUP, key='gene symbol', mid='UniProt',
         idl='accession P35372\nand three more',
         outs=['BindingDB', 'RCSB PDB', 'Reactome']),
    dict(y=2.26, c=INK, key='drug name', mid='ClinPGx',
         idl='six rsIDs',
         outs=['Ensembl VEP', 'NCBI dbSNP']),
    dict(y=1.32, c=FENT, key='drug name', mid='KEGG',
         idl='ATC code N07BC01',
         outs=['WHO ATC']),
    dict(y=.62, c=GREY, key='gene symbol', mid='GTEx',
         idl='ENSG00000112038',
         outs=['PsychENCODE']),
]

for ch in CHAINS:
    y, c, outs = ch['y'], ch['c'], ch['outs']
    span = (len(outs) - 1) * .46
    ytop = y + span / 2
    box(a, XK, y - BH / 2, WK, BH, ch['key'], c=FAINT, fill='white', fs=8.4)
    box(a, XA, y - BH / 2, WA, BH, ch['mid'], c=c, fill=PALE, fs=10.4, weight='bold')
    arrow(a, XK + WK + .04, y, XA - .04, y, c=FAINT)
    for i, o in enumerate(outs):
        yo = ytop - i * .46
        box(a, XB, yo - BH / 2, WB, BH, o, c=c, fill='white', fs=9.4)
        arrow(a, XA + WA + .04, y, XB - .04, yo, c=c)
    a.text((XA + WA + XB) / 2, y + span / 2 + .24, ch['idl'], ha='center',
           va='center', fontsize=7.3, color=c, weight='bold', linespacing=1.45)

a.text(XK + WK / 2, 4.80, 'what we typed', ha='center', fontsize=7.4,
       color=GREY, style='italic')
a.text(XA + WA / 2, 4.80, 'what answered with an identifier', ha='center',
       fontsize=7.4, color=GREY, style='italic')
a.text(XB + WB / 2, 4.80, 'what that identifier opened', ha='center',
       fontsize=7.4, color=GREY, style='italic')

a.text(6.00, 3.74, 'one accession,\nthree kinds of record',
       ha='left', va='center', fontsize=7.0, color=GREY, linespacing=1.6)
a.text(6.00, 2.26, 'the variants were\nnamed by ClinPGx,\nnot chosen by us',
       ha='left', va='center', fontsize=7.0, color=GREY, linespacing=1.6)

getthis(f, 'data/source_map/edges.csv — each row names the receipt that sent the '
           'identifier and the file it was read from')
save(f, 'r55_join_map')
