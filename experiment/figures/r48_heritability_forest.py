"""R48. The one heritability estimate for opioid respiratory depression, and what the abstract left out.

Form: a forest plot - the convention for showing estimates with their
intervals side by side, and the only honest way to show an estimate whose
interval nearly spans the whole scale. Senn's framing of individual response
also reaches for the forest plot, ordering units by the size of their estimate.

Why it is in this report. This is the closest anyone has come to measuring
whether the opioid respiratory response is inherited: 114 twin pairs (121 recruited) given
alfentanil (Angst et al., PMID 22713632, Table 6). Our own trial cannot
produce this number at any sample size, because it measures a ventilatory
response function rather than a yes/no event.

What the abstract says is "significant heritability was detected for
respiratory depression (30%)". Table 6 shows that number came from one of two
ways of measuring the same endpoint. Measured by transcutaneous CO2 instead of
respiratory rate, heritability was 12% with an interval running from zero, and
not significant. The endpoint did not change; the instrument did.

The third row is a different quantity and is drawn in the context colour for
that reason. Familial resemblance counts everything relatives share - genes and
a common household together - so a reader must not take its 31%, the most
significant number here, as the answer to the title. Heritability is the row
that tries to separate the genes, and it is the row that wavers.

Colour: no drug colour, these are estimates. ALERT on the interval that
includes zero and on the figure the abstract carried alone.

Source: PMID 22713632, Table 6; 114 twin pairs analysed (121 recruited), alfentanil.
"""
import matplotlib.pyplot as plt
from style2 import save, title, bare, INK, GREY, FAINT, ALERT, WIDTH

ROWS = [
    ('Heritability - by respiratory rate',        30, 5, 54,  'p = 0.022', INK),
    ('Heritability - by transcutaneous CO2',      12, 0, 72,  'p = 0.383', ALERT),
    ('Familial resemblance - by CO2',             31, 12, 50, 'p = 0.001', GREY),
]
f = plt.figure(figsize=(WIDTH, 4.2))
ax = f.add_axes([.385, .395, .425, .40])
for i, (name, est, lo, hi, p, c) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    ax.plot([lo, hi], [y, y], color=c, lw=2.0, solid_capstyle='butt')
    ax.plot([lo, lo], [y-.12, y+.12], color=c, lw=1.6)
    ax.plot([hi, hi], [y-.12, y+.12], color=c, lw=1.6)
    ax.plot([est], [y], 's', ms=7.4, color=c)
    ax.text(-4, y, name, fontsize=9, color=INK, ha='right', va='center')
    ax.text(79, y, '%d%%  (%d-%d)' % (est, lo, hi), fontsize=8.7, color=c,
            ha='left', va='center')
    ax.text(79, y-.30, p, fontsize=7.8, color=GREY, ha='left', va='center')
ax.axvline(0, color=FAINT, lw=1.1)
ax.set_xlim(-2, 78); ax.set_ylim(-.95, 2.5)
ax.set_xticks([0, 20, 40, 60]); ax.set_yticks([])
bare(ax); ax.tick_params(axis='x', labelsize=9)
ax.set_xlabel('percent of variation explained', fontsize=9, color=INK)
ax.annotate('interval reaches zero', (0, 1), textcoords='offset points',
            xytext=(6, -17), fontsize=7.8, color=ALERT)


title(f, 'Is the opioid respiratory response inherited? One study, two answers',
      path='PMID 22713632, Table 6, 114 twin pairs, alfentanil '
           '| receipts: SOURCES.md R48')
f.text(.5, .150, 'The abstract reports 30% and does not name the measure it came from.\n'
                 'By the other measure of the same endpoint the interval starts at zero.',
       fontsize=8.3, color=GREY, ha='center', va='center', linespacing=1.5)
f.text(.5, .082, 'Familial resemblance is not inheritance: it holds genes and a shared home together.',
       fontsize=8.0, color=ALERT, ha='center', va='center')
save(f, 'r48_heritability_forest')
print('r48 saved')
