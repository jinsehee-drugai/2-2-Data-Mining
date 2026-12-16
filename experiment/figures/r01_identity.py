"""R1. Identity and control status. Form: card table.
A classification is not a magnitude, so it gets no axis. Unchanged from G1 except
for the palette. Sources: real_final/data/identity.csv; 연결_종합_20261211.md 제2부;
2026-12-12: the footnote called the InChIKey suffix "the hinge of this report",
but the suffix was buried inside a 27-character string set at the smallest size
on the figure - the one thing the whole report turns on was the least visible
thing drawn. It now has a row of its own, at reading size.
pgkb_20261211/pgx_axis5_...md:164-169; real_final/data/provenance.md:9"""
from style2 import getthis, canvas, save, BUP, FENT, INK, GREY, PALE, WIDTH

ROWS = [('INCB IDS code', 'PB 006', 'NF 001', 1, 9.5),
        ('List and class', 'Green List\npsychotropic substance',
         'Yellow List\nnarcotic drug', 2, 9.5),
        ('Schedule', 'III', 'I', 1, 9.5),
        ('Source PDF page', 'p. 9', 'p. 5', 1, 9.5),
        ('Structure keys',
         'CAS 52485-79-7\nPubChem CID 644073\nRMRJXGBAOAMLHD-IHFGGWKQSA-N',
         'CAS 437-38-7\nPubChem CID 3345\nPJMPHNIQZUBGLI-UHFFFAOYSA-N', 3, 8.0),
        ('InChIKey suffix\n(the hinge)',
         'IHFGGWKQSA\nstereochemistry is encoded',
         'UHFFFAOYSA\nno stereocentre at all', 2, 10.5),
        ('ATC codes', 'N02AE01  analgesic\nN07BC01  drug dependence',
         'N01AH01  anaesthetic\nN02AB03  analgesic', 2, 9.5),
        ('Cross-checked by',
         'PubChem CID\nFDA UNII 40D3SCR4GZ\nIUPHAR ligand 1670',
         'PubChem CID\nINCB Yellow List\nATC N01AH01', 3, 9.5)]
UNIT = {1: .44, 2: .66, 3: .90}
H = 7.75
f, a = canvas(H, foot=.56)
a.text(3.5, H - .24, 'Both convention lists are represented, by one drug each',
       ha='center', fontsize=12, weight='bold', color=INK)
a.text(2.74, H - .66, 'Buprenorphine', ha='center', fontsize=10.5, color=BUP, weight='bold')
a.text(5.30, H - .66, 'Fentanyl', ha='center', fontsize=10.5, color=FENT, weight='bold')
y = H - .86
for label, lb, rb, u, fs in ROWS:
    h = UNIT[u]; y -= h + .13
    a.text(.12, y + h / 2, label, va='center', fontsize=9, color=GREY)
    for cx, txt, c in ((2.74, lb, BUP), (5.30, rb, FENT)):
        a.add_patch(__import__('matplotlib').patches.FancyBboxPatch(
            (cx - 1.14, y), 2.28, h, boxstyle='round,pad=.015',
            facecolor=PALE, edgecolor=c, lw=1.1))
        a.text(cx, y + h / 2, txt, ha='center', va='center', fontsize=fs,
               color=INK, linespacing=1.45)
a.text(3.5, .30, 'One is scheduled for dependence treatment, the other as a narcotic. '
                 'The same pair, two regimes.',
       ha='center', fontsize=9, color=INK)
a.text(3.5, .09, 'Buprenorphine has stereochemistry and fentanyl has none. Every '
                 'structure join in this report turns on that.',
       ha='center', fontsize=8.6, color=GREY)
getthis(f, 'PubChem CID 644073 and 3345; FDA UNII 40D3SCR4GZ; IUPHAR ligand 1670 | receipts: SOURCES.md R01',
         also='buprenorphine is classed as a dependence treatment')
save(f, 'r01_identity')
