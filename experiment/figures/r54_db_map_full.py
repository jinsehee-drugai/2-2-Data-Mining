"""r54 - the database map carrying everything the map has to carry.

r53 showed only the names, so it answered "which resources" and nothing else.
This one adds, inside each node, the thing that was actually read out of that
resource, and four marks saying which of the four questions it was read for.

Six things the map has to say, and where each is said:

  1 which resources  - every one of the 33 is a node; none is left out, and the
                       12 that produced nothing quotable are drawn dashed
                       rather than dropped, because dropping them would hide
                       twelve honest lookups
  2 how many         - the count is printed per column and summed in the
                       header; both come from counting sources.csv, not from
                       memory. protein 11, substance 10, record 9, variant 3
  3 what was read    - the second line of every node, from source_items.csv,
                       which carries the endpoint or the saved file as evidence
  4 for which question - four marks under the name, always in the same order:
                       identity, interaction, psychiatric, differences between
                       people. Filled means the resource was read for it.
                       Fifteen resources carry two marks; eighteen carry one
  5 how they join    - an arrow, drawn only where the receipts show an
                       identifier from one resource's saved response inside the
                       request URL sent to another. Seven such arrows exist
  6 the ones that do not join - they stay on this same sheet. Twenty-two
                       resources carry no arrow, and that is a finding about
                       our keys, not a reason for a second page: splitting them
                       off would read as though they had not been used

The counts in the header are recomputed from the two CSVs each time this runs,
so the figure cannot drift away from the files the way a typed number would.
"""
import csv, os, textwrap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle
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
ITEM = {r['db']: r['looked_at'] for r in csv.DictReader(open(BASE + 'source_items.csv', encoding='utf-8'))}
EDG = [e for e in csv.DictReader(open(BASE + 'edges.csv', encoding='utf-8'))
       if e['from_db'] != e['to_db']]

AXES = ['identity', 'interaction', 'psychiatric', 'individual']
COLS = [
    ('addressed by a substance key', FENT,
     ['PubChem', 'INCB', 'FDA UNII', 'IUPHAR/BPS', 'ChEMBL', 'CTD',
      'WHO ATC', 'DailyMed', 'openFDA', 'DDInter']),
    ('by a protein or gene key', BUP,
     ['UniProt', 'BindingDB', 'RCSB PDB', 'Reactome', 'GTEx', 'PsychENCODE',
      'KEGG', 'NCBI Gene', 'STRING', 'Open Targets', 'Allen Brain']),
    ('by a variant key', INK,
     ['Ensembl VEP', 'NCBI dbSNP', 'gnomAD']),
    ('by a record number', GREY,
     ['ClinPGx', 'AOP-Wiki', 'GEO', 'ClinicalTrials.gov', 'Dryad / Zenodo',
      'PubMed / PMC', 'Europe PMC', 'EBI OLS', 'PGC']),
]

assert sum(len(c[2]) for c in COLS) == len(SRC) == 33
cited = sum(1 for r in SRC.values() if r['status'] == 'in_report')
axis_n = {a: sum(1 for r in SRC.values() if a in r['axes'].split(';')) for a in AXES}
two = sum(1 for r in SRC.values() if len(r['axes'].split(';')) == 2)
linked = len({e['from_db'] for e in EDG} | {e['to_db'] for e in EDG})

NW, NH, PITCH = 1.52, .60, .715
XS = [.10, 1.86, 3.62, 5.38]
H = 10.80
TOP = H - 2.10
f, a = canvas(H)

a.text(.10, H - .26, 'The 33 resources: what was read from each,\n'
       'what it was read for, and where one identifier opened the next',
       fontsize=11.6, color=INK, weight='bold', va='top', linespacing=1.5)
a.text(.10, H - .86,
       f'{len(SRC)} resources, {cited} of them quoted in the report and '
       f'{len(SRC)-cited} retrieved and checked only.\n'
       f'Columns are the kind of key a resource is addressed by, which is what decides '
       f'whether two of them\ncan be joined at all, and the column colour is carried '
       f'by every node in it. {linked} resources are joined by {len(EDG)} handoffs.',
       fontsize=8.0, color=GREY, va='top', linespacing=1.75)

pos = {}
for (sub, col, names), x in zip(COLS, XS):
    a.text(x + NW / 2, TOP + .30, sub, ha='center', fontsize=7.5,
           color=col, weight='bold')
    a.text(x + NW / 2, TOP + .13, f'{len(names)} resources', ha='center',
           fontsize=6.8, color=GREY)
    for i, n in enumerate(names):
        y = TOP - i * PITCH
        r = SRC[n]
        on = r['status'] == 'in_report'
        a.add_patch(FancyBboxPatch((x, y - NH), NW, NH, boxstyle='round,pad=.012',
                                   facecolor=PALE if on else 'white',
                                   edgecolor=col, lw=1.25 if on else .9,
                                   ls='solid' if on else (0, (2.4, 1.8))))
        a.text(x + NW / 2, y - .135, n, ha='center', va='center',
               fontsize=7.9, color=INK, weight='bold' if on else 'normal')
        a.text(x + NW / 2, y - .345, textwrap.fill(ITEM[n], 30),
               ha='center', va='center', fontsize=5.7, color=GREY,
               linespacing=1.4)
        mine = r['axes'].split(';')
        for k, ax_name in enumerate(AXES):
            cx = x + NW / 2 + (k - 1.5) * .115
            a.add_patch(Circle((cx, y - NH + .095), .0345,
                               facecolor=col if ax_name in mine else 'white',
                               edgecolor=col, lw=.8))
        pos[n] = (x, y - NH / 2, x + NW)

