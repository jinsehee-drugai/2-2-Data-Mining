"""R51. The same 33 resources, crossed the other way: question by kind of key.

R50 lists every resource and marks the questions it answered. This one asks the
shorter question: when the report wanted an answer about interaction, or about
psychiatric attachment, what kind of identifier did it have to hand over? Each
cell holds the resources that sit at that crossing, so the gaps are visible as
empty cells rather than as a number someone has to compute.

Why this and not the flow diagram the course material uses. A flow needs one
line per pairing and at 33 resources the lines mat together. A crossing table
keeps every pairing legible and, unlike a lane chart, lets one resource appear
under both questions it actually answered instead of forcing a single home.

Reading it: a resource in dark type is cited in the report; one in grey was
retrieved and is kept in the receipts only. A resource appears in every cell it
belongs to, so the cell counts add to more than 33.

Source: data/source_map/sources.csv."""
import csv, io, os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style2 import getthis, canvas, save, BUP, INK, GREY, FAINT, ALERT, PALE, WIDTH

CSV = None
for p in ('sources_map.csv', '../../data/source_map/sources.csv',
          '../../github_submission_01/reproduce/data/source_map/sources.csv'):
    if os.path.exists(p):
        CSV = p; break
rows = list(csv.DictReader(io.open(CSV, encoding='utf-8')))

AXES = [('identity', 'Identity and records', 'what the drugs and genes ARE'),
        ('interaction', 'Interaction', 'do the two drugs meet'),
        ('psychiatric', 'Psychiatric attachment', 'does the pair reach mental illness'),
        ('individual', 'Differences between people', 'why one person is not another')]
KEYS = [('substance', 'a substance', 'name, CID, UNII'),
        ('protein', 'a protein or gene', 'accession, symbol'),
        ('variant', 'a variant', 'rsID'),
        ('record', 'a record or term', 'GSE, NCT, DOI, IRI')]

cell = {(a, k): [r for r in rows if a in r['axes'].split(';') and r['key_group'] == k]
        for a, _, _ in AXES for k, _, _ in KEYS}
NL = .139
rowh = [max(.46, .40 + NL * max(len(cell[(a, k)]) for k, _, _ in KEYS)) for a, _, _ in AXES]
H = 1.72 + sum(rowh) + .72
f, a = canvas(H)
X0, XC, CW = .08, 1.86, 1.255

ax = a
ax.text(3.5, H - .24, 'What the report had to hand over to get each answer',
        ha='center', fontsize=11.4, weight='bold', color=INK)
ax.text(3.5, H - .50, '33 resources. Dark type is cited in the report; grey was retrieved and kept\n'
        'in the receipts. A resource appears in every cell it belongs to.',
        ha='center', va='center', fontsize=8.3, color=GREY, linespacing=1.5)

ytop = H - .98
for j, (_, klab, kex) in enumerate(KEYS):
    x = XC + j * CW
    ax.text(x + CW / 2 - .04, ytop - .10, 'asked with', ha='center', fontsize=6.8, color=GREY)
    ax.text(x + CW / 2 - .04, ytop - .25, klab, ha='center', fontsize=8.5,
            weight='bold', color=BUP)
    ax.text(x + CW / 2 - .04, ytop - .39, kex, ha='center', fontsize=6.5,
            color=GREY, style='italic')

y = ytop - .50
for i, (akey, alab, asub) in enumerate(AXES):
    h = rowh[i]
    ax.plot([X0, 6.92], [y, y], lw=.9, color=FAINT)
    ax.text(X0, y - .19, alab, fontsize=8.8, weight='bold', color=INK)
    ax.text(X0, y - .34, asub, fontsize=6.6, color=GREY, style='italic')
    n = sum(len(cell[(akey, k)]) for k, _, _ in KEYS)
    ax.text(X0, y - .52, '%d resources' % n, fontsize=7.2,
            color=ALERT if n < 8 else GREY, weight='bold' if n < 8 else 'normal')
    for j, (kkey, _, _) in enumerate(KEYS):
        x = XC + j * CW
        got = cell[(akey, kkey)]
        if not got:
            ax.text(x + CW / 2 - .04, y - h / 2, 'none', ha='center', va='center',
                    fontsize=7.0, color=FAINT, style='italic')
            continue
        ax.add_patch(FancyBboxPatch((x - .02, y - h + .07), CW - .06, h - .13,
                                    boxstyle='round,pad=.012', facecolor=PALE,
                                    edgecolor='none', zorder=0))
        ax.text(x + .06, y - .17, str(len(got)), fontsize=8.6, weight='bold', color=BUP)
        yy = y - .33
        for r in got:
            cited = r['status'] == 'in_report'
            ax.text(x + .20, yy, r['db'], fontsize=6.6, va='center',
                    color=INK if cited else GREY)
            yy -= NL
    y -= h

ax.plot([X0, 6.92], [y, y], lw=.9, color=FAINT)
ax.text(3.5, y - .28, 'An empty or thin cell is a kind of question the report could not ask '
        'with that kind of key.\nNothing was evened out to fill them.',
        ha='center', va='center', fontsize=7.9, color=GREY, linespacing=1.6)
getthis(f, 'built from data/source_map/sources.csv; request URLs are in the RECEIPTS files')
save(f, 'r51_source_crosstab')
