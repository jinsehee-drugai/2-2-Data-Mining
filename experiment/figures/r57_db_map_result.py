"""r57 - the database map, with every join and with what the joins produced.

Three faults in r55 are fixed here, all of them mine.

1 Missing joins. The extractor that found the edges read only files whose
  NAME contained RECEIPT, so records kept under other names were never opened.
  Re-reading every .json, .md and .txt under the data folders turned 568 URLs
  into 14,372 and 7 joins into 12. The ones that had been missing all start at
  PubChem, which is why this map had no root before and the teaching example
  did.

2 Only one kind of join was counted. A join can be made two ways and both are
  in our records: the identifier is put into the next request URL, or the same
  identifier is matched between two tables already downloaded. The second kind
  is how BindingDB and LINCS were reached at all. Solid and dashed here.

3 No result. Every node was a database, so the map ended on another database
  and never said what any of it showed. The lower band is what the joins
  produced, each line naming the resources it rests on and nothing else.

Two joins returned nothing and are drawn, not dropped: the buprenorphine
structure key matched no ChEMBL assay, and neither drug appears in LINCS
GSE92742. A map that only showed what worked would be a worse record.

Counts are read from the CSVs at draw time and asserted, so the figure cannot
drift from the files.
"""
import csv, os, textwrap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from style2 import canvas, getthis, save, BUP, FENT, INK, GREY, FAINT, PALE, WIDTH

HERE = os.path.dirname(os.path.abspath(__file__))
for c in ['../../github_submission_01/reproduce/data/source_map/',
          '../../data/source_map/',
          '../../../github_submission_01/reproduce/data/source_map/']:
    if os.path.isfile(os.path.join(HERE, c, 'sources.csv')):
        BASE = os.path.join(HERE, c); break
else:
    raise SystemExit('sources.csv not found')
SRC = {r['db']: r for r in csv.DictReader(open(BASE + 'sources.csv', encoding='utf-8'))}
EDG = list(csv.DictReader(open(BASE + 'edges.csv', encoding='utf-8')))
OUT = list(csv.DictReader(open(BASE + 'outcomes.csv', encoding='utf-8')))
N_SRC = len(SRC)
TOUCHED = sorted({e['from_db'] for e in EDG} | {e['to_db'] for e in EDG})
N_REQ = sum(1 for e in EDG if e['join_kind'] == 'request')
N_TAB = len(EDG) - N_REQ
assert N_SRC == 33 and len(EDG) == 13 and len(TOUCHED) == 15 and len(OUT) == 6

COL = {'substance': FENT, 'protein': BUP, 'variant': INK, 'record': GREY}
def col(db): return COL[SRC[db]['key_group']]

H = 10.75
f, a = canvas(H)

a.text(.10, H - .34, 'From what we typed, to what the databases answered,\n'
       'to what that let us say', fontsize=11.8, color=INK, weight='bold',
       va='center', linespacing=1.5)
a.text(.10, H - 1.12,
       f'{len(EDG)} joins between {len(TOUCHED)} of the {N_SRC} resources: {N_REQ} where an identifier was put into the next request,\n'
       f'{N_TAB} where the same identifier was matched between two downloaded tables. Two of the thirteen\n'
       f'returned nothing and are drawn anyway. The other {N_SRC-len(TOUCHED)} resources were opened by typing a name.',
       fontsize=8.0, color=GREY, va='center', linespacing=1.75)

# ---------------- layer 2 nodes, top to bottom ---------------------------
# WHO ATC used to sit alone in a fourth column because only KEGG reached it.
# PubChem reaches it too - its MeSH pharmacology record carries the same ATC
# codes - so it belongs with the other targets, and the KEGG arrow is simply a
# short one inside the column. A column holding one box was an artefact of the
# missing edge, not a fact about the data.
L2 = ['GEO', 'ChEMBL', 'BindingDB', 'RCSB PDB', 'Reactome',
      'KEGG', 'WHO ATC', 'Ensembl VEP', 'NCBI dbSNP', 'PsychENCODE']
TOP, PITCH, NH = 8.45, .44, .32
Y2 = {n: TOP - i * PITCH for i, n in enumerate(L2)}
Y1 = {'PubChem': (Y2['GEO'] + Y2['BindingDB']) / 2,
      'UniProt': (Y2['RCSB PDB'] + Y2['Reactome']) / 2,
      'NCBI Gene': (Y2['KEGG'] + Y2['WHO ATC']) / 2,
      'ClinPGx': (Y2['Ensembl VEP'] + Y2['NCBI dbSNP']) / 2,
      'GTEx': Y2['PsychENCODE']}
Y3 = {}

X0, W0 = .10, .86
X1, W1 = 1.22, 1.24
X2, W2 = 2.90, 1.44
pos = {}

def node(x, w, y, name, bold=True, fs=8.8):
    c = col(name)
    on = SRC[name]['status'] == 'in_report'
    a.add_patch(FancyBboxPatch((x, y - NH / 2), w, NH, boxstyle='round,pad=.012',
                               facecolor=PALE if on else 'white', edgecolor=c,
                               lw=1.2 if on else .9,
                               ls='solid' if on else (0, (2.4, 1.8))))
    a.text(x + w / 2, y, name, ha='center', va='center', fontsize=fs,
           color=INK, weight='bold' if on else 'normal')
    pos[name] = (x, y, x + w)

for n, y in Y1.items(): node(X1, W1, y, n)
for n in L2:            node(X2, W2, Y2[n], n)

