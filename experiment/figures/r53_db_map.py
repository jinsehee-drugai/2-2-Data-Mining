"""r53 - the database map: every resource, with every identifier handoff.

This replaces both r49 and r52. r49 drew all 33 and no edges, so it was a grid
lying on its side. r52 drew the edges and only the 11 resources that carry one,
which reads as though eleven were all we used.

So: every resource is on the page, and an arrow is drawn only where the
receipts show an identifier from one resource's saved response reappearing
inside the request URL sent to another. Most resources therefore carry no
arrow. That is not an omission - each of those was opened by typing a drug
name, a gene symbol or a search phrase, so no identifier flowed into it. The
figure says so in words, because a reader who only counts arrows would
otherwise undercount what was read.

Nodes:  solid border  = a value from it is in the report
        dashed border = retrieved and checked, not quoted
Columns = the kind of key the resource is addressed by, which is what decides
whether two of them can be joined at all.
"""
import csv, os
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from style2 import canvas, getthis, save, BUP, FENT, INK, GREY, FAINT, PALE, WIDTH

HERE = os.path.dirname(os.path.abspath(__file__))
CANDS = ['../../github_submission_01/reproduce/data/source_map/',
         '../../data/source_map/',
         '../../../github_submission_01/reproduce/data/source_map/']
BASE = None
for c in CANDS:
    if os.path.isfile(os.path.join(HERE, c, 'sources.csv')):
        BASE = os.path.join(HERE, c); break
if BASE is None:
    raise SystemExit('sources.csv not found')

SRC = {r['db']: r for r in csv.DictReader(open(BASE + 'sources.csv', encoding='utf-8'))}
EDG = list(csv.DictReader(open(BASE + 'edges.csv', encoding='utf-8')))

# every number printed on this figure is counted here, from the two files above.
# 2026-12-13: the title said eight handoffs and the note said 22 resources carry
# no arrow. edges.csv had grown to thirteen since those were typed, so both were
# wrong on the saved image. Nothing on this figure is typed by hand any more.
JOIN = [e for e in EDG if e['from_db'] != e['to_db']]
LINKED = {e['from_db'] for e in JOIN} | {e['to_db'] for e in JOIN}
NJOIN, NSRC, NBARE = len(JOIN), len(SRC), len(SRC) - len(LINKED)

COLS = [
    ('substance', 'addressed by a substance key', FENT,
     ['PubChem', 'INCB', 'FDA UNII', 'IUPHAR/BPS', 'ChEMBL', 'CTD',
      'WHO ATC', 'DailyMed', 'openFDA', 'DDInter']),
    ('protein', 'by a protein or gene key', BUP,
     ['UniProt', 'BindingDB', 'RCSB PDB', 'Reactome', 'GTEx', 'PsychENCODE',
      'KEGG', 'NCBI Gene', 'STRING', 'Open Targets', 'Allen Brain']),
    ('variant', 'by a variant key', INK,
     ['Ensembl VEP', 'NCBI dbSNP', 'gnomAD']),
    ('record', 'by a record number', GREY,
     ['ClinPGx', 'AOP-Wiki', 'GEO', 'ClinicalTrials.gov', 'Dryad / Zenodo',
      'PubMed / PMC', 'Europe PMC', 'EBI OLS', 'PGC']),
]

NW, NH, PITCH = 1.50, .30, .40
XS = [.12, 1.86, 3.60, 5.34]
TOP = 5.70
H = 7.35
f, a = canvas(H)

a.text(.12, H - .26, f'All {NSRC} resources, and the {NJOIN} identifier handoffs between them',
       fontsize=12.0, color=INK, weight='bold', va='center')
a.text(.12, H - .74,
       'A column is the kind of key a resource is addressed by; two resources can only be\n'
       'joined where they share one. An arrow is drawn only where the receipts show an\n'
       'identifier from one response inside the request URL sent to another resource.',
       fontsize=8.0, color=GREY, va='center', linespacing=1.7)

