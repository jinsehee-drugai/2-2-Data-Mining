"""r58 - the database map, ending where the teaching example ends: in results.

r57 had three faults and all three were mine.

1 The map stopped at a database. The teaching example stops at a finding - key
  events, per-variant response, the registered trial's endpoints - and that is
  the honest place to stop, because a database is not a result. Here the right
  column is findings, and an arrow into one means that resource is what the
  finding rests on.

2 Moving WHO ATC out of its own column left a wide empty strip. Taking a box
  out of a column is only half the job; the figure has to be laid out again
  around what is left, or the hole just says something used to be there.

3 Four resources that carry a finding - CTD, Open Targets, gnomAD and
  ClinicalTrials.gov - were not on the map at all, because nothing joins TO
  them. They are on it now. A resource reached by typing something is still a
  resource the finding depends on, and leaving it off made the evidence look
  thinner than it is.

Two joins returned nothing and are drawn, not dropped.

2026-12-15 The NCT number used to be a dashed arrow out of the gene-symbol box
with the note "no file records where it came from". Two faults. The arrow left
a box of gene symbols, which an NCT number is not; and the origin is not
missing - the registry page names the two papers that report the trial (Moss
2022, PMID 35085249, as RESULT; Olofsen 2022, PMID 35316224, as BACKGROUND;
data/individual/raw/ctgov_NCT03747341.json, referencesModule). The number is now
typed in like a drug name or a gene symbol: its own box, a plain arrow. It is
not a join between two resources, so the join count stays 13.

Every count is read from the CSVs at draw time and asserted.
"""
import csv, os, textwrap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from style2 import (canvas, getthis, save, BUP, FENT, INK, GREY, FAINT, PALE,
                    VIOLET, WIDTH)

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
OUT = {r['id']: r for r in csv.DictReader(open(BASE + 'outcomes.csv', encoding='utf-8'))}
N_REQ = sum(1 for e in EDG if e['join_kind'] == 'request')
N_TAB = len(EDG) - N_REQ

# 2026-12-13: the joins that came back empty used to be the word "two", typed
# into two sentences. It was right, but r53 went stale exactly this way, so it
# is counted now. The 'did_not_join' row of outcomes.csv names the resources
# that finding rests on; the empty joins are the edges whose two ends are both
# in that set.
_WORD = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six',
         7: 'Seven', 8: 'Eight', 9: 'Nine', 10: 'Ten'}
_DNJ = set(OUT['did_not_join']['from_dbs'].split(';'))
EMPTY = [e for e in EDG if e['from_db'] in _DNJ and e['to_db'] in _DNJ]
N_EMPTY = len(EMPTY)
COL = {'substance': FENT, 'protein': BUP, 'variant': VIOLET, 'record': GREY}
def col(db): return COL[SRC[db]['key_group']]

# ---- the three bands, left to right --------------------------------------
L1 = ['PubChem', 'UniProt', 'NCBI Gene', 'ClinPGx', 'GTEx']
L2 = ['GEO', 'ChEMBL', 'BindingDB', 'RCSB PDB', 'Reactome', 'KEGG', 'WHO ATC',
      'CTD', 'Open Targets', 'Ensembl VEP', 'NCBI dbSNP', 'gnomAD',
      'PsychENCODE', 'ClinicalTrials.gov']
RES = ['did_not_join', 'same_receptor', 'shared_node', 'psychiatric',
       'between_people', 'who_measured']
SHORT = {'did_not_join': f'{_WORD.get(N_EMPTY, N_EMPTY)} joins were tried '
                         f'and came back empty',
         'same_receptor': 'Both drugs are measured at the same receptor',
         'shared_node': 'One gene carries both drugs and the endpoint',
         'psychiatric': 'That same gene is already a psychiatric gene',
         'between_people': 'The variants to look at were named by a curator',
         'who_measured': 'We know who the breathing was measured on'}
assert set(RES) == set(OUT) and 0 < N_EMPTY < len(EDG)
assert set(L1) | set(L2) <= set(SRC)
ON_MAP = sorted(set(L1) | set(L2))
assert {e['from_db'] for e in EDG} | {e['to_db'] for e in EDG} <= set(ON_MAP)
# A finding can rest on a resource in either band - PubChem is in the first
# band and two findings rest on it - so an arrow into a finding may start on
# the left. It may not start outside the map.
for r in RES:
    for d in OUT[r]['from_dbs'].split(';'):
        assert d in ON_MAP, (r, d)

