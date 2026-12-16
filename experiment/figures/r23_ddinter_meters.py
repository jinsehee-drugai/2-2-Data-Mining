"""R23. "Major" against its denominators. Form: meter list.
Bars on a shared axis invite the reader to compare 16.6 with 29.7 as if they came
from one population, and hide the denominators, which are why the figure exists.
Source: 16-2 (13); mixture_tox_scan_20261210/RESULT.md"""
import matplotlib.pyplot as plt
from style2 import save, title, meter_list, BUP, FENT, INK, GREY, WIDTH

f, ax = plt.subplots(figsize=(WIDTH, 3.94))
ax.set_xlim(0, 1); ax.set_ylim(-1.0, 3.05)
meter_list(ax, [('All pairs in DDInter', 39082, 234981, GREY),
                ('Pairs involving buprenorphine', 188, 675, BUP),
                ('Pairs involving fentanyl', 242, 814, FENT)], x0=.015, xw=.56)
ax.text(.015, -.32, 'Our pair is one of the 39,082 entries graded Major.',
        fontsize=10, color=INK)
ax.text(.015, -.60, 'Both drugs sit near 30%, against 16.6% across the database. '
                    'Writing "graded Major"\nwithout this comparison would overstate it.',
        fontsize=8.8, color=GREY, va='top', linespacing=1.5)
title(f, '"Major" means less once each denominator is shown',
      path='DDInter, 234,981 interacting pairs | receipts: SOURCES.md R23')
f.subplots_adjust(left=.015, right=.985, top=0.895, bottom=0.114)
save(f, 'r23_ddinter_meters')
