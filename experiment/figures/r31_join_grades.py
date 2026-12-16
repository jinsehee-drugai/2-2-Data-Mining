"""R31. Not every connection is equally strong, and one was refused.
Form: graded list plus a refusal panel.
The companion to R30: R30 shows WHERE the searches met, this shows WHAT each
join was made of and what happened when a join did not hold up.
The refused join is the strongest item here: two databases both said
"buprenorphine", the structure keys disagreed at one stereocentre, and the Ki
merge was withheld rather than taken.
Source: 배점2번_점검.md (Table 12 link identifiers, Figure 7 line grades);
        연결_종합_20261211.md 제16부; real_final/data/provenance.md:6-7"""
from matplotlib.patches import FancyBboxPatch, Rectangle
from style2 import getthis, canvas, save, wrap, BUP, FENT, INK, GREY, FAINT, ALERT, PALE, WIDTH

H = 6.95
f, a = canvas(H, foot=.56)
a.text(3.5, H - .24, 'Every join was graded, and one of them was refused',
       ha='center', fontsize=11.6, weight='bold', color=INK)

# ---- graded list -------------------------------------------------------
ROWS = [('INCB  ·  PubChem', 'full InChIKey', 'structure match', 0),
        ('ChEMBL', 'molecule and target ID, full structure key', 'structure match', 0),
        ('RCSB  ·  UniProt  ·  NCBI', 'ligand InChIKey + protein accession',
         'accession match', 0),
        ('KEGG', 'human gene ID, Ensembl correspondence', 'accession match', 0),
        ('Reactome', 'stable reaction ID + UniProt accession', 'accession match', 0),
        ('STRING', 'STRING protein ID, cross-checked to UniProt', 'accession match', 0),
        ('GEO  GSE174409', 'GSM sample, donor link, Ensembl ID', 'accession match', 0),
        ('CTD', 'gene symbol and MeSH condition ID', 'curated context', 1),
        ('Dryad  ·  Zenodo', 'participant, arm, visit, measurement window',
         'record match, ours', 0)]
a.text(.10, H - .58, 'What each source was joined with', fontsize=9.8,
       weight='bold', color=INK)
a.text(.10, H - .80, 'source', fontsize=8, color=GREY)
a.text(2.52, H - .80, 'key used', fontsize=8, color=GREY)
a.text(5.60, H - .80, 'grade', fontsize=8, color=GREY)
y = H - .98
for src, key, grade, g in ROWS:
    y -= .285
    c = BUP if g == 0 else GREY
    a.plot([.10, .42], [y + .09, y + .09], color=c, lw=2.2,
           ls='-' if g == 0 else (0, (3, 2)))
    a.text(.52, y + .09, src, va='center', fontsize=8.2, color=INK)
    a.text(2.52, y + .09, key, va='center', fontsize=8.2, color=GREY)
    a.text(5.60, y + .09, grade, va='center', fontsize=8.2, color=c)

a.text(.10, y - .22, 'Solid = an identifier or a structure matched. '
                     'Dashed = a curator wrote it down, not an identifier match.',
       fontsize=8.2, color=GREY)

# ---- the refusal -------------------------------------------------------
TOP = 3.00
a.add_patch(FancyBboxPatch((.10, 1.00), 6.80, TOP - 1.00, boxstyle='round,pad=.02',
                           facecolor='white', edgecolor=ALERT, lw=1.6))
a.text(.30, TOP - .26, 'The join that was refused', fontsize=10,
       weight='bold', color=ALERT)
a.text(.30, TOP - .52, 'BindingDB and ChEMBL both list Ki values labelled '
                       '"buprenorphine", and merging them would', fontsize=8.6, color=INK)
a.text(.30, TOP - .72, 'double the sample. But the structure keys disagree at one '
                       'stereocentre, so the two records', fontsize=8.6, color=INK)
a.text(.30, TOP - .92, 'are not the same molecule.', fontsize=8.6, color=INK)

a.add_patch(Rectangle((.42, 1.24), 1.46, .52, facecolor=PALE, edgecolor=BUP, lw=1.2))
a.text(1.15, 1.50, '102 records\nmatch the skeleton', ha='center', va='center',
       fontsize=8, color=INK, linespacing=1.4)
a.add_patch(Rectangle((2.22, 1.24), 1.46, .52, facecolor=PALE, edgecolor=BUP, lw=1.2))
a.text(2.95, 1.50, '70 also match\nthe stereochemistry', ha='center', va='center',
       fontsize=8, color=INK, linespacing=1.4)
a.add_patch(Rectangle((4.02, 1.24), 1.46, .52, facecolor='white', edgecolor=GREY,
                      lw=1.1, hatch='////'))
a.text(4.75, 1.50, '32 withheld', ha='center', va='center', fontsize=8, color=GREY,
       bbox=dict(facecolor='white', edgecolor='none', pad=2.5))
a.text(5.70, 1.50, 'only the 70\nwere used', va='center', fontsize=8.6,
       color=BUP, weight='bold', linespacing=1.4)
a.text(.30, 1.12, 'Merged they look 5.2x apart at mu; matched against matched, '
                  '1.07x. The 5.2x was withdrawn.',
       fontsize=8.2, color=ALERT, va='center')

a.text(.10, .74, wrap('Most work merges records that carry the same drug name. Testing '
                      'whether a join holds, and declining the one that did not, is '
                      'what answers "how did you connect them".'),
       fontsize=8.6, color=INK, va='top', linespacing=1.5)
a.text(.10, .26, wrap('The same test was applied to our own sources: the three clinical '
                      'papers are one trial, and are not counted as three.'),
       fontsize=8.2, color=GREY, va='top')
getthis(f, 'no single external key: this grades the joins the report actually made | receipts: SOURCES.md R31',
         also='one of the graded joins is the addicted-brain dataset')
save(f, 'r31_join_grades')
