"""R46. Same dose, different buprenorphine level - and the people with more per mg were protected LESS (r = -0.52).

The exposure is BUPRENORPHINE, not fentanyl: the mean buprenorphine concentration
over 120-360 min (adpp BCAVGINT), divided by the buprenorphine dose given. It exists
only for the buprenorphine day, one value per person. The 2.5-fold is highest over
lowest of 18 people (1.31-3.24); the usual spread is the CV, 23 %.

Form: left, a ranked dot plot of exposure per unit dose, one dot per person,
grouped by cohort; right, a scatter of that exposure against the protection
the same person received. A ranked dot plot is safe here in a way the ranked
bars of R43 are not: exposure is a measured quantity per person, not an
estimated treatment effect, so ranking it does not manufacture structure.

Why dose-normalised. Raw concentration is useless for comparing these people:
the tolerant patients were given up to thirty times the dose of the healthy
volunteers. Dividing by the dose each person actually received leaves the part
that is the body's doing - and that still varies 2.5-fold.

The right panel is a correlation, not a mechanism. r = -0.52 over 18 people
means higher exposure per mg went with a SMALLER drop difference. It is one
sample, unadjusted, and the tolerant group sits at a different dose range
entirely, so non-linearity alone could produce it.

Colour: cohort identity, not drug identity, so no BUP/FENT. ALERT on the fold
range and on the correlation.

Source: 개인차_출처_영수증_20261212/zenodo_exposure_response.json (18 people,
from real_final/data/adpp.xlsx + adpc.xlsx, Zenodo mirror of the Dryad release).
"""
import json, io, statistics as st
import matplotlib.pyplot as plt
from style2 import save, title, bare, INK, GREY, FAINT, ALERT, PALE, WIDTH

d = json.load(io.open('../../data/individual/zenodo_exposure_response.json',
                      encoding='utf-8'))
COL = {'Healthy high': '#2E6F8E', 'Healthy low': '#7FA9BD', 'Tolerant': '#8A5A2B'}
d = sorted(d, key=lambda x: x['conc_per_mg'])
v = [x['conc_per_mg'] for x in d]
cv = 100*st.stdev(v)/st.mean(v)
mx = st.mean(v); 
X = v; Y = [x['drop_diff_pp'] for x in d]
my = st.mean(Y)
r = (sum((a-mx)*(b-my) for a, b in zip(X, Y)) /
     ((sum((a-mx)**2 for a in X)*sum((b-my)**2 for b in Y))**.5))

f = plt.figure(figsize=(WIDTH, 5.35))
a1 = f.add_axes([.085, .255, .385, .565]); a2 = f.add_axes([.615, .255, .345, .565])

for i, x in enumerate(d):
    a1.plot([0, x['conc_per_mg']], [i, i], color=FAINT, lw=.8, zorder=1)
    a1.plot([x['conc_per_mg']], [i], 'o', ms=5.2, color=COL[x['group']], zorder=3)
a1.set_yticks(range(len(d)))
a1.set_yticklabels([x['subject'] for x in d], fontsize=6.4)
a1.set_xlim(0, 3.6); a1.set_ylim(-.9, len(d)-.1)
bare(a1); a1.tick_params(axis='x', labelsize=9)
a1.set_xlabel('buprenorphine, ng/mL per mg given', fontsize=9, color=INK)
a1.text(.03, .975, '%.1f-fold, CV %.0f%%' % (max(v)/min(v), cv), transform=a1.transAxes,
        fontsize=9.6, color=ALERT, weight='bold', va='top')

for x in d:
    a2.plot([x['conc_per_mg']], [x['drop_diff_pp']], 'o', ms=5.6, color=COL[x['group']])
a2.set_xlim(1.1, 3.45); a2.set_xticks([1.5, 2.0, 2.5, 3.0])
a2.axhline(0, color=FAINT, lw=.9)
bare(a2); a2.tick_params(labelsize=9)
a2.set_xlabel('buprenorphine, ng/mL per mg given', fontsize=9, color=INK)
a2.set_ylabel('protection (pp)', fontsize=9, color=INK)
a2.text(.97, .05, 'r = %+.2f' % r, transform=a2.transAxes, fontsize=10.2,
        color=ALERT, weight='bold', ha='right', va='bottom')

for i, (g, c) in enumerate(COL.items()):
    f.text(.088 + i*.175, .885, '\u25cf ' + g, fontsize=8.2, color=c, ha='left', va='center')

title(f, 'Buprenorphine exposure per milligram varies 2.5-fold between people',
      path='Dryad/Zenodo release of PMID 35085249; adpp + adpc, exposure divided by dose '
           '| receipts: SOURCES.md R46')
f.text(.5, .085, 'Tolerant patients received up to thirty times the dose of healthy volunteers, so the two ends of the\n'
                 'right panel are not exchangeable. The correlation is reported, not interpreted as cause.',
       fontsize=8.3, color=GREY, ha='center', va='center', linespacing=1.5)
save(f, 'r46_exposure_per_mg')
print('r46 saved')
