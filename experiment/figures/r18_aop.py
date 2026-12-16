"""R18. The published chain for our receptor: both branches, where it stops, and
what it shares. Form: a diamond, because the pathway genuinely forks and then
rejoins - AOP 233 goes by potassium, AOP 234 by calcium, and both land on the
same outcome. Drawing it as one line would be a drawing convenience, not the
record.

2026-12-12, second correction. The first version drew four boxes and called the
first one a key event. The record says otherwise, and the difference is not
cosmetic: 1425 is the MOLECULAR INITIATING EVENT, the protein the drug meets
first, which is the one position in an AOP that names a drug target. Two events
were also missing - KE 763 in AOP 233 and KE 1430 in AOP 234 - because the two
branch steps had been collapsed into a single box. Seven events exist; four were
drawn. Titles are now the registered titles, not paraphrases.

2026-12-13, third correction (F11). Until now this figure drew the arrows bare:
no relationship number, no grade. The report said that field was empty. It was
not empty - it had not been opened. The grade does not hang on the relationship
record; it hangs on a per-AOP assessment node, which is a different URI, and
querying that returns a value for every one of the eight. So every arrow now
carries its KER number and its evidence level, and the two that the record calls
non-adjacent are drawn dashed rather than solid.

What the grades must NOT be read as. All eight come back 'high evidence level',
and that is about THE CHAIN TO ANALGESIA. The adverse outcome in both pathways
is AO 1428, pain relief. Respiratory depression is not a key event anywhere in
AOP-Wiki, so a high grade on this chain says nothing about breathing, and the
figure says so where the grades are printed. Two further things keep the grades
in proportion: quantitative understanding is 'not specified' on all eight, so
nothing here is calibrated; and neither AOP carries any has_oecd_status
predicate, so neither has been through the OECD review that AOP 10 has.

Positive control. AOP 10 was queried the same way and splits 4 high / 1
moderate, which is how we know a uniform 'high' here is the record and not an
artefact of the query.

Source: aop_ker_evidence_20261213/ - RESULTS.json, CODE_LABELS.json, RECEIPTS.json
        (10 requests, 0 failed, 2026-12-13). Arrow endpoints and grades are read
        at draw time from data/network_scope/ker_evidence.json, which is built
        from those receipts plus raw_ker/aop233_ker_props.json and
        aop234_ker_props.json, so no grade in this figure is typed by hand.
        Event order: aop_lincs_recheck_20261212/raw_order/*.json (HTTP 200).
        Our own values: SOURCES.md R18."""
import json, os
from style2 import getthis, canvas, box, arrow, save, BUP, INK, GREY, FAINT, ALERT, PALE, WIDTH
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
for c in ['../../data/network_scope/', '../../../github_submission_01/reproduce/data/network_scope/']:
    if os.path.isfile(os.path.join(HERE, c, 'ker_evidence.json')):
        KERF = os.path.join(HERE, c, 'ker_evidence.json'); break
else:
    raise SystemExit('ker_evidence.json not found')
KE = json.load(open(KERF, encoding='utf-8'))
CODES = KE['codes']


def lab(code, alt=False):
    """The human label for an AOPO code, as the endpoint returned it."""
    rec = CODES[code]
    key = 'altLabel' if alt else 'label'
    return rec[key][0] if isinstance(rec, dict) else rec


# every assessment, keyed by the arrow it sits on
LINK = {}
for aop in ('233', '234'):
    for r in KE[aop]:
        LINK[(aop, r['from'], r['to'])] = r

GRADES = {r['evidence'] for r in KE['233'] + KE['234']}
QUANTS = {r['quant'] for r in KE['233'] + KE['234']}
NADJ = [r for r in KE['233'] + KE['234'] if lab(r['adjacency']) == 'non-adjacent']
assert len(LINK) == 8 and len(GRADES) == 1 and len(QUANTS) == 1

H = 9.80
f, a = canvas(H)
a.text(3.5, H - .24, 'The published chain for our receptor forks, rejoins, and ends at pain relief',
       ha='center', fontsize=11.6, weight='bold', color=INK)
a.text(3.5, H - .52, 'Of 604 adverse outcome pathways, exactly two begin at this receptor. '
                     'Both end in the same place.',
       ha='center', fontsize=8.8, color=GREY)

W, PITCH, BH = 1.20, 1.435, .62
X = [.03 + i * PITCH for i in range(5)]
C = [x + W / 2 for x in X]
MID, UP, DN = 7.82, 8.32, 7.32