PITCH, NH = .355, .285
TOP = 8.3
Y2 = {n: TOP - i * PITCH for i, n in enumerate(L2)}
Y1 = {'PubChem':   (Y2['GEO'] + Y2['ChEMBL']) / 2,
      'UniProt':   (Y2['RCSB PDB'] + Y2['Reactome']) / 2,
      'NCBI Gene': Y2['KEGG'] + .10,
      'ClinPGx':   (Y2['Ensembl VEP'] + Y2['NCBI dbSNP']) / 2,
      'GTEx':      Y2['PsychENCODE']}
# a finding sits level with the middle of the resources it rests on
YALL = dict(Y2); YALL.update(Y1)
YR = {r: sum(YALL[d] for d in OUT[r]['from_dbs'].split(';'))
         / len(OUT[r]['from_dbs'].split(';')) for r in RES}
# Each finding now carries its own numbers, so the boxes are tall and need
# more room between them. They used to be one-line claims with the numbers
# repeated in a band underneath - the same six findings written twice, which
# made the reader check whether the two lists said the same thing.
YR[RES[0]] = min(YR[RES[0]], TOP - .40)   # keep box 1 clear of the heading
for a_, b_ in zip(RES, RES[1:]):
    if YR[a_] - YR[b_] < 1.36: YR[b_] = YR[a_] - 1.36

X0, W0 = .10, .70
X1, W1 = .96, 1.14
X2, W2 = 2.32, 1.34
X3, W3 = 4.00, 2.90
H = 10.60
f, a = canvas(H)
pos = {}

def node(x, w, y, name):
    c = col(name)
    on = SRC[name]['status'] == 'in_report'
    a.add_patch(FancyBboxPatch((x, y - NH / 2), w, NH, boxstyle='round,pad=.010',
                               facecolor=PALE if on else 'white', edgecolor=c,
                               lw=1.15 if on else .9,
                               ls='solid' if on else (0, (2.4, 1.8))))
    a.text(x + w / 2, y, name, ha='center', va='center', fontsize=8.0,
           color=INK, weight='bold' if on else 'normal')
    pos[name] = (x, y, x + w)

for n in L1: node(X1, W1, Y1[n], n)
for n in L2: node(X2, W2, Y2[n], n)

a.text(.10, H - .36, 'Sheet 2 of 2 \u2014 from what we typed, through the databases,\n'
       'to what we can actually say', fontsize=11.8, color=INK, weight='bold',
       va='center', linespacing=1.5)
a.text(.10, H - 1.06,
       f'{len(EDG)} joins between {len({e["from_db"] for e in EDG} | {e["to_db"] for e in EDG})} '
       f'of the {len(SRC)} resources, and the {len(RES)} findings they hold up. A resource is on this\n'
       f'map only if it joins to another one or carries a finding, which is '
       f'{len(ON_MAP)} of them;\nsheet 1 lists all {len(SRC)} and what was read from each. '
       f'{N_EMPTY} of the {len(EDG)} joins came back empty and are drawn anyway.',
       fontsize=8.0, color=GREY, va='center', linespacing=1.75)

for x, w, t in [(X0, W0, 'we typed'), (X1, W1, 'answered with\nan identifier'),
                (X2, W2, 'where the work\nwas done'), (X3, W3, 'what we can say')]:
    a.text(x + w / 2, TOP + .46, t, ha='center', va='center', fontsize=7.4,
           color=GREY, style='italic', linespacing=1.5)

# ---- what we typed --------------------------------------------------------
TYPED = [('drug\nname', Y2['GEO'] + .12, Y2['WHO ATC'] - .12,
          ['PubChem', 'ClinPGx', 'KEGG', 'CTD']),
         ('gene\nsymbol', Y2['CTD'] + .12, Y2['PsychENCODE'] - .12,
          ['UniProt', 'NCBI Gene', 'GTEx', 'Open Targets', 'gnomAD']),
         ('trial\nnumber', Y2['ClinicalTrials.gov'] + .16,
          Y2['ClinicalTrials.gov'] - .16, ['ClinicalTrials.gov'])]
for label, ytop, ybot, targets in TYPED:
    a.add_patch(FancyBboxPatch((X0, ybot), W0, ytop - ybot, boxstyle='round,pad=.010',
                               facecolor='white', edgecolor=FAINT, lw=1.0))
    a.text(X0 + W0 / 2, (ytop + ybot) / 2, label, ha='center', va='center',
           fontsize=7.8, color=GREY, linespacing=1.5)
    for t in targets:
        x0, y0, _ = pos[t]
        a.add_patch(FancyArrowPatch((X0 + W0 + .02, (ytop + ybot) / 2), (x0 - .02, y0),
                                    arrowstyle='-|>', connectionstyle='arc3,rad=-.10',
                                    mutation_scale=8, lw=.9, color=FAINT))
# where the typed NCT number comes from: the registry page itself names the
# two papers that report the trial
a.text(X0, Y2['ClinicalTrials.gov'] - .28,
       textwrap.fill('NCT03747341: the registry page names Moss 2022 and '
                     'Olofsen 2022 as its papers', 19),
       fontsize=6.3, color=GREY, va='top', linespacing=1.7)

