"""R44. Each person met fentanyl two to four times in one visit. The lines diverge.

Form: a spaghetti plot - one line per person, repeated measures on the x axis.
This is the standard display for longitudinal individual data and is readable
up to roughly thirty subjects per group; we have at most eighteen. (Swihart
et al. 2010, Epidemiology 21(5):621, state the limit when proposing the
lasagna plot as the alternative for larger n - see R45, which uses it for the
part spaghetti hides.)

Why it matters here. Our main analysis used each person's FIRST fentanyl
challenge only. The visit actually escalated the dose, so every person has
their own dose-response line. Those lines are tight on placebo and fan out on
buprenorphine: the between-person spread of the slope grows from 32% to 87%.
The drug does not move everyone the same way.

What drawing it exposed. The y axis had to be opened to -100%, because
fourteen measurements sit there: FNVENT10 recorded 0.0000 L/min against
baselines of 10 to 24 L/min. Measured ventilation reached zero in 11 of the 20
people on placebo and 3 of the 20 on buprenorphine. This is one variable
measured the same way in both arms, so it is NOT the discarded comparison in
the correction index (PROJECT_STATUS.md line 38), which mixed an adverse-event
count with a persistent-apnoea count. It is also not the protocol's apnoea
definition, which requires 60 seconds without respiratory activity despite
stimulation; the lowest value in a ten-minute window touching zero is a
weaker, purely measured statement.

Colour: arm identity only - placebo grey, buprenorphine BUP. ALERT on the one
number the figure exists for.

Source: 개인차_출처_영수증_20261212/figure_data/adzv_long.csv, derived from
real_final/data/adzv.xlsx (120 rows, parameter FNVENT10, lowest ventilation in
10 minutes). Slopes in 개인차_출처_영수증_20261212/adzv_escalation.json.
"""
import csv, io, statistics as st, collections
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, INK, GREY, FAINT, ALERT, WIDTH

D = '../../data/individual/figure_data/'
rec = list(csv.DictReader(io.open(D+'adzv_long.csv', encoding='utf-8')))
for r in rec:
    r['chal'] = int(r['chal']); r['pct'] = float(r['pct'])
per = collections.defaultdict(list)
for r in rec: per[(r['subj'], r['arm'])].append(r)

f = plt.figure(figsize=(WIDTH, 4.25))
axes = [f.add_axes([.085, .25, .40, .58]), f.add_axes([.575, .25, .40, .58])]
for ax, (arm, col, name) in zip(axes, (('PLA', GREY, 'placebo'), ('BUP', BUP, 'buprenorphine'))):
    slopes = []
    zero = len(set(r['subj'] for (s2, a2), xs2 in per.items() if a2 == arm
                   for r in xs2 if r['pct'] <= -99.9))
    tot = len(set(s2 for (s2, a2) in per if a2 == arm))
    for (s, a), xs in sorted(per.items()):
        if a != arm: continue
        xs = sorted(xs, key=lambda z: z['chal'])
        ax.plot([z['chal'] for z in xs], [z['pct'] for z in xs],
                color=col, lw=1.15, alpha=.72, marker='o', ms=2.6)
        if len(xs) < 2: continue
        mx = st.mean(z['chal'] for z in xs); my = st.mean(z['pct'] for z in xs)
        den = sum((z['chal']-mx)**2 for z in xs)
        if den: slopes.append(sum((z['chal']-mx)*(z['pct']-my) for z in xs)/den)
    cv = 100*st.stdev(slopes)/abs(st.mean(slopes))

    ax.axhline(-100, color=ALERT, lw=.9, ls=(0, (4, 3)))
    ax.set_xticks([1, 2, 3, 4]); ax.set_xlim(.75, 4.25); ax.set_ylim(-108, 6)
    bare(ax); ax.tick_params(labelsize=9)
    ax.set_xlabel('fentanyl challenge within the visit', fontsize=9, color=INK)
    ax.set_title('%s   %d people' % (name, tot), fontsize=9.6, color=INK, weight='bold', pad=7)
    ax.text(.965, .955, 'slopes of %d  CV %.0f%%' % (len(slopes), cv), transform=ax.transAxes,
            fontsize=9.2, color=ALERT, weight='bold', ha='right', va='top')
    ax.text(.035, .012, 'ventilation 0 L/min in %d of %d' % (zero, tot),
            transform=ax.transAxes, fontsize=8.6, color=ALERT, va='bottom')
axes[0].set_ylabel('ventilation, % change from baseline', fontsize=9, color=INK)
axes[1].set_yticklabels([])

title(f, 'One visit, several fentanyl doses: every person has their own line',
      path='PMID 35085249 trial, adzv.xlsx FNVENT10, 120 rows, 2-4 challenges a visit '
           '| receipts: SOURCES.md R44')
f.text(.085, .095, 'Lines fall because each challenge adds dose. The dashed floor is zero measured ventilation.\n'
                   'Our main analysis used challenge 1 only, and no person reached the floor at challenge 1.',
       fontsize=8.3, color=GREY, ha='left', va='center', linespacing=1.5)
save(f, 'r44_escalation_spaghetti')
print('r44 saved')
