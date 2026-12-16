"""R43. One question about individual difference that our data cannot answer.

Form: a ranked bar chart of each person's buprenorphine-minus-placebo
difference, printed together with the reason it must NOT be read as evidence.

Why this form. The obvious figure for "do people differ in the drug's effect?"
is a waterfall of each person's difference, sorted. The crossover methods
literature says plainly that this shape misleads: "A waterfall plot does not
inform about 'true' individual differences in treatment response", because
the ranking absorbs within-person noise and renders it as structure (Lolli
et al., Int J Sport Nutr Exerc Metab 35(6):465, 2025, Figure 4 and text; after
Senn 2001b, 2018). Senn's valid form is a replicate-crossover scatter:
cycle-1 difference on x, cycle-2 difference on y. Our trial ran two periods,
not two cycles, so that scatter cannot be drawn at all. Drawing the waterfall
and marking it is more honest than omitting it, because it is the figure a
reader would otherwise draw for themselves.

REVISION 2026-12-15. This figure used to carry a lower panel comparing the
spread within one person with the spread between people (reported ratios 3.1
and 3.0). That panel is removed. Its "within one person" values (3.3, 5.2) were
the median of per-person standard deviations of residuals around a straight
line through 2-4 escalating-dose points, divided by n-1 although the fit uses
two parameters; pooled with correct degrees of freedom they are 8.0 and 11.5,
and the ratio of between to within is 1.1-1.5 depending on how the data are cut
(all rows 1.29 and 1.36; without the 100 % floor 1.11 and 1.14; persons with
four or more points 1.48 and 1.21). A figure that prints one ratio from a
method this unstable overstates what we know. That people differ in response
LEVEL is carried instead by the population models of the same trial (fentanyl
C50 between-person CV 67 % in Olofsen 2022, 93 % in Algera 2021). Whether the
drug's EFFECT differs between people stays unseparated: the two days confound
person-by-drug with person-by-day, and Olofsen's model fixes the between-person
variance of buprenorphine's receptor parameters at 0.001 rather than estimating
it.

Colour: one context colour only; ALERT on the warning.

Source: experiment/stage04_people.csv (18 people, drop_difference_pp).
"""
import csv, io
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, ALERT, WIDTH

R = '../../'
D = '../../data/individual/figure_data/'

people = list(csv.DictReader(io.open('data/stage04_people.csv',
                                     encoding='utf-8-sig')))
diff = sorted(((r['Subject Identifier for the Study'], float(r['drop_difference_pp']))
               for r in people), key=lambda t: t[1])

f = plt.figure(figsize=(WIDTH, 4.9))
ax1 = f.add_axes([.085, .27, .885, .60])

# --- the figure that cannot be used as evidence
xs = range(len(diff))
# One colour, and it is the context colour: this panel is shown to be refused,
# so it must not borrow the drug's identity colour or FAINT, which in this set
# means "not measured".
ax1.bar(xs, [v for _, v in diff], color=GREY, width=.74, linewidth=0)
ax1.axhline(0, color=GREY, lw=.9)
ax1.set_xticks(list(xs)); ax1.set_xticklabels([s_ for s_, _ in diff], fontsize=6.4, rotation=90)
ax1.set_ylabel('protection (pp)', fontsize=9)
bare(ax1); ax1.tick_params(axis='y', labelsize=9)
ax1.text(.013, .955, 'Buprenorphine minus placebo, one bar per person, ranked',
         transform=ax1.transAxes, fontsize=9.2, color=INK, weight='bold', va='top')
ax1.text(.105, .035, 'This shape cannot show individual differences in protection.\n'
                     'Ranking turns within-person noise into apparent structure.',
         transform=ax1.transAxes, fontsize=8.5, color=ALERT, va='bottom', linespacing=1.45)
f.text(.085, .125, 'Each person has one difference only. One difference mixes buprenorphine\'s protection\n'
       'with that day\'s noise, and the two cannot be told apart without a second pair of days.',
       fontsize=8.3, color=GREY, ha='left', va='center', linespacing=1.5)

title(f, 'Ranking alone cannot show individual differences',
      path='PMID 35085249 trial; 18 people ranked | receipts: SOURCES.md R43')
save(f, 'r43_response_vs_effect')
print('r43 saved')
