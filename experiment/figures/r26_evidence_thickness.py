"""R26. The chain is not equally thick at every link. Form: line weight as the
quantity. Nothing else in the set encodes a quantity this way, so this figure is
recognisable as "how much do we trust each step".
2026-12-12: the bottom row used the fentanyl orange to mean "our own data", a
second meaning for that colour. This figure is about how well supported each
link is, not about which drug, so no line carries a drug colour now - thickness
alone does the work, and it already separates the thin link by nine to one. The
caption also said "amount of evidence", which put papers, binding records and a
crystal structure on one scale; it now says what is actually being counted.
Source: 연결_종합_20261211.md 제6부"""
import matplotlib.pyplot as plt
from style2 import save, title, INK, GREY, ALERT, WIDTH

ROWS = [('Both drugs are linked to\nrespiratory failure', 'drug  ->  harm',
         'fentanyl 19 papers\nbuprenorphine 7 papers', 26, INK),
        ('Both drugs bind OPRM1', 'drug  ->  gene',
         'Ki records n=5 and n=15\nPDB structure 8EF5', 20, INK),
        ('OPRM1 is linked to\nrespiratory failure', 'gene  ->  harm',
         'one paper', 1, INK),
        ('What we measured ourselves', 'our data',
         '18 paired ventilation\nrecords', 18, INK)]
f, ax = plt.subplots(figsize=(WIDTH, 4.74))
for i, (claim, link, basis, thick, c) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    ax.plot([.30, .62], [y, y], color=c, lw=1.2 + thick * .52, solid_capstyle='butt')
    ax.text(.285, y, claim, ha='right', va='center', fontsize=9, color=INK, linespacing=1.4)
    ax.text(.46, y + .40, link, ha='center', va='bottom', fontsize=8.2, color=GREY)
    ax.text(.645, y, basis, ha='left', va='center', fontsize=9,
            color=ALERT if thick == 1 else INK, linespacing=1.4)
    # Thickness separates 1 from 20; it cannot separate 26 from 18, so the
    # count is printed on the line rather than left to the eye.
    ax.text(.46, y, str(thick), ha='center', va='center', fontsize=10,
            color='white' if thick > 3 else ALERT, weight='bold')
ax.set_xlim(0, 1); ax.set_ylim(-1.05, 3.75); ax.axis('off')
ax.text(.46, -.62, 'the number on each line is how many source items stand behind it '
                   '(papers, records, structures);\nthickness follows it, but only the '
                   'thin one is meant to be read by eye',
        ha='center', va='center', fontsize=8.5, color=GREY, linespacing=1.5)
title(f, 'The thinnest link is the one from the gene to the harm',
      'The conclusion about breathing rests on the first and the last link, '
      'not on the third.',
      'The third is used only as the connector of the shared-gene set, and its '
      'single paper is always named.',
      path='no single external key: this counts the sources behind each link | receipts: SOURCES.md R26')
f.subplots_adjust(left=.02, right=.98, top=0.884, bottom=0.216)
save(f, 'r26_evidence_thickness')
