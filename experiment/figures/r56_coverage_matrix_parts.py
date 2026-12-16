"""r56 - sheet one of two: what was read from each resource, and for what.

Sheet two is a node-link figure because the joining is a small network.
This one is a matrix because the coverage is a large one: 33 resources
against 4 questions. Ghoniem, Fekete and Castagliola's experiment is the
reason for the split - node-link wins on small networks, matrix on large -
and r54, which tried to be both at once, is what the split replaces.

A matrix also lets the thing that was actually READ sit next to the name in
plain words, which no node-link layout had room for.

One row is one resource. Rows are grouped by the kind of key the resource is
addressed by, because a shared key is the only thing that makes two of them
joinable at all, and the groups are what sheet two's arrows run inside.
"""
import csv, os, sys, textwrap
from matplotlib.patches import Circle, Rectangle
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
ITEM = {r['db']: r['looked_at'] for r in csv.DictReader(open(BASE + 'source_items.csv', encoding='utf-8'))}
JOINED = set()
for e in csv.DictReader(open(BASE + 'edges.csv', encoding='utf-8')):
    if e['from_db'] != e['to_db']:
        JOINED.add(e['from_db']); JOINED.add(e['to_db'])
# Sheet 2 also draws the resources that carry a finding but that no identifier
# reaches - CTD, Open Targets, gnomAD, ClinicalTrials.gov. Marking only the
# joined ones here made the two sheets disagree about who is on sheet 2.
CARRIES = set()
for o in csv.DictReader(open(BASE + 'outcomes.csv', encoding='utf-8')):
    CARRIES.update(o['from_dbs'].split(';'))
ON_SHEET1 = JOINED | CARRIES

AXES = ['identity', 'interaction', 'psychiatric', 'individual']
# Both namings, weighted. The one word is what the assignment asks for and is
# what the eye lands on; the phrase under it says what the word means, in
# smaller grey type so it does not compete. Dropping the word lost the link to
# the brief, dropping the phrase left four abstractions.
HEAD = [('identity', 'which drug\nis which'),
        ('interaction', 'the two\ntogether'),
        ('psychiatric', 'the mental\nside'),
        ('individual', 'person to\nperson')]
GROUPS = [
    ('you open these knowing the DRUG — its name, CID, UNII or ATC code', FENT,
     ['PubChem', 'INCB', 'FDA UNII', 'IUPHAR/BPS', 'WHO ATC', 'DailyMed',
      'openFDA', 'DDInter', 'KPIC', 'MFDS DUR', 'ChEMBL', 'CTD']),
    ('you open these knowing the PROTEIN or GENE — accession, symbol, Ensembl ID', BUP,
     ['UniProt', 'NCBI Gene', 'BindingDB', 'RCSB PDB', 'Reactome', 'STRING',
      'KEGG', 'GTEx', 'Open Targets', 'Allen Brain', 'PsychENCODE']),
    ('you open these knowing the VARIANT — an rsID', VIOLET,
     ['Ensembl VEP', 'NCBI dbSNP', 'gnomAD']),
    ('you open these knowing a RECORD NUMBER — NCT, GSE, PMID, DOI, term IRI', GREY,
     ['AOP-Wiki', 'GEO', 'ClinicalTrials.gov', 'Dryad / Zenodo', 'ClinPGx',
      'PubMed / PMC', 'Europe PMC', 'EBI OLS', 'PGC']),
]
assert sum(len(g[2]) for g in GROUPS) == len(SRC) == 35

# All 33 rows plus what was read from each comes to 16.3 in at this width, and
# an A4 text block is about 10.5 in tall. Shrinking to fit would put the row
# text under 5 pt, so the sheet is cut in two instead - at a group boundary,
# because the groups are the structure, not an arbitrary row. Part 1 holds the
# resources you open knowing the drug or the protein; part 2, the ones you
# open knowing a variant or a record number, and the counts and notes for all
# 33, since it is the shorter half.
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 1
GROUPS = GROUPS[:2] if PART == 1 else GROUPS[2:]
SHOWN = [n for g in GROUPS for n in g[2]]
LAST = PART == 2

RH, GH = .205, .40
XCOL = [4.66, 5.32, 5.98, 6.64]
H = 9.12 if PART == 1 else 9.60
f, a = canvas(H)

cited = sum(1 for r in SRC.values() if r['status'] == 'in_report')
axis_n = {x: sum(1 for r in SRC.values() if x in r['axes'].split(';')) for x in AXES}

a.text(.12, H - .36,
       f'Sheet 1 of 2, part {PART} \u2014 every resource we opened, what we read\n'
       f'from it, and which question we read it for', fontsize=11.0, color=INK,
       weight='bold', va='center', linespacing=1.5)
a.text(.12, H - 1.24,
       (f'Rows are grouped by what you have to know to open the resource, because two '
        f'of them can only\nbe joined when they answer to the same kind of key - which '
        f'is why sheet 2 looks the way it does.\n'
        f'Part 1 is the {len(SHOWN) if PART == 1 else 23} opened by a drug or a protein; '
        f'part 2 is the {12 if PART == 1 else len(SHOWN)} opened by a variant or a record '
        f'number,\nwith the counts and notes for all {len(SRC)}.'),
       fontsize=8.0, color=GREY, va='center', linespacing=1.75)

