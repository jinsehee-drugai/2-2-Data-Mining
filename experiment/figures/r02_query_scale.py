"""R2. Size and composition of the binding-data download. Form: ranked bars.
This one really is a magnitude comparison between parts of a whole, so bars are
the right answer here - unlike most of the first draft.
2026-12-12: the title said 33,428 and the footnote said both breakdowns add to
it, but neither was ever drawn - the axis stopped at 27,500, so the whole was
literally off the chart. A strip at the top now shows each breakdown filling the
same total, and the two strips end at the same place, which is the claim.
Source: bindingdb_probe_20261210/RESULT.md"""
import matplotlib.pyplot as plt
from style2 import save, title, ranked, BUP, FENT, INK, GREY, WIDTH

REC = [('mu  OPRM1  P35372', 12002), ('kappa  OPRK1  P41145', 10474),
       ('delta  OPRD1  P41143', 7351), ('NOP  OPRL1  P41146', 3601)]
MEAS = [('Ki', 20245), ('IC50', 7168), ('EC50', 5929), ('Kd', 86)]
TOTAL = 33428

from matplotlib.patches import FancyBboxPatch
SH_B = ['#1A74A8', '#4E97C2', '#8FBDD8', '#C2D9E8']
SH_G = ['#6D8190', '#8C9CA8', '#AAB7C0', '#C9D4DB']

f, (a0, a1, a2) = plt.subplots(3, 1, figsize=(WIDTH, 6.64),
                               gridspec_kw={'height_ratios': [.52, 1, 1],
                                            'hspace': .62})
# The whole, twice. Both strips are the same length because both add to 33,428.
a0.set_xlim(-.30 * TOTAL, TOTAL * 1.02); a0.set_ylim(-.52, 1.62); a0.axis('off')
for yy, data, shades, nm in ((.98, REC, SH_B, 'by receptor'),
                             (.22, MEAS, SH_G, 'by measurement')):
    x = 0
    for (_, v), c in zip(data, shades):
        a0.add_patch(FancyBboxPatch((x, yy), v, .40, boxstyle='square,pad=0',
                                    facecolor=c, lw=0))
        x += v
    # Beside the strip, not above it: above, the lower label landed on the
    # upper strip.
    a0.text(-.025 * TOTAL, yy + .20, nm, ha='right', va='center',
            fontsize=8.6, color=GREY)
a0.plot([TOTAL, TOTAL], [.10, 1.52], color=INK, lw=1.2)
a0.text(TOTAL, 1.58, '33,428', ha='right', va='bottom', fontsize=9.5,
        color=INK, weight='bold')
a0.text(-.30 * TOTAL, -.32, 'both strips end at the same place: nothing was dropped',
        fontsize=8.4, color=GREY)

for ax, data, c, head in ((a1, REC, BUP, 'By receptor target  (4 UniProt accessions, one request)'),
                          (a2, MEAS, GREY, 'By measurement type reported')):
    ranked(ax, [d[0] for d in data], [d[1] for d in data], c)
    for i, (_, v) in enumerate(data):
        ax.text(v + 400, i, f'{v:,}   {v / TOTAL * 100:.1f}%', va='center',
                fontsize=9.5, color=INK)
    ax.set_xlim(0, 27500)
    ax.set_xticks([0, 10000, 20000]); ax.set_xticklabels(['0', '10,000', '20,000'])
    ax.set_title(head, fontsize=10.5, color=INK, loc='left', pad=6)
    ax.set_xlabel('records', fontsize=9, color=GREY)
title(f, '33,428 records, from one request, with no key',
      '9.5 MB. The download is reproducible by URL alone.',
      path='BindingDB bulk download, four opioid receptor targets -> 33,428 rows, no API key | receipts: SOURCES.md R02')
f.subplots_adjust(left=.235, right=.985, top=0.919, bottom=0.189)
save(f, 'r02_query_scale')