# ---- the joins ------------------------------------------------------------
for e in EDG:
    s, d = e['from_db'], e['to_db']
    xs, ys, rs = pos[s]; xd, yd, rd = pos[d]
    same = abs(xs - xd) < .01
    p0, p1, rad = ((rs + .02, ys), (rd + .02, yd), -.45) if same \
             else ((rs + .02, ys), (xd - .02, yd), -.13)
    a.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>',
                                connectionstyle=f'arc3,rad={rad}',
                                mutation_scale=9, lw=1.15, color=col(s),
                                ls=(0, (2.6, 1.8)) if e['join_kind'] == 'table match'
                                   else 'solid'))

# ---- the findings ---------------------------------------------------------
for i, r in enumerate(RES):
    y = YR[r]
    title = textwrap.fill(SHORT[r], 33)
    body = textwrap.fill(OUT[r]['detail'], 46)
    nt, nb = title.count('\n') + 1, body.count('\n') + 1
    bh = .34 + nt * .175 + nb * .162   # measured: a 6.6 pt line is .156 in
    a.add_patch(FancyBboxPatch((X3, y - bh / 2), W3, bh, boxstyle='round,pad=.012',
                               facecolor='white', edgecolor=INK, lw=1.3))
    ty = y + bh / 2 - .17
    a.text(X3 + .14, ty, f'{i+1}', fontsize=7.4, color=GREY, weight='bold',
           va='top')
    a.text(X3 + .40, ty, title, fontsize=8.2, color=INK, weight='bold',
           va='top', linespacing=1.5)
    a.text(X3 + .40, ty - nt * .17 - .05, body, fontsize=6.6, color=GREY,
           va='top', linespacing=1.7)
    # Only the second band gets an arrow into a finding. Drawing one from the
    # first band as well sent a line straight across four other boxes, and a
    # line that passes through a box reads as touching it. The first-band
    # resources are upstream of these anyway, and the detail below names them.
    for d in OUT[r]['from_dbs'].split(';'):
        if d not in L2:
            continue
        _, yd, rd = pos[d]
        a.add_patch(FancyArrowPatch((rd + .02, yd), (X3 - .02, y), arrowstyle='-|>',
                                    connectionstyle='arc3,rad=-.10', mutation_scale=8,
                                    lw=.9, color=col(d)))

# ---- legend ---------------------------------------------------------------
# The findings column is much taller than the map, which left a wide empty
# block under the first three columns. The legend goes there rather than in a
# band below everything: it costs no height, and it sits beside the arrows it
# explains instead of a page away from them.
LY = Y2['ClinicalTrials.gov'] - 1.45
LW = X3 - .30
KEYS = [('UniProt accession', 'UniProt'), ('ChEMBL target ID', 'UniProt'),
        ('InChIKey', 'PubChem'), ('PubChem CID', 'PubChem'), ('rsID', 'ClinPGx'),
        ('ATC code', 'KEGG'), ('Entrez Gene ID', 'NCBI Gene'),
        ('Ensembl gene ID', 'GTEx')]
a.plot([.10, LW], [LY + .34, LY + .34], color=FAINT, lw=1.0)
a.text(.10, LY, 'what travelled', fontsize=7.6, color=INK, weight='bold', va='center')
xx, yy = .10, LY - .26
for k, src in KEYS:
    kw = .060 * len(k)
    if xx + kw > LW:
        xx, yy = .10, yy - .22
    a.text(xx, yy, k, fontsize=7.0, color=col(src), weight='bold', va='center')
    xx += kw + .18
a.text(.10, yy - .34, textwrap.fill(
       'A solid arrow means the identifier was put into the next request; a '
       'dashed one means it was matched between two tables we had already '
       'downloaded. A solid box is cited in the report, a dashed box was '
       'opened but not cited.', 62),
       fontsize=7.0, color=GREY, va='top', linespacing=1.75)

# save() checks text, not boxes, so a finding box could hang off the bottom
# while every assertion passed. This checks the boxes too.
for _r in RES:
    _y = YR[_r]
    _b = _y - (.34 + (textwrap.fill(SHORT[_r], 33).count('\n') + 1) * .175
               + (textwrap.fill(OUT[_r]['detail'], 46).count('\n') + 1) * .162) / 2
    assert _b > .42, ('finding box off the bottom', _r, round(_b, 2))

getthis(f, f'data/source_map/ — edges.csv ({len(EDG)} joins + evidence), '
           f'outcomes.csv ({len(OUT)} findings), sources.csv ({len(SRC)})')
save(f, 'r58_db_map_result')