yh = H - 2.72
for x, (word, gloss) in zip(XCOL, HEAD):
    a.text(x, yh + .30, word, ha='center', va='bottom', fontsize=6.9, color=INK,
           weight='bold')
    a.text(x, yh, gloss, ha='center', va='bottom', fontsize=6.3, color=GREY,
           linespacing=1.4)
# The key sits level with the headings, where the marks themselves are, rather
# than inside the paragraph above, where it had to be hunted for.
a.add_patch(Circle((.34, yh + .62), .048, facecolor=INK, edgecolor=INK, lw=.9))
a.text(.46, yh + .62, 'read for that question', fontsize=6.8, color=INK, va='center')
a.add_patch(Circle((.34, yh + .40), .048, facecolor='white', edgecolor=INK, lw=.9))
a.text(.46, yh + .40, 'not read for it', fontsize=6.8, color=INK, va='center')
a.text(.30, yh + .18, '\u2192', fontsize=8.5, color=INK, ha='center', va='center')
a.text(.46, yh + .18, 'drawn on sheet 2', fontsize=6.8, color=INK, va='center')
a.text(.22, yh - .06, 'An empty dot does not mean we looked and found nothing.\n'
       'Those are listed at the foot.', fontsize=6.6, color=GREY, va='center',
       linespacing=1.6)
a.plot([.12, 6.88], [yh - .22, yh - .22], color=FAINT, lw=.9)

y = yh - .22
for title, col, names in GROUPS:
    y -= GH
    a.text(.12, y + .07, title, fontsize=7.4, color=col,
           weight='bold')
    a.text(6.88, y + .07, f'{len(names)}', ha='right', fontsize=7.4, color=col,
           weight='bold')
    y -= .24
    for n in names:
        r = SRC[n]
        on = r['status'] == 'in_report'
        mine = r['axes'].split(';')
        a.text(.22, y, n, fontsize=7.9, color=INK, va='center',
               weight='bold' if on else 'normal')
        a.text(1.72, y, ITEM[n], fontsize=6.4, color=GREY, va='center')
        if n in ON_SHEET1:
            a.text(4.32, y, '→', ha='center', va='center', fontsize=8.5, color=col)
        for k, ax_name in enumerate(AXES):
            a.add_patch(Circle((XCOL[k], y), .048,
                               facecolor=col if ax_name in mine else 'white',
                               edgecolor=col, lw=.9))
        y -= RH

y -= .14
if not LAST:
    getthis(f, 'data/source_map/ \u2014 sources.csv (rows, dots), source_items.csv '
               '(what was read), edges.csv (arrows). Counts and notes: part 2')
    save(f, 'r56a_coverage_matrix')
    raise SystemExit
a.plot([.12, 6.88], [y + .10, y + .10], color=FAINT, lw=.9)
for k, ax_name in enumerate(AXES):
    a.text(XCOL[k], y - .06, str(axis_n[ax_name]), ha='center', va='center',
           fontsize=9.0, color=INK, weight='bold')
a.text(.22, y - .06, f'resources read for each question, of all {len(SRC)}', fontsize=7.4, color=INK,
       weight='bold', va='center')

a.text(.22, y - .44,
       textwrap.fill(
           f'A name in bold is a resource whose value is quoted in the report '
           f'({cited}); the rest ({len(SRC)-cited}) were retrieved and checked but not '
           f'quoted, and they are kept here because dropping them would hide the '
           f'lookups. An arrow marks the {len(ON_SHEET1)} resources drawn on sheet 2 - '
           f'{len(JOINED)} that an identifier reaches and {len(ON_SHEET1 - JOINED)} '
           f'more that carry a finding without one. The other '
           f'{len(SRC)-len(ON_SHEET1)} were opened by typing a name or a search phrase '
           f'and join to nothing, which is why they are only here. Column totals add '
           f'to more than {len(SRC)} because {sum(1 for r in SRC.values() if len(r["axes"].split(";")) > 1)} resources answered two questions.', 118),
       fontsize=7.0, color=GREY, va='top', linespacing=1.8)

# An empty dot is not evidence of absence, and a figure that lets it look like
# one is lying quietly. These are the lookups that were run and came back with
# nothing; they are written out because no cell in the grid can hold them.
a.text(.22, y - 1.46, 'where we looked and came back with nothing',
       fontsize=7.6, color=INK, weight='bold', va='top')
a.text(.22, y - 1.70, textwrap.fill(
       f'Four resources answered nothing anywhere and so are not among the {len(SRC)} at '
       'all: GWAS Catalog (HTTP 410), SAMHSA NSDUH (403), DisGeNET (401), PsyGeNET '
       f'(521). Five of the {len(SRC)} refused the psychiatric question but answered another, '
       'so they keep their row with that column empty: AOP-Wiki (SSL), ClinPGx (DNS), '
       'INCB (no file to take), DDInter and BindingDB (no interface to query). '
       'Receipts: 정신질환_조회_20261212/RECEIPTS.json, 41 lookups, 9 of them failures. '
       'KPIC and MFDS DUR: data/kpic_mfds/RECEIPTS.json.',
       118).replace('정신질환_조회_20261212', 'the psychiatric-lookup folder'),
       fontsize=7.0, color=GREY, va='top', linespacing=1.8)

getthis(f, 'data/source_map/ — sources.csv (rows, dots), source_items.csv '
           '(what was read), edges.csv (arrows)')
save(f, 'r56b_coverage_matrix')