box(a, X[0], MID, W, BH, 'MIE 1425\nMu Opioid\nReceptor Agonism', BUP, PALE, 7.6)
box(a, X[1], MID, W, BH, 'KE 1426\nRelease of\nG Proteins', BUP, PALE, 7.6)
box(a, X[2], UP, W, BH, 'KE 1427\nOpening of GIRK\nK channels', BUP, PALE, 7.6)
box(a, X[3], UP, W, BH, 'KE 763\nHyperpolarisation,\nneuron', BUP, PALE, 7.6)
box(a, X[2], DN, W, BH, 'KE 1429\nInhibition of\nN-type Ca channels', BUP, PALE, 7.6)
box(a, X[4], MID, W, BH, 'AO 1428\nAnalgesia', ALERT, PALE, 8.4)
box(a, X[3], DN, W, BH, 'KE 1430\nInhibition of neuro-\ntransmitter release', BUP, PALE, 7.4)

# ---- every arrow carries the number of the relationship drawn on it ----
# the last number is where along the arrow the label sits, chosen so that no
# label lands on the edge of the box the arrow points at
SEG = [('233', '1425', '1426', X[0] + W, MID + BH / 2, X[1], MID + BH / 2, .40),
       ('233', '1426', '1427', X[1] + W, MID + BH / 2, X[2], UP + BH / 2, .58),
       ('234', '1426', '1429', X[1] + W, MID + BH / 2, X[2], DN + BH / 2, .58),
       ('233', '1427', '763',  X[2] + W, UP + BH / 2, X[3], UP + BH / 2, .40),
       ('234', '1429', '1430', X[2] + W, DN + BH / 2, X[3], DN + BH / 2, .40),
       ('233', '763',  '1428', X[3] + W, UP + BH / 2, X[4], MID + BH / 2, .34),
       ('234', '1430', '1428', X[3] + W, DN + BH / 2, X[4], MID + BH / 2, .34)]
for aop, fr, to, x1, y1, x2, y2, t in SEG:
    r = LINK[(aop, fr, to)]
    adj = lab(r['adjacency']) == 'adjacent'
    arrow(a, x1, y1, x2, y2, BUP, '-' if adj else (0, (3, 2)))
    a.text(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t + .055, r['ker'], ha='center',
           va='bottom', fontsize=6.4, color=GREY if adj else ALERT, weight='bold')

a.text(C[4], UP + BH / 2, 'AOP 233\npotassium branch', ha='center', va='center',
       fontsize=7.8, color=GREY, style='italic', linespacing=1.5)
a.text(C[4], DN + BH / 2, 'AOP 234\ncalcium branch', ha='center', va='center',
       fontsize=7.8, color=GREY, style='italic', linespacing=1.5)

NOTES = [(C[0], MID - .10, 'top', 'OPRM1 unchanged\nFDR 0.530\nKi 1.5 vs 1.6'),
         (C[1], MID - .10, 'top', '9 genes checked\nonly GNB2 moved\nFDR 0.041'),
         (C[2], UP + BH + .06, 'bottom', 'KCNJ3 / 6 / 9 unchanged'),
         (C[3], UP + BH + .06, 'bottom', 'no gene checked here'),
         (C[2], DN - .10, 'top', 'CACNA1B unchanged'),
         (C[3], DN - .10, 'top', 'no gene checked here')]
for x, y, va, s_ in NOTES:
    a.text(x, y, s_, ha='center', va=va, fontsize=7.4, color=GREY, linespacing=1.5)

a.text(3.5, 6.80, 'AOP-Wiki registers no gene on any of these seven events, though 473 of its '
                  '1,611 key events carry one.', ha='center', fontsize=7.8, color=ALERT)
a.text(3.5, 6.65, 'The genes above are placed by reading the event titles. That is our mapping, '
                  'not a record in the database.', ha='center', fontsize=7.8, color=ALERT)

# ---- what the record says about each of those arrows -----------------------
TY = 6.44
a.text(.03, TY, 'What the record says about each arrow', fontsize=9.0, weight='bold', color=INK,
       va='top')
a.text(3.02, TY - .02, 'eight assessments, seven relationships - 1563 is assessed twice',
       fontsize=6.9, color=GREY, va='top')
COLX = [.06, .62, 1.52, 2.90, 4.12, 5.30]
HEAD = ['KER', 'pathway', 'the step it covers', 'evidence', 'adjacency',
        'quantitative understanding']
yy = TY - .26
for cx, h in zip(COLX, HEAD):
    a.text(cx, yy, h, fontsize=7.0, color=GREY, va='top', style='italic')
a.plot([.03, WIDTH - .03], [yy - .13, yy - .13], lw=.9, color=FAINT)
yy -= .25
for aop in ('233', '234'):
    for r in KE[aop]:
        adj = lab(r['adjacency']) == 'adjacent'
        cells = [r['ker'], 'AOP ' + aop,
                 '%s %s %s' % (r['from'], '\u2192', r['to']),
                 lab(r['evidence']), lab(r['adjacency']), lab(r['quant'], alt=True).lower()]
        for i, (cx, t) in enumerate(zip(COLX, cells)):
            col = INK if i == 0 else (ALERT if (i == 4 and not adj) else GREY)
            a.text(cx, yy, t, fontsize=7.0, color=col, va='top',
                   weight='bold' if i == 0 else 'normal')
        yy -= .125
    yy -= .04
