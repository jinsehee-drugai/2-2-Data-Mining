"""R3 replaces G3. Same numbers, different form.
The claim is not "here are eight affinities" but "at mu the two drugs are the
same, and the whole difference lives at the other three receptors". Two near-equal
bars read as a failed comparison; a dumbbell makes the gap itself the finding.
Source: BindingDB, stereochemistry-matched records only (SOURCES.md G3)."""
import matplotlib.pyplot as plt
from style2 import save, title, dumbbell, legend_drugs, INK, GREY, WIDTH

ROWS = [('Mu',    1.5,  1.6,  None),
        ('Kappa', 0.71, 255,  None),
        ('Delta', 4.5,  570,  None),
        ('NOP',   77,   None, 'fentanyl: no record')]

def gap(b, ft):
    r = max(b, ft) / min(b, ft)
    return ('same', True) if r < 1.5 else (f'{r:,.0f}x apart', False)

f, ax = plt.subplots(figsize=(WIDTH, 4.24))
dumbbell(ax, ROWS, log=True, gap_label=gap)
ax.set_xlim(.35, 2400); ax.set_ylim(-.75, 3.95)
ax.set_xticks([1, 10, 100, 1000]); ax.set_xticklabels(['1', '10', '100', '1,000'])
ax.set_xlabel('Ki, nmol/L   (further right = binds less tightly)', fontsize=9, color=GREY)
legend_drugs(ax)
title(f, 'The two drugs meet at mu and separate everywhere else',
      'Stereochemistry-matched records only. Mu n=5 and n=15; kappa n=6 and n=5; '
      'delta n=4 and n=7.',
      'The single NOP record is one measurement, not an estimate.',
      path='BindingDB, same download, stereochemistry-matched records only | receipts: SOURCES.md R03')
f.subplots_adjust(left=.105, right=.985, top=0.816, bottom=0.287)
save(f, 'r03_receptor_dumbbell')
