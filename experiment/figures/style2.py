"""Shared style AND a small vocabulary of forms.

Two fixes over the first attempt (style.py):

 1. Colour was re-stepped against the palette validator. The old blue failed the
    chroma floor (it read grey) and the old status red sat at dE 11.8 from the
    fentanyl orange in NORMAL vision, below the 15 floor - that is, hard to tell
    apart even with full colour vision. That is why red looked like "fentanyl".
       node scripts/validate_palette.js "#1A74A8,#C2600F,#99235C" --mode light
       -> all checks pass

 2. Each colour now carries exactly one meaning, and each KIND OF CLAIM gets its
    own shape. A reader should be able to tell what a figure is doing before
    reading a word of it:

       dumbbell   two drugs on one scale; the gap is the finding
       meter_list several ratios, each against its own denominator
       unit_field a count drawn at the size of the search (negative results)
       unit_icons small counts where the denominator must stay visible
       ranked     a real magnitude comparison (the only place bars belong)
       lollipop   signed magnitude against zero
       flow       a chain, a mechanism, an order
       card_table identity and classification

Withheld or discarded values never get a colour: they are drawn hollow with a
hatch, because colour is reserved for things the figure actually counts."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parent / 'out'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10.5})

BUP   = '#1A74A8'   # buprenorphine - identity only
FENT  = '#C2600F'   # fentanyl      - identity only
INK   = '#172F40'   # every piece of text
GREY  = '#6D8190'   # context, the whole, the denominator
FAINT = '#C9D4DB'   # empty track, untested, unlit
VIOLET= '#6A4C93'   # a fourth category when four are needed, and only then.
                    # The source sheets group 33 resources four ways; variant
                    # and record were INK and GREY, the same hue two steps
                    # apart in lightness, and nobody could tell them apart.
                    # Violet is darker than BUP (L* 38 against 45), so it
                    # still separates if the hue itself is lost.
ALERT = '#99235C'   # one meaning only: a threshold or a zero that matters
PALE  = '#F2F6F8'
WIDTH = 7.0


# ---------------------------------------------------------------- canvas
STRIP = .34   # inches reserved at the foot for the GET THIS line


def canvas(h, foot=STRIP):
    # h stays the height of the DRAWING. The strip is added below it, so adding
    # the reproduction line never squeezed any figure's contents. A figure that
    # also carries the psychiatric tag passes a taller foot; nothing else moves.
    f, a = plt.subplots(figsize=(WIDTH, h + foot))
    f.subplots_adjust(left=.015, right=.985,
                      top=(.99 * h + foot) / (h + foot),
                      bottom=(.015 * h + foot) / (h + foot))
    a.set(xlim=(0, WIDTH), ylim=(0, h)); a.axis('off')
    return f, a


def bare(ax):
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color(FAINT)
    ax.tick_params(length=0, labelsize=9.5, colors=INK)


def getthis(f, path, also=None):
    """The reproduction path, lowest line on the figure.

    `also` marks a figure that is doing a second job - carrying the psychiatric
    axis as well as its own. Ten figures already stood on addicted-brain tissue
    or on withdrawal and none of them said so, which is the same defect the form
    audit caught nine times: the claim living outside the figure. The tag is a
    line, not a redraw.

    Separate from title() because a third of these figures draw their own
    headline on a full-canvas axes and never call it. Same place, same size,
    whichever route a figure took, so the line reads as one habit.
    """
    f.text(.5, .026, 'GET THIS   ' + path, ha='center', fontsize=7.1, color=GREY)
    if also:
        f.text(.5, .066, 'ALSO THE PSYCHIATRIC AXIS   ' + also, ha='center',
               fontsize=7.4, color=ALERT, weight='bold')


def title(f, main, *notes, y=.985, path=None, also=None):
    """Headline, then notes, then - lowest of all - the reproduction path.

    `path` is how a stranger gets this figure's numbers WITHOUT this repository:
    the database and the exact key, or the PMID, or the script and the data file
    when the number is our own measurement. It is deliberately ASCII and
    deliberately external; the internal receipt lives in SOURCES.md, which the
    line points at second. A path nobody outside can walk is not a path.
    """
    f.suptitle(main, fontsize=11.6, weight='bold', color=INK, y=y)
    # Notes stack UPWARD from a fixed bottom, so a third note lands inside the
    # canvas instead of under it. The original laid them downward from a fixed
    # top, which silently put note 3 off the page.
    # Spacing is .052: at .045 the overlap check found consecutive lines
    # touching, which is why they read as one grey block, not two sentences.
    base = .030
    if path:
        getthis(f, path, also)
        base = (.066 if also else .030) + .046
    for i, n in enumerate(notes):
        f.text(.5, base + (len(notes) - 1 - i) * .052, n, ha='center',
               fontsize=8.8, color=INK if i == 0 else GREY)


# ---------------------------------------------------------------- forms
def dumbbell(ax, rows, log=False, gap_label=None):
    """rows: (name, buprenorphine value, fentanyl value or None, note or None).
    The connecting line is the point: its length is the claim."""
    for i, (name, b, ft, note) in enumerate(rows):
        y = len(rows) - 1 - i
        if ft is not None:
            ax.plot([b, ft], [y, y], color=FAINT, lw=5,
                    solid_capstyle='round', zorder=1)
            if gap_label:
                mid = (b * ft) ** .5 if log else (b + ft) / 2
                lab, strong = gap_label(b, ft)
                ax.text(mid, y + .30, lab, ha='center', fontsize=9,
                        color=INK if strong else GREY,
                        weight='bold' if strong else 'normal')
            ax.plot([ft], [y], 'o', ms=12, color=FENT, mec='white', mew=2, zorder=3)
        if b is not None:
            ax.plot([b], [y], 'o', ms=12, color=BUP, mec='white', mew=2, zorder=3)
        if note:
            ax.annotate(note, xy=(0, y), xytext=(4, 0), textcoords='offset points',
                        xycoords=('axes fraction', 'data'),
                        va='center', fontsize=9, color=GREY)
    if log:
        ax.set_xscale('log')
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=10.5, color=INK)
    bare(ax)
    ax.grid(axis='x', color=FAINT, lw=.6, alpha=.6); ax.set_axisbelow(True)


def legend_drugs(ax, loc='upper left', anchor=(0, 1.16), labels=('buprenorphine', 'fentanyl')):
    ax.plot([], [], 'o', ms=10, color=BUP, label=labels[0])
    ax.plot([], [], 'o', ms=10, color=FENT, label=labels[1])
    ax.legend(loc=loc, bbox_to_anchor=anchor, ncol=2, frameon=False,
              fontsize=9.5, handletextpad=.4, columnspacing=1.6)


def meter_list(ax, rows, x0=.015, xw=.60, row_h=1.0, label_fs=10):
    """rows: (name, part, whole, colour). Each bar carries its OWN denominator,
    printed beside it, so two ratios are never silently pooled."""
    for i, (name, part, whole, c) in enumerate(rows):
        y = (len(rows) - 1 - i) * row_h
        frac = part / whole if whole else 0
        ax.text(x0, y + .40, name, fontsize=label_fs, color=INK)
        ax.add_patch(FancyBboxPatch((x0, y + .04), xw, .20,
                                    boxstyle='round,pad=0,rounding_size=.02',
                                    facecolor=FAINT, lw=0))
        if frac > 0:
            ax.add_patch(FancyBboxPatch((x0, y + .04), max(xw * frac, .006), .20,
                                        boxstyle='round,pad=0,rounding_size=.02',
                                        facecolor=c, lw=0))
        ax.text(x0 + xw + .028, y + .145, f'{frac*100:.1f}%', fontsize=11.5,
                weight='bold', color=INK, va='center')
        ax.text(x0 + xw + .125, y + .145, f'{part:,} of {whole:,}', fontsize=9.5,
                color=GREY, va='center')
    ax.axis('off')


def unit_field(ax, total, lit, cols=38, s=.148, g=.035, lit_c=None, y0=0.):
    """One square per counted item. Position carries no quantity: only the counts
    are real. Returns (width, height) so the caller can place text around it."""
    lit_c = lit_c or BUP
    rows = (total + cols - 1) // cols
    for i in range(total):
        r, c = divmod(i, cols)
        ax.add_patch(Rectangle((c * (s + g), y0 + (rows - 1 - r) * (s + g)), s, s,
                               facecolor=lit_c if i < lit else FAINT, lw=0))
    return cols * (s + g) - g, rows * (s + g) - g


def unit_icons(ax, x, y, n, k, c, s=.17, g=.075, per_row=10):
    """k filled of n. For small denominators, where '5 of 6' must stay countable
    and a percentage alone would hide how few people it rests on."""
    for i in range(n):
        r, cc = divmod(i, per_row)
        ax.add_patch(Rectangle((x + cc * (s + g), y - r * (s + g * 1.6)), s, s,
                               facecolor=c if i < k else 'white',
                               edgecolor=c if i < k else FAINT, lw=1.3))
    return x + min(n, per_row) * (s + g)


def ranked(ax, names, vals, colour, horizontal=True):
    """A real magnitude comparison. This is where bars belong, and nowhere else."""
    y = range(len(names))
    cols = colour if isinstance(colour, list) else [colour] * len(names)
    if horizontal:
        ax.barh(list(y), vals, color=cols, height=.56)
        ax.set_yticks(list(y)); ax.set_yticklabels(names, fontsize=9.5)
        ax.invert_yaxis()
    else:
        ax.bar(list(y), vals, color=cols, width=.56)
        ax.set_xticks(list(y)); ax.set_xticklabels(names, fontsize=9.5)
    bare(ax)


def lollipop(ax, names, vals, colour, zero=0.):
    """Signed magnitude against zero: the stem shows direction, the dot the value.
    Thinner than a bar, so the zero line stays the loudest thing on the axis."""
    for i, v in enumerate(vals):
        y = len(names) - 1 - i
        ax.plot([zero, v], [y, y], color=FAINT, lw=3, solid_capstyle='round')
        ax.plot([v], [y], 'o', ms=10, color=colour, mec='white', mew=1.6, zorder=3)
    ax.axvline(zero, color=INK, lw=1.1)
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names[::-1], fontsize=9.5, color=INK)
    bare(ax)


def box(a, x, y, w, h, s, c=BUP, fill=PALE, fs=10.5, weight='normal', ls='solid'):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=.015',
                               facecolor=fill, edgecolor=c, lw=1.2, ls=ls))
    a.text(x + w / 2, y + h / 2, s, ha='center', va='center',
           fontsize=fs, color=INK, linespacing=1.4, weight=weight)


def arrow(a, x, y, u, v, c=BUP, ls='-'):
    a.add_patch(FancyArrowPatch((x, y), (u, v), arrowstyle='-|>',
                                mutation_scale=12, lw=1.4, ls=ls, color=c))


def withheld(ax, x, y, w, h):
    """A discarded value gets no colour - only a hollow box with a hatch."""
    ax.add_patch(Rectangle((x, y), w, h, facecolor='white', edgecolor=GREY,
                           lw=1.1, hatch='////', alpha=.9))


# ---------------------------------------------------------------- save
def _boxes(f, r):
    """Every visible piece of text, with its pixel box."""
    out = []
    for o in f.findobj(matplotlib.text.Text):
        if o.get_visible() and o.get_text().strip():
            try:
                out.append((o.get_text(), o.get_window_extent(r)))
            except Exception:
                pass
    return out


DPI = 220   # one dpi for measuring and for writing
GAP = 5.0   # pixels of clear space every pair of texts must keep


def save(f, name, allow_overlap=()):
    """Write the figure, after two checks.

    The first check catches text leaving the canvas. It was here from the start.
    The second catches text sitting ON OTHER TEXT, and was added on 2026-12-12
    after looking at all 29 rendered figures by eye and finding twelve of them
    carried a collision the first check could never see: an axis label under a
    footnote, two value labels fused into "1,1731,868", a conclusion sentence
    printed across a row of gene boxes.

    Text over a LINE or a PATCH is legal and common here - a key label with a
    white bbox is meant to sit on its own leader. Text over TEXT is never legal,
    so that is what this tests.

    allow_overlap: substrings of text that may overlap, for the rare case where
    two labels are deliberately set as one visual unit.
    """
    # Measure at the dpi we SAVE at. Glyph advance widths round differently per
    # dpi, and over a long line that drift reached several pixels: r39's
    # glucuronidation note measured inside the canvas at 100 and was visibly
    # clipped at 220. Margin is 2px, not 1, for the same reason.
    f.set_dpi(DPI)
    f.canvas.draw()
    r = f.canvas.get_renderer(); w, h = f.canvas.get_width_height()
    boxes = _boxes(f, r)
    for t, b in boxes:
        assert b.x0 >= -2 and b.y0 >= -2 and b.x1 <= w + 2 and b.y1 <= h + 2, \
            (name, 'off canvas', t)
    for i in range(len(boxes)):
        ti, bi = boxes[i]
        if any(a in ti for a in allow_overlap):
            continue
        for j in range(i + 1, len(boxes)):
            tj, bj = boxes[j]
            if any(a in tj for a in allow_overlap):
                continue
            ox = min(bi.x1, bj.x1) - max(bi.x0, bj.x0)
            oy = min(bi.y1, bj.y1) - max(bi.y0, bj.y0)
            # -GAP, not 0: two labels that merely TOUCH read as one word.
            # "1,173" beside "1,868" rendered as "1,1731,868" with a 1px gap.
            if ox > -GAP and oy > -GAP:
                raise AssertionError(
                    (name, 'text over text',
                     f'{ti[:46]!r} x {tj[:46]!r}', f'{ox:.0f}x{oy:.0f}px'))
    for ext in ('png', 'pdf'):
        f.savefig(OUT / f'{name}.{ext}', dpi=DPI, facecolor='white')
    plt.close(f); print('wrote', name)


def wrap(s, n=88):
    """Wrap to n characters. At 8.6pt on the 7-inch canvas about 94 characters fit,
    so 88 leaves a margin. Added after hand-fitting every footnote proved to be the
    slowest part of drawing these figures."""
    out, line = [], ''
    for w in s.split():
        if len(line) + len(w) + 1 > n:
            out.append(line); line = w
        else:
            line = f'{line} {w}'.strip()
    if line:
        out.append(line)
    return '\n'.join(out)