# ---------------- what we typed -------------------------------------------
TYPED = [('drug name', FENT, Y2['GEO'] + .10, Y2['KEGG'] - .10,
          ['PubChem', 'ClinPGx', 'KEGG']),
         ('gene symbol', BUP, Y2['Ensembl VEP'] + .10, Y2['PsychENCODE'] - .10,
          ['UniProt', 'NCBI Gene', 'GTEx'])]
for label, c, ytop, ybot, targets in TYPED:
    a.add_patch(FancyBboxPatch((X0, ybot), W0, ytop - ybot,
                               boxstyle='round,pad=.012', facecolor='white',
                               edgecolor=FAINT, lw=1.0))
    a.text(X0 + W0 / 2, (ytop + ybot) / 2, label.replace(' ', '\n'), ha='center',
           va='center', fontsize=8.0, color=GREY, linespacing=1.5)
    for t in targets:
        x0, y0, r0 = pos[t]
        a.add_patch(FancyArrowPatch((X0 + W0 + .03, (ytop + ybot) / 2), (x0 - .03, y0),
                                    arrowstyle='-|>', connectionstyle='arc3,rad=-.12',
                                    mutation_scale=9, lw=1.0, color=FAINT))

# ---------------- the joins ------------------------------------------------
for e in EDG:
    s, d = e['from_db'], e['to_db']
    c = col(s)
    xs, ys, rs = pos[s]
    xd, yd, rd = pos[d]
    dashed = e['join_kind'] == 'table match'
    # Two nodes in the same column need the arrow routed round the OUTSIDE of
    # the column. Drawing it right-edge-to-left-edge sent it sweeping across
    # four other boxes, which read as a connection to all of them.
    same = abs(xs - xd) < .01
    if same:
        p0, p1, rad = (rs + .02, ys), (rd + .02, yd), -.42
    else:
        p0, p1, rad = (rs + .02, ys), (xd - .02, yd), -.14
    a.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>',
                                connectionstyle=f'arc3,rad={rad}',
                                mutation_scale=9, lw=1.15, color=c,
                                ls=(0, (2.6, 1.8)) if dashed else 'solid'))

# The colour of a key here is the colour of the arrow that carries it, which is
# the colour of the resource the identifier came OUT of - not of the identifier
# itself. Getting that wrong once made the list disagree with the drawing.
KEYS = [('UniProt accession', col('UniProt'), 'P35372 +3'),
        ('ChEMBL target ID', col('UniProt'), 'CHEMBL233 +3'),
        ('InChIKey', col('PubChem'), 'structure key'),
        ('PubChem CID', col('PubChem'), '3345, 644073'),
        ('rsID', col('ClinPGx'), 'six variants'),
        ('ATC code', col('KEGG'), 'N07BC01 +2'),
        ('Entrez Gene ID', col('NCBI Gene'), 'hsa:4988'),
        ('Ensembl gene ID', col('GTEx'), 'ENSG00000112038')]

a.text(X0 + W0 / 2, TOP + .40, 'typed', ha='center', fontsize=7.4, color=GREY, style='italic')
a.text(X1 + W1 / 2, TOP + .40, 'answered with an identifier', ha='center',
       fontsize=7.4, color=GREY, style='italic')
a.text(X2 + W2 / 2, TOP + .40, 'opened by that identifier', ha='center',
       fontsize=7.4, color=GREY, style='italic')

# ---------------- the keys, listed ----------------------------------------
KX = 6.00
a.text(KX, TOP + .40, 'the identifiers', fontsize=7.4, color=INK, weight='bold')
for i, (k, c, ex) in enumerate(KEYS):
    yy = TOP + .10 - i * .30
    a.text(KX, yy, k, fontsize=7.0, color=c, weight='bold', va='center')
    a.text(KX, yy - .13, ex, fontsize=6.4, color=GREY, va='center')
a.text(KX, TOP + .10 - len(KEYS) * .30 - .06,
       textwrap.fill('A solid arrow means the identifier was put into the next '
                     'request. A dashed one means it was matched between two '
                     'downloaded tables.', 17),
       fontsize=6.6, color=GREY, va='top', linespacing=1.75)

# ---------------- what the joins produced ---------------------------------
BY = Y2['PsychENCODE'] - .62
a.plot([.10, 6.90], [BY, BY], color=FAINT, lw=1.0)
a.text(.10, BY - .22, 'what these joins let us say', fontsize=9.4, color=INK,
       weight='bold', va='center')
cw, gap = 2.18, .18
for i, o in enumerate(OUT):
    cx = .10 + (i % 3) * (cw + gap)
    cy = BY - .52 - (i // 3) * 1.72
    a.text(cx, cy, textwrap.fill(o['outcome'], 34), fontsize=7.6, color=INK,
           weight='bold', va='top', linespacing=1.5)
    a.text(cx, cy - .38, textwrap.fill(o['detail'], 42), fontsize=6.5,
           color=GREY, va='top', linespacing=1.7)
    xx, yy = cx, cy - 1.42
    for t in o['from_dbs'].split(';'):
        w = .058 * len(t)
        if xx + w > cx + cw:
            xx, yy = cx, yy - .16
        a.text(xx, yy, t, fontsize=6.2, color=col(t), weight='bold')
        xx += w + .12

getthis(f, 'data/source_map/ — edges.csv (13 joins, each with its evidence file), '
           'outcomes.csv (the six lines below), sources.csv')
save(f, 'r57_db_map_result')
