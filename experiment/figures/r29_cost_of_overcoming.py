"""R29. Antagonism is not safety.

Form: three small charts on one row, one per quantity, each with its own axis.

2026-12-12: the right half used to be a block of sentences - "60x more fentanyl"
and "70% falls to 50%" written out, beside a chart. Half a figure that is not a
figure. Both of those are quantities with a direction, which is exactly what a
dumbbell shows, so they are drawn now. The 2-hour case has no number attached,
so it stays a sentence, in the footnote where sentences belong.
Source: 보고서_반영안_최종.md 제1부 ② and ⑤; 전문확보_핵심수치.md (PMID 2982388 Fig/표, PMID 39667424 Fig 1)"""
import matplotlib.pyplot as plt
from style2 import save, title, bare, BUP, FENT, INK, GREY, FAINT, ALERT, WIDTH

f, (a1, a2, a3) = plt.subplots(1, 3, figsize=(WIDTH, 4.74),
                               gridspec_kw={'wspace': .46})

# --- naloxone needed to reverse each drug
a1.plot([2.5, 100], [0, 0], color=FAINT, lw=5, solid_capstyle='round', zorder=1)
a1.plot([2.5], [0], 'o', ms=12, color=FENT, mec='white', mew=2, zorder=3)
a1.plot([100], [0], 'o', ms=12, color=BUP, mec='white', mew=2, zorder=3)
a1.text(2.5, .30, '2.5 nM', ha='center', fontsize=10, color=FENT)
a1.text(100, .30, '100 nM', ha='center', fontsize=10, color=BUP)
a1.text(2.5, -.40, 'to displace\nfentanyl', ha='center', va='top', fontsize=8.4, color=FENT)
a1.text(100, -.40, 'to displace\nbuprenorphine', ha='center', va='top', fontsize=8.4, color=BUP)
a1.text(16, .72, 'about 40x more', ha='center', fontsize=9.5, color=ALERT)
a1.set_xscale('log'); a1.set_xlim(1.1, 300); a1.set_ylim(-1.5, 1.15)
a1.set_yticks([]); a1.set_xticks([10, 100]); a1.set_xticklabels(['10', '100'])
a1.set_xlabel('naloxone needed, nM\n(log scale)', fontsize=8.6, color=GREY)
a1.set_title('Reversal is harder', fontsize=9.6, color=INK, loc='left', pad=8)
bare(a1)

# --- fentanyl needed once the antagonism is overcome
a2.plot([1, 60], [0, 0], color=FAINT, lw=5, solid_capstyle='round', zorder=1)
a2.plot([1], [0], 'o', ms=10, color=GREY, mec='white', mew=2, zorder=3)
a2.plot([60], [0], 'o', ms=13, color=ALERT, mec='white', mew=2, zorder=3)
a2.text(1, .30, '1x', ha='center', fontsize=10, color=GREY)
a2.text(60, .30, '60x', ha='center', fontsize=11, color=ALERT, weight='bold')
a2.text(1, -.40, 'alone', ha='center', va='top', fontsize=8.4, color=GREY)
a2.text(60, -.40, 'after 2 hours\nof buprenorphine', ha='center', va='top', fontsize=8.4, color=ALERT)
a2.set_xscale('log'); a2.set_xlim(.55, 190); a2.set_ylim(-1.5, 1.15)
a2.set_yticks([]); a2.set_xticks([1, 10, 100]); a2.set_xticklabels(['1', '10', '100'])
a2.set_xlabel('fentanyl needed, multiples\n(log scale)', fontsize=8.6, color=GREY)
a2.set_title('Overcoming costs dose', fontsize=9.6, color=INK, loc='left', pad=8)
bare(a2)

# --- and the ceiling it can reach once overcome
a3.plot([50, 70], [0, 0], color=FAINT, lw=5, solid_capstyle='round', zorder=1)
a3.plot([70], [0], 'o', ms=10, color=GREY, mec='white', mew=2, zorder=3)
a3.plot([50], [0], 'o', ms=13, color=ALERT, mec='white', mew=2, zorder=3)
# The two values are only 20 points apart on a narrow panel, so the labels are
# pushed outwards rather than centred: centred, they ran together.
a3.text(73, .26, '70%', ha='left', fontsize=10, color=GREY)
a3.text(47, .26, '50%', ha='right', fontsize=11, color=ALERT, weight='bold')
a3.text(73, -.40, 'alone', ha='left', va='top', fontsize=8.4, color=GREY)
a3.text(47, -.40, 'after 2 hours\nof buprenorphine', ha='right', va='top',
        fontsize=8.4, color=ALERT)
a3.set_xlim(-4, 104); a3.set_ylim(-1.5, 1.15)
a3.set_yticks([]); a3.set_xticks([0, 50, 100])
a3.set_xlabel('most effect it can reach, %\n(linear: it is a fraction)',
              fontsize=8.6, color=GREY)
a3.set_title('And costs ceiling', fontsize=9.6, color=INK, loc='left', pad=8)
bare(a3)

title(f, 'Antagonism is not the same thing as safety',
      'Both right-hand panels are the 2-hour pretreatment case.',
      'The reversal figures come from binding experiments, not from people in '
      'an emergency.',
      'Displacement asymmetry across experiments runs 50 to 1000 fold.',
      path='no single external key: naloxone from Boas 1985, ceiling and potency from Wedemeyer 2025 | receipts: SOURCES.md R29')
f.subplots_adjust(left=.055, right=.985, top=0.828, bottom=0.355)
save(f, 'r29_cost_of_overcoming')