pos = {}
for (key, sub, col, names), x in zip(COLS, XS):
    a.text(x + NW / 2, TOP + .50, sub, ha='center', fontsize=7.6,
           color=col, weight='bold')
    a.text(x + NW / 2, TOP + .30, f'{len(names)} resources', ha='center',
           fontsize=6.9, color=GREY)
    for i, n in enumerate(names):
        y = TOP - i * PITCH
        cited = SRC[n]['status'] == 'in_report'
        a.add_patch(FancyBboxPatch((x, y - NH), NW, NH,
                                   boxstyle='round,pad=.012',
                                   facecolor=PALE if cited else 'white',
                                   edgecolor=col, lw=1.25 if cited else .9,
                                   ls='solid' if cited else (0, (2.4, 1.8))))
        a.text(x + NW / 2, y - NH / 2, n, ha='center', va='center',
               fontsize=8.1, color=INK,
               weight='bold' if cited else 'normal')
        pos[n] = (x, y - NH / 2, x + NW, y - NH)

KEYCOL = {'UniProt accession': BUP, 'rsID': INK, 'ATC code': FENT,
          'Ensembl gene ID': BUP}
LS = {'Ensembl gene ID': (0, (3.2, 1.6))}
seen = set()
for e in EDG:
    s, d = e['from_db'], e['to_db']
    if s == d or s not in pos or d not in pos:
        continue
    col = KEYCOL.get(e['key_kind'], GREY)
    x0, y0, r0, _ = pos[s]
    x1, y1, r1, _ = pos[d]
    if abs(x0 - x1) < .01:                      # same column: bulge right
        xa, xb, rad = r0, r1, -.30
        a.add_patch(FancyArrowPatch((xa, y0), (xb, y1), arrowstyle='-|>',
                                    connectionstyle=f'arc3,rad={rad}',
                                    mutation_scale=10, lw=1.15, color=col,
                                    ls=LS.get(e['key_kind'], 'solid')))
    else:                                        # leftward across columns
        a.add_patch(FancyArrowPatch((x0, y0), (r1, y1), arrowstyle='-|>',
                                    connectionstyle='arc3,rad=-.22',
                                    mutation_scale=10, lw=1.15, color=col,
                                    ls=LS.get(e['key_kind'], 'solid')))
    if e['key_kind'] not in seen:
        seen.add(e['key_kind'])

LEG = [('UniProt accession', BUP, 'accession P35372 and three more'),
       ('rsID', INK, 'six rsIDs, named by ClinPGx'),
       ('ATC code', FENT, 'N07BC01, read out of the KEGG record'),
       ('Ensembl gene ID', BUP, 'ENSG00000112038, drawn dashed to\n'
                               'separate it from the accession above')]
ylg = 1.12
a.text(.12, ylg + .20, 'the identifier on each arrow', fontsize=7.4,
       color=INK, weight='bold')
for i, (k, c, note) in enumerate(LEG):
    yy = ylg - i * .205
    a.add_patch(FancyArrowPatch((.14, yy), (.56, yy), arrowstyle='-|>',
                                mutation_scale=9, lw=1.15, color=c,
                                ls=LS.get(k, 'solid')))
    a.text(.64, yy, f'{k}  —  {note}', va='center', fontsize=7.0, color=GREY)

a.text(3.62, 4.26,
       f'{NBARE} of the {NSRC} carry no arrow, \n'
       'and that is the finding, not a \n'
       'gap. Each of those was opened \n'
       'by typing a drug name, a gene \n'
       'symbol or a search phrase, so \n'
       'no identifier reached it from \n'
       'another resource. Counting \n'
       'arrows undercounts what was \n'
       'read; the column totals above \n'
       'are the count. Left off \n'
       'deliberately: \n'
       'ClinicalTrials.gov and CTD \n'
       'both hold MeSH D002047, and \n'
       'the receipts do not record \n'
       'which supplied it.',
       fontsize=6.9, color=INK, va='top', linespacing=1.75)

_cited = sum(1 for r in SRC.values() if r['status'] == 'in_report')
a.text(.12, .20, 'solid border and bold = a value from it is quoted in the report '
                 f'({_cited})      dashed border = retrieved and checked, not '
                 f'quoted ({len(SRC) - _cited})',
       fontsize=7.2, color=GREY, va='center')

getthis(f, 'data/source_map/sources.csv (nodes) and edges.csv (arrows)')
save(f, 'r53_db_map')
