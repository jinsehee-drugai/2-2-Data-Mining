"""R45. Who was allowed to keep going. The blanks are the finding.

Form: a lasagna plot - a heat map with one row per person and one column per
fentanyl challenge, rows stacked so they never cross (Swihart, Caffo, James,
Strand, Schwartz, Punjabi, Epidemiology 21(5):621, 2010). It was proposed
exactly for what a spaghetti plot cannot do: show missing values. R44 is the
spaghetti; this is the same data with the gaps made visible.

Why it matters. The protocol stopped a challenge series when a person lost
respiratory activity for 60 seconds despite stimulation, or EtCO2 passed
67.5 mmHg, or SpO2 stayed under 85% for two minutes. So a person stops BECAUSE
they responded badly. On placebo four people reached the fourth challenge; on
buprenorphine eight did. Missingness is not random here, and the surviving
placebo rows are the people who tolerated most - which flatters placebo.

How the column is defined. adzv.xlsx carries no challenge number; it carries a
clock time post-dose, and the challenges fall in separate hours (2, 3, 4, 5).
The column is that hour. A dashed cell is therefore "no value at that hour".
Usually that is a series stopped by the safety rule, but subject 103 has a gap
at hour 2 and values after it, so the caption says what the file says - no
measurement - rather than asserting the challenge was withheld. The resulting counts - 2, 8, 18 and 12 person-visits
with one, two, three and four challenges - match the independent tally in
개인차_출발점_20261212/adzv_용량단계_20261212.md, which is the check on the mapping.

Colour: a single sequential ramp for depth of response, FAINT for a challenge
never given. ALERT on the counts that carry the argument.

Source: 개인차_출처_영수증_20261212/figure_data/lasagna.json, derived from
real_final/data/adzv.xlsx. Stopping rule: pone.0256752.s004.pdf (protocol
INDV-6000-101 / CHDR1754), recorded in
개인차_출발점_20261212/Moss보조자료_20261212.md.
"""
import json, io
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib as mpl
from style2 import save, title, INK, GREY, FAINT, ALERT, WIDTH

D = '../../data/individual/figure_data/'
d = json.load(io.open(D+'lasagna.json', encoding='utf-8'))
grid = d['grid']
subs = [s for s in d['subs'] if ('PLA|'+s) in grid or ('BUP|'+s) in grid]
subs.sort(key=lambda s: -len(grid.get('BUP|'+s, {})))
ramp = LinearSegmentedColormap.from_list('v', ['#F7E9D8', '#C2600F', '#5A2A05'])
norm = mpl.colors.Normalize(vmin=-90, vmax=0)

f = plt.figure(figsize=(WIDTH, 4.9))
axes = [f.add_axes([.145, .285, .33, .545]), f.add_axes([.555, .285, .33, .545])]
for ax, (arm, name) in zip(axes, (('PLA', 'placebo'), ('BUP', 'buprenorphine'))):
    reached4 = 0; present = 0
    for i, s in enumerate(subs):
        cells = grid.get(arm+'|'+s, {})
        if cells: present += 1
        if len(cells) >= 4: reached4 += 1
        if not cells:
            # 113 has no placebo visit and 110 no buprenorphine visit. Drawing
            # them as dashed cells would read as "stopped before challenge 1",
            # which is the opposite of true: they were never at risk in this
            # arm. An empty row with its own words keeps the dashed cells
            # meaning one thing only.
            ax.text(2.5, len(subs)-1-i, 'not in this arm', fontsize=7.0,
                    color=FAINT, ha='center', va='center', style='italic')
            continue
        for c in (1, 2, 3, 4):
            v = cells.get(str(c))
            ax.add_patch(plt.Rectangle((c-.46, len(subs)-1-i-.42), .92, .84,
                                       facecolor=ramp(norm(max(v, -90))) if v is not None else '#FFFFFF',
                                       edgecolor=FAINT if v is None else 'none',
                                       lw=.8, ls=(0, (1.6, 1.6)) if v is None else 'solid'))
    ax.set_xlim(.4, 4.6); ax.set_ylim(-.6, len(subs)-.3)
    ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels(['1', '2', '3', '4'], fontsize=8.6)
    ax.set_yticks([]); ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title('%s' % name, fontsize=9.6, color=INK, weight='bold', pad=7)
    ax.set_xlabel('fentanyl challenge', fontsize=9, color=INK)
    ax.text(.5, -.245, '%d of %d reached the fourth' % (reached4, present),
            transform=ax.transAxes, fontsize=9.2, color=ALERT, weight='bold', ha='center')
for i, s in enumerate(subs):
    axes[0].text(.28, len(subs)-1-i, s, fontsize=6.8, color=GREY, ha='right', va='center')

cax = f.add_axes([.905, .36, .016, .38])
mpl.colorbar.ColorbarBase(cax, cmap=ramp, norm=norm)
cax.tick_params(labelsize=7.4, length=2, colors=GREY)
f.text(.913, .775, '% change', fontsize=7.4, color=GREY, ha='center')

title(f, 'A dashed cell is a challenge with no measurement',
      path='Protocol INDV-6000-101 / CHDR1754, pone.0256752.s004.pdf, stopping rule '
           '| receipts: SOURCES.md R45')
f.text(.5, .090, 'Stopping was by safety rule, so the people still being tested at challenge 4 are the ones tolerating it.\n'
                 'Comparing arms at the last challenge compares different survivors, not the same people.',
       fontsize=8.3, color=GREY, ha='center', va='center', linespacing=1.5)
save(f, 'r45_lasagna_censoring')
print('r45 saved')
