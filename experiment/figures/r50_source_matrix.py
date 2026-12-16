"""R50. Which database answered which question, and with which key.

Form: a presence grid. One row per resource, one column per question the report
asks. A resource that answers two questions carries two marks, which a lane or
a flow diagram cannot show without drawing it twice and inflating the count.

Why a grid and not the flow diagram the course material uses. A flow from key to
resource to result needs one line per pairing; at 33 resources the lines cross
into a mat and the reader loses the thing worth seeing, which is how uneven the
four columns are. The grid keeps the comparison in one glance and fits a half
page, leaving the "what came out" detail to the table, where it is readable.

Rows are grouped by the key handed in, because a shared key is what makes two
resources joinable. BindingDB, the structure bank and the reaction database sit
together because one protein accession opens all three. That grouping is the
linkage claim, stated as layout rather than asserted.

A filled mark is a resource cited in the report; an open mark was retrieved and
is kept in the receipts only. Both are counted, and the difference is drawn
rather than hidden.

Source: data/source_map/sources.csv, built from the request URLs in the RECEIPTS
        files across the project and from the retrieval folders of 2026-12-12."""
import csv, io, os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import getthis, canvas, save, BUP, FENT, INK, GREY, FAINT, ALERT, PALE, WIDTH

CSV = None
for p in ('sources_map.csv', '../../data/source_map/sources.csv', '../../github_submission_01/reproduce/data/source_map/sources.csv',
          'data/source_map/sources.csv'):
    if os.path.exists(p):
        CSV = p; break
rows = list(csv.DictReader(io.open(CSV, encoding='utf-8')))

GROUPS = [('substance', 'asked with a substance'),
          ('protein',   'asked with a protein or gene'),
          ('variant',   'asked with a variant'),
          ('record',    'asked with a record number or term')]
AXES = [('identity', 'Identity'), ('interaction', 'Interaction'),
        ('psychiatric', 'Psychiatric'), ('individual', 'Differences')]

RH, GH = .148, .285
H = 1.66 + sum(GH + RH * len([r for r in rows if r['key_group'] == g]) for g, _ in GROUPS) + 1.02
f, a = canvas(H)
X0, XK, XA, DX = .08, 1.98, 4.62, .58

a.text(3.5, H - .24, 'Which database answered which question',
       ha='center', fontsize=11.6, weight='bold', color=INK)
a.text(3.5, H - .49, '%d resources. A filled mark is cited in the report; an open mark '
       'was retrieved and kept in the receipts.' % len(rows),
       ha='center', fontsize=8.5, color=GREY)

yhead = H - 1.12
for j, (_, lab) in enumerate(AXES):
    a.text(XA + j * DX, yhead, lab, ha='left', va='bottom', fontsize=8.2,
           color=INK, rotation=42, rotation_mode='anchor')
a.text(X0, yhead - .02, 'Resource', fontsize=8.2, weight='bold', color=GREY)
a.text(XK, yhead - .02, 'Key handed in', fontsize=8.2, weight='bold', color=GREY)

y = yhead - .20
tot = {k: [0, 0] for k, _ in AXES}
for g, glab in GROUPS:
    mine = [r for r in rows if r['key_group'] == g]
    a.plot([X0, 6.92], [y, y], lw=.9, color=FAINT)
    a.text(X0, y - .155, glab, fontsize=8.6, weight='bold', color=BUP)
    a.text(6.92, y - .155, '%d' % len(mine), ha='right', fontsize=8.2, color=GREY)
    y -= GH
    for r in mine:
        cited = r['status'] == 'in_report'
        a.text(X0 + .07, y, r['db'], fontsize=7.3, va='center',
               color=INK if cited else GREY)
        a.text(XK, y, r['id_in_en'], fontsize=6.4, va='center', color=GREY, style='italic')
        axes = r['axes'].split(';')
        for j, (k, _) in enumerate(AXES):
            x = XA + j * DX
            if k in axes:
                a.plot([x], [y], 'o', ms=5.6, color=BUP if cited else 'white',
                       mec=BUP, mew=1.25, zorder=3)
                tot[k][0 if cited else 1] += 1
            else:
                a.plot([x], [y], '.', ms=1.6, color=FAINT, zorder=1)
        y -= RH
    y -= .05

a.plot([X0, 6.92], [y + .06, y + .06], lw=.9, color=FAINT)
for j, (k, _) in enumerate(AXES):
    c, q = tot[k]
    a.text(XA + j * DX, y - .14, '%d' % (c + q), ha='center', fontsize=9.2,
           weight='bold', color=ALERT if (c + q) < 8 else INK)
    a.text(XA + j * DX, y - .30, '%d cited' % c, ha='center', fontsize=6.6, color=GREY)
a.text(X0, y - .14, 'Resources per question', fontsize=8.2, weight='bold', color=INK)

a.text(3.5, y - .60, 'Rows are grouped by the key, because a shared key is what lets two resources be joined:'
       '\none protein accession opens the binding, structure and reaction records.',
       ha='center', fontsize=7.9, color=GREY, va='center', linespacing=1.6)
getthis(f, 'built from data/source_map/sources.csv; request URLs are in the RECEIPTS '
           'files bundled with each retrieval folder')
save(f, 'r50_source_matrix')