# ---- what the grades do and do not say -------------------------------------
GY = 3.78
a.add_patch(FancyBboxPatch((.03, GY), WIDTH - .06, 1.04, boxstyle='round,pad=.015',
                           facecolor='white', edgecolor=ALERT, lw=1.3))
a.text(.18, GY + .87, 'All eight read %s. That grade is about the chain above, '
                      'which ends at pain relief.'
       % lab(sorted(GRADES)[0]), fontsize=8.0, color=ALERT, weight='bold', va='center')
a.text(.18, GY + .66, 'It is not a grade for breathing. Respiratory depression is not a key '
                      'event anywhere in AOP-Wiki, so no link in this',
       fontsize=8.0, color=INK, va='center')
a.text(.18, GY + .48, 'chain was ever assessed against it. A high grade here cannot make '
                      'the respiratory claim stronger.',
       fontsize=8.0, color=INK, va='center')
a.text(.18, GY + .28, 'Two things hold it down further: quantitative understanding is '
                      '%s on all eight, so nothing is calibrated;'
       % lab(sorted(QUANTS)[0], alt=True).lower(), fontsize=7.8, color=GREY, va='center')
a.text(.18, GY + .11, 'and neither AOP carries any OECD status - 53 properties each, none '
                      'of them has_oecd_status, where AOP 10 is endorsed.',
       fontsize=7.8, color=GREY, va='center')

a.text(3.5, 3.64, 'Positive control: AOP 10, queried the same way, splits 4 high / 1 moderate, '
                  'so a uniform high here is the record, not the query.',
       ha='center', fontsize=7.6, color=GREY)

# --- the AOP network: five of these seven events are recorded elsewhere ---
TIE = 3.50
L, R = C[1] - .52, C[3] + .52
a.plot([L, R], [TIE, TIE], lw=1.2, color=GREY, linestyle=(0, (3, 2)), zorder=1)
for xx in (L, R):
    a.plot([xx, xx], [TIE - .13, TIE], lw=1.2, color=GREY, linestyle=(0, (3, 2)))
a.text((L + R) / 2, TIE - .15, '5 of these 7 events are also recorded in other pathways',
       ha='center', va='top', fontsize=8.6, color=INK)

NB = [('AOP 235', 'serotonin 1A receptor agonism\nantidepressant activity, K channel branch', BUP),
      ('AOP 236', 'serotonin 1A receptor agonism\nantidepressant activity, Ca channel branch', BUP),
      ('AOP 113', 'glutamate-gated chloride channel\nacute mortality', GREY)]
y = 3.04
for tag, what, col in NB:
    a.add_patch(FancyBboxPatch((1.00, y - .17), .96, .34, boxstyle='round,pad=.012',
                               facecolor='white', edgecolor=col, lw=1.1))
    a.text(1.48, y, tag, ha='center', va='center', fontsize=8.2, color=INK, weight='bold')
    a.text(2.10, y, what, va='center', fontsize=7.8, color=col, linespacing=1.45)
    y -= .44

a.text(3.5, 1.84, 'The two neighbours share the transducer steps, not the receptor. '
                  'None of them carries a registered stressor,',
       ha='center', fontsize=8.4, color=GREY)
a.text(3.5, 1.66, 'so compounds cannot be counted on a shared node here. '
                  'Shared transducers are not a drug interaction.',
       ha='center', fontsize=8.4, color=GREY)

# --- and the endpoint the framework never reaches ---
a.add_patch(FancyBboxPatch((2.15, .62), 3.20, .70, boxstyle='round,pad=.015',
                           facecolor='white', edgecolor=ALERT, lw=1.4, linestyle='--'))
a.text(3.75, .97, 'Respiratory depression\nnot a key event anywhere in AOP-Wiki',
       ha='center', va='center', fontsize=9.2, color=ALERT, weight='bold', linespacing=1.4)
a.add_patch(FancyBboxPatch((3.70, 1.36), .10, .24, boxstyle='round,pad=0',
                           facecolor='white', edgecolor=ALERT, lw=1.3, linestyle=(0, (2, 2))))
a.text(3.96, 1.48, 'the gap this report sits in', fontsize=8.4, color=ALERT, va='center')
a.text(3.5, .44, 'Four of the seven events were filled with our own measurement, '
                 'and three of the four came back unchanged.',
       ha='center', fontsize=8.8, color=INK)
a.text(3.5, .22, 'The chain stops before breathing, so the respiratory claim rests '
                 'on measurement rather than on this pathway.',
       ha='center', fontsize=8.6, color=GREY)
getthis(f, 'AOP-Wiki SPARQL: events 2026-12-12, grades 2026-12-13 | '
           'data/network_scope/ker_evidence.json')
save(f, 'r18_aop')
