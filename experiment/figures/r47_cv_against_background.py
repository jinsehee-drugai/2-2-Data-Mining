"""R47. A gene's variability means nothing until you know what variability is normal.

Form: the standard variability display for expression data - median expression
on a log x axis against coefficient of variation on y, every tested gene drawn
as background, with a fitted trend through expression bands and the genes of
interest marked. The trend is necessary because CV falls with expression: a
gene can look variable simply by being lowly expressed. (Hoffman and Schadt,
BMC Bioinformatics 17:483, 2016, use the same device - genome-wide reference
line plus fitted curve - when separating drivers of expression variation; the
CV-against-mean background trend is the routine form in that literature.)

What it shows. Among the twenty people with opioid use disorder, PDYN varies
far more than its expression level predicts: it sits in the top 0.6% of
expression-matched genes in nucleus accumbens. OPRM1 is high but ordinary
(top 7.6%). ARRB2 is unusually STEADY. The whole-brain background differs by
region too - median CV 22.4% in accumbens against 16.8% in prefrontal cortex -
which is why the raw accumbens numbers must not be read as gene-specific.

This is between-person variation among cases. It is not a case-control
difference: PDYN did not pass the group test in either region.

Colour: no drug colour; these are tissues and genes. ALERT on the one gene
that departs from its background.

Source: GEO GSE174409, 20 OUD donors a region, CV over donors on the project's
tested gene set (17,580 NAC / 16,977 DLPFC).
"""
import csv, io, statistics as st, collections, math
import matplotlib.pyplot as plt
from style2 import save, title, bare, INK, GREY, FAINT, ALERT, WIDTH

D = '../../data/individual/figure_data/'
rows = collections.defaultdict(list)
for r in csv.DictReader(io.open(D+'geo_cv_genes.csv', encoding='utf-8')):
    rows[r['region']].append((float(r['median_cpm']), float(r['cv']), r['symbol']))
COLR = {'PDYN': ALERT, 'OPRM1': INK, 'ABCB1': INK, 'ARRB2': INK}
OFF = {'NAC':   {'PDYN': (14, 10), 'OPRM1': (14, 10), 'ABCB1': (13, 9), 'ARRB2': (-46, -5)},
       'DLPFC': {'PDYN': (13, 10), 'OPRM1': (14, 11), 'ABCB1': (13, 9), 'ARRB2': (-48, -5)}}

f = plt.figure(figsize=(WIDTH, 5.1))
axes = [f.add_axes([.085, .285, .40, .545]), f.add_axes([.565, .285, .40, .545])]
for ax, reg in zip(axes, ('NAC', 'DLPFC')):
    pts = rows[reg]
    ax.plot([math.log10(a) for a, b, _ in pts], [b for _, b, _ in pts], '.',
            ms=1.0, color=FAINT, alpha=.55, zorder=1, rasterized=True)
    bins = collections.defaultdict(list)
    for a, b, _ in pts: bins[round(math.log10(a)*4)/4].append(b)
    xs = sorted(k for k, v in bins.items() if len(v) >= 25)
    ax.plot(xs, [st.median(bins[k]) for k in xs], color=GREY, lw=1.7, zorder=2)
    med = st.median([b for _, b, _ in pts])
    ax.axhline(med, color=GREY, lw=.8, ls=(0, (3, 3)), zorder=2)
    for a, b, s in pts:
        if s in COLR:
            dx, dy = OFF[reg][s]; c = COLR[s]
            ax.plot([math.log10(a)], [b], 'o', ms=5.0, color=c, zorder=4)
            ax.annotate('%s %.0f%%' % (s, b), (math.log10(a), b), textcoords='offset points',
                        xytext=(dx, dy), fontsize=8.0, color=c,
                        weight='bold' if c == ALERT else 'normal', zorder=5)
    ax.set_xlim(-.55, 3.9); ax.set_ylim(0, 108)
    ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(['1', '10', '100', '1000'], fontsize=9)
    bare(ax); ax.tick_params(labelsize=9)
    ax.set_xlabel('median CPM across the 20 donors', fontsize=9, color=INK)
    ax.set_title('%s   median CV %.1f%%' % (reg, med), fontsize=9.6, color=INK,
                 weight='bold', pad=7)
axes[0].set_ylabel('CV between donors (%)', fontsize=9, color=INK)
axes[1].set_yticklabels([])

title(f, 'Variation between people, against the background of every tested gene',
      path='GEO GSE174409, 20 OUD donors a region, CV over donors '
           '| receipts: SOURCES.md R47')
f.text(.5, .098, 'The grey curve is the median CV at each expression level: variability is normal, and it falls as expression rises.\n'
                 'PDYN is the departure. ARRB2 is steadier than its neighbours. Neither is a case-control claim.',
       fontsize=8.3, color=GREY, ha='center', va='center', linespacing=1.5)
save(f, 'r47_cv_against_background')
print('r47 saved')
