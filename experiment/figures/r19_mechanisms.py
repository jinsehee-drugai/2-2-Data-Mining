"""R19. Three ways the pair can interact, and what each is worth. Form: flow.
Mechanism C is the one with no database record, and it is the one this report
measures. Its two branches point in opposite directions, which is the whole
reason "interaction" is not a synonym for "more harm".
2026-12-12: the canvas was 5.3in and the C row, the split header and the two
branch boxes were all competing for the same inch of it, so three blocks of text
printed on top of each other. The height is now set by what the figure holds.
Source: 연결_종합_20261211.md 제9부"""
from style2 import getthis, canvas, box, arrow, save, BUP, FENT, INK, GREY, FAINT, ALERT, PALE, WIDTH

H = 6.75
f, a = canvas(H)
a.text(3.5, H - .26, 'Two of the three mechanisms are listed in KPIC; the third is not',
       ha='center', fontsize=11.5, weight='bold', color=INK)

ROWS = [('A', 'Plasma exposure rises', 'both drugs use CYP3A4', 'listed in KPIC\n(for other drugs)', GREY),
        ('B', 'Central depression adds up', 'two depressants together', 'listed in KPIC\n(for other drugs)', GREY),
        ('C', 'Fentanyl effect falls', 'competition at the receptor,\nplus partial activation',
         '0 records\nin KPIC', ALERT)]
y = H - .92
for tag, head, how, status, c in ROWS:
    box(a, .20, y - .62, .50, .62, tag, c, PALE, 12, 'bold')
    a.text(.86, y - .14, head, fontsize=10.5, color=INK, weight='bold')
    a.text(.86, y - .40, how, fontsize=8.8, color=GREY, va='top', linespacing=1.45)
    a.text(6.80, y - .31, status, fontsize=8.8, color=c, ha='right',
           va='center', linespacing=1.45, weight='bold' if c is ALERT else 'normal')
    y -= .92

a.text(.20, 2.86, 'And mechanism C splits in two', fontsize=10, color=INK, weight='bold')
box(a, .20, 1.70, 3.08, 1.02,
    'Less pain relief\n\nharmful: treatment failure,\nwithdrawal in the emergency room',
    ALERT, '#FBEFF4', 9.2)
box(a, 3.62, 1.70, 3.08, 1.02,
    'Less respiratory depression\n\nbeneficial: this is what our\n18 paired records show',
    BUP, PALE, 9.2)
a.text(3.5, 1.46, 'The same mechanism is good for breathing and bad for pain. '
                 'One word cannot carry both.',
       ha='center', fontsize=9, color=INK)
a.text(3.5, 1.02, 'A measured example of the split: for oxycodone, respiration and '
                 'analgesia\npart at C50 36 against 619 ng/mL, about 1 to 17.',
       ha='center', va='center', fontsize=8.6, color=GREY, linespacing=1.5)
a.text(3.5, .50, 'That ratio belongs to oxycodone. It is not carried over to our pair.',
       ha='center', fontsize=8.6, color=ALERT)
getthis(f, 'no single external key: three mechanisms, each with its own sources | receipts: SOURCES.md R19')
save(f, 'r19_mechanisms')
