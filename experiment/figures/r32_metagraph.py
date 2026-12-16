"""R32. The map of the join, drawn the way this field draws it: a metagraph.
A metagraph is a map of KINDS of thing and KINDS of link, not of individual
records. Hetionet's Figure 1A is the reference form.
The point the shape makes: the gene sits in the middle, and the two kinds of
line are different. One kind says "these two records are the same thing"
(identity). The other says "this thing affects that thing" (relationship).
Only the first kind is a database join; the second is a claim that needs
evidence. Keeping them apart is the whole discipline.
Source: 배점2번_점검.md Table 12; 연결_종합_20261211.md 제1·2·8부;
        PROJECT_STATUS.md:391"""
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from style2 import getthis, canvas, save, BUP, FENT, INK, GREY, FAINT, PALE

H = 7.05
f, a = canvas(H, foot=.56)
a.text(3.5, H - .22, 'The map of the join: what kind of thing, and what kind of link',
       ha='center', fontsize=11.4, weight='bold', color=INK)

def node(cx, cy, w, h, kind, dbs, key, edge=INK, lw=1.3, fill=PALE):
    a.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                               boxstyle='round,pad=.02', facecolor=fill,
                               edgecolor=edge, lw=lw))
    a.text(cx, cy + h / 2 - .19, kind, ha='center', fontsize=9, weight='bold', color=INK)
    a.text(cx, cy, dbs, ha='center', fontsize=7.4, color=GREY)
    a.text(cx, cy - h / 2 + .17, key, ha='center', fontsize=7, color=BUP, style='italic')

HUB = (3.50, 4.32)
node(*HUB, 1.72, 1.02, 'GENE', 'NCBI Gene · CTD · Ensembl',
     'same gene: NCBI GeneID', INK, 2.0, 'white')
node(1.25, 5.87, 2.08, .86, 'Compound', 'PubChem · INCB · ChEMBL · DrugBank',
     'same molecule: full InChIKey')
node(5.78, 5.87, 2.08, .86, 'Condition', 'MeSH · CTD',
     'same condition: MeSH ID', INK, 1.5)   # not ALERT: see note above
node(6.06, 4.06, 1.72, .86, 'Pathway', 'KEGG · Reactome · STRING',
     'same pathway: stable ID')
node(5.22, 2.34, 1.98, .86, 'Expression', 'GEO  GSE174409',
     'same sample: GSM')
node(1.84, 2.34, 1.98, .86, 'Protein', 'UniProt · RCSB PDB',
     'same protein: accession')
node(0.98, 4.06, 1.72, .86, 'Our measurements', 'Dryad · Zenodo',
     'same person: visit')

def link(p0, p1, label, solid=True, dx=0, dy=0):
    # solid: True | False (curated) | 'ours' (our study's own link)
    style = {True: (INK, 1.6, '-'),
             False: (GREY, 1.3, (0, (3, 2))),
             'ours': (BUP, 1.4, (0, (1, 1.8)))}[solid]
    c, lw, ls = style
    a.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-', lw=lw, color=c, ls=ls,
                                shrinkA=0, shrinkB=0, capstyle='round'))
    mx, my = (p0[0] + p1[0]) / 2 + dx, (p0[1] + p1[1]) / 2 + dy
    a.text(mx, my, label, ha='center', va='center', fontsize=6.9, color=c,
           linespacing=1.35,
           bbox=dict(facecolor='white', edgecolor='none', pad=1.6))

link((2.80, 4.83), (2.00, 5.44), 'affects\n(curated)', False)
link((4.20, 4.83), (5.00, 5.44), 'affects\n(curated)', False)
link((4.36, 4.27), (5.20, 4.12), 'GeneID\n→ hsa number', True)
link((4.10, 3.81), (4.90, 2.77), 'symbol\n→ Ensembl ID', True, .22)
link((2.90, 3.81), (2.20, 2.77), 'GeneID\n→ UniProt', True, -.20)
# Not a crosswalk and not a curated claim: our records and the compound
# record are not the same thing, and no curator wrote this - we did, by giving
# the drug. Drawing it solid broke the map's own key, so it gets a third kind.
link((1.10, 5.44), (1.05, 4.49), 'the drug\nwe gave', 'ours')

a.plot([.08, 6.92], [1.42, 1.42], color=FAINT, lw=1)
a.add_patch(FancyArrowPatch((.20, 1.20), (.72, 1.20), arrowstyle='-', lw=1.6, color=INK))
a.text(.84, 1.20, 'an identifier crosswalk: the two records are the same thing',
       va='center', fontsize=8.4, color=INK)
a.add_patch(FancyArrowPatch((.20, .96), (.72, .96), arrowstyle='-', lw=1.3,
                            color=GREY, ls=(0, (3, 2))))
a.text(.84, .96, 'a curated claim: one thing affects another, written down by a curator',
       va='center', fontsize=8.4, color=GREY)
a.add_patch(FancyArrowPatch((.20, .72), (.72, .72), arrowstyle='-', lw=1.4,
                            color=BUP, ls=(0, (1, 1.8)), capstyle='round'))
a.text(.84, .72, 'our own study: the compound we gave. Not a crosswalk, and no '
                 'curator wrote it', va='center', fontsize=8.4, color=BUP)
a.text(.08, .40, 'Only the solid lines are database joins. The dashed lines are the '
                 'findings, and they carry the uncertainty.', fontsize=8.4, color=INK)
a.text(.08, .14, 'Every box lists the key that makes its own databases agree. '
                 'Every line lists the key that crosses between boxes.',
       fontsize=8.2, color=GREY)
getthis(f, 'the gene-to-gene join is NCBI GeneID; the drug-to-gene join is CTD curation | receipts: SOURCES.md R32',
         also='the expression node is addicted-brain tissue')
save(f, 'r32_metagraph')