LS = {}
# Four arrows, four colours, no second line style: the dashed arrow used to
# carry no meaning at all - it existed only because the accession arrow and
# the gene-id arrow were both blue - and a reader had to be told that, which
# is exactly the kind of mark a figure should not have. Grey is free among the
# arrows because no arrow carries a record key.
KEYCOL = {'UniProt accession': BUP, 'rsID': INK, 'ATC code': FENT,
          'Ensembl gene ID': GREY}
for e in EDG:
    s, d = e['from_db'], e['to_db']
    col = KEYCOL.get(e['key_kind'], GREY)
    x0, y0, r0 = pos[s]
    x1, y1, r1 = pos[d]
    same = abs(x0 - x1) < .01
    p0 = (r0, y0) if same else (x0, y0)
    p1 = (r1, y1) if same else (r1, y1)
    a.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>',
                                connectionstyle=f'arc3,rad={-.26 if same else -.20}',
                                mutation_scale=10, lw=1.15, color=col,
                                ls=LS.get(e['key_kind'], 'solid')))

# ---- the four marks, explained -------------------------------------------
LX = 3.62
LY = 6.62
a.text(LX, LY, 'the four marks,\nalways in this order', fontsize=7.4,
       color=INK, weight='bold', va='top', linespacing=1.5)
for k, (ax_name, label) in enumerate(zip(AXES, [
        'identity of the two drugs', 'their interaction',
        'psychiatric link', 'differences between people'])):
    yy = LY - .50 - k * .40
    cx = LX + .07
    a.add_patch(Circle((cx, yy), .0345, facecolor=INK, edgecolor=INK, lw=.8))
    a.text(cx + .14, yy, textwrap.fill(f'{k+1}  {label} \u2014 {axis_n[ax_name]} resources', 24),
           va='center', fontsize=6.7, color=GREY, linespacing=1.5)
a.text(LX, LY - 2.14,
       textwrap.fill(f'A filled mark means the resource was read for that question, '
                     f'an empty one that it was not. {two} of the 33 carry two marks; '
                     f'the other {33-two} carry one.', 26),
       fontsize=6.7, color=GREY, va='top', linespacing=1.75)

# ---- the arrows, explained ------------------------------------------------
AY = 3.26
a.text(LX, AY, 'the arrows', fontsize=7.4, color=INK, weight='bold')
LEG = [('UniProt accession', BUP, 'P35372 and three more, to BindingDB, RCSB PDB, Reactome'),
       ('rsID', INK, 'six named by ClinPGx, to Ensembl VEP and dbSNP'),
       ('ATC code', FENT, 'N07BC01, from the KEGG drug record'),
       ('Ensembl gene ID', GREY, 'GTEx to PsychENCODE')]
for k, (kind, c, note) in enumerate(LEG):
    yy = AY - .46 - k * .64
    a.add_patch(FancyArrowPatch((LX + .02, yy), (LX + .40, yy), arrowstyle='-|>',
                                mutation_scale=9, lw=1.15, color=c,
                                ls=LS.get(kind, 'solid')))
    a.text(LX + .50, yy, kind + '\n' + textwrap.fill(note, 23), va='center',
           fontsize=6.5, color=GREY, linespacing=1.6)

a.text(5.44, 2.34,
       textwrap.fill(
           f'{33-linked} of the 33 carry no arrow, and they stay on this sheet. '
           f'Each was opened by typing a name or a search phrase, so no identifier '
           f'could reach it from elsewhere. Counting arrows would undercount what '
           f'was read; the column totals are the count.', 28),
       fontsize=6.6, color=INK, va='top', linespacing=1.8)
a.text(.10, .30, f'solid border and bold = quoted in the report ({cited})'
                 f'      dashed = checked, not quoted ({len(SRC)-cited})',
       fontsize=7.2, color=GREY, va='center')
a.text(5.24, .40,
       textwrap.fill('Two joins are left off on purpose: ClinicalTrials.gov and CTD '
                     'both hold MeSH D002047, and nothing records which supplied it.', 34),
       fontsize=6.5, color=GREY, va='center', linespacing=1.7)

getthis(f, 'data/source_map/ — sources.csv (nodes, marks), source_items.csv '
           '(what was read), edges.csv (arrows)')
save(f, 'r54_db_map_full')
