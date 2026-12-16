"""Small tested helpers for build_report.py (python-docx 0.8.11, Python 3.6). They only do the fiddly Word parts that
broke in earlier runs, and they hold ONE look for the whole report (spacing, indents, bold, shading).
WHAT goes WHERE is still decided by build_report.py (you).

    import sys; sys.path.insert(0, "experiment")
    from docx_blocks import *

    doc = Document(); set_page(doc)                       # A4 portrait, margins 46.8 pt, styles, page numbers; set_page(doc, tight=True) only if over 20 pages
    for item in iter_draft("report/draft_v3.md"): ...   # the draft as ordered items (heading / para / marker); a marker is always its own item
    add_heading(doc, "3.2. Blood drug levels")            # level from the text: Abstract / "1. ..." = chapter, "3.2. ..." = section
    add_body(doc, text)                                   # one paragraph; a "### Title" paragraph becomes a sub-heading; indent and gaps are automatic
    add_equation(doc, 1)                                  # eq1.xml pasted whole into a centred paragraph, bold
    add_figure(doc, 5, "Figure title")                    # caption line + picture, kept on one page, size from outline.md
    add_figure2(doc, "Figure 2 title")                    # one landscape page with fig02a and fig02b side by side, one caption; then portrait again
    add_table_from_csv(doc, 3, "Table title")# real Word table, fixed column widths, header shading, rows do not split
    add_references(doc)                                   # the 11 references from report/assets/references.json
Every function returns what it added. Run from the run folder (paths are report/assets/...).
"""
import csv
import io
import json
import os

from docx import Document  # noqa: F401  (re-exported for build_report.py)
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Pt, Emu, RGBColor

ASSETS = "report/assets"
MARGIN = Pt(46.8)

_STATE = {"last": "start"}   # what the previous item was: start / heading / body / block

# ---- the one look (all in pt) ----
BODY_PT = 9
TITLE_PT = 16
REPORT_TITLE = "Respiratory interaction of buprenorphine and fentanyl: an evidence map of 35 public resources and a paired reanalysis of human breathing"
TABLE_PT = 8            # user decision 2026-12-16: text inside tables is always 8 pt
CAPTION_PT = 9
LINE_SPACING = 1.15     # body line spacing
PARA_AFTER = 3          # gap between paragraphs
INDENT_PT = 11          # first-line indent of a body paragraph (not after a heading, figure, table or equation)
H1_PT, H2_PT, H3_PT = 12.5, 10.5, 9.5
H1_BEFORE, H2_BEFORE, H3_BEFORE = 20, 13, 7   # about one blank line above a section, a bit more above a chapter
BLOCK_GAP = 14          # about one blank line above the text that follows a figure, table or equation, and above an equation
EQ_PT = 10
EQ_ATTACH = {4}         # equation 4 is the worked example of equation 3: it sits right under it, no gap

# pt (width, height), from skill/outline.md. Figure 2 has two pictures.
FIG_SIZE = {1: (306, 273), 3: (349, 510), 4: (290, 288), 5: (403, 285), 6: (374, 286), 7: (403, 233), 8: (403, 279),
            9: (403, 259), 10: (403, 234), 11: (379, 240), 12: (379, 247), 13: (403, 253), 14: (403, 227)}
FIG2_SIZE = [(364, 411), (364, 430)]
# column width ratios per table, from skill/outline.md
TABLE_RATIO = {}


def _outline_ratios():
    """read 'Table N = a:b:c' ratios from skill/outline.md so there is one source"""
    import re
    out = {}
    try:
        txt = io.open("skill/outline.md", encoding="utf-8").read()
    except IOError:
        return out
    for m in re.finditer(r"표\s*(\d)\s*=\s*([\d:]+)", txt):
        out[int(m.group(1))] = [int(x) for x in m.group(2).split(":")]
    return out


def iter_draft(path):
    """Read the draft markdown and give the items IN ORDER, each a tuple:
         ("heading", "text")                 a line that starts with '## '
         ("para", "text")                    a paragraph (lines up to a blank line, joined with spaces); '### Title' comes as para text starting '### '
         ("marker", "FIGURE"|"TABLE"|"EQ", n)   a line that holds only [[FIGURE n]] / [[TABLE n]] / [[EQ n]]
    A marker line is ALWAYS its own item, even when no blank line separates it from the line before or after
    (two markers in a row must not be joined into one paragraph)."""
    import re
    cur = []
    for raw in io.open(path, encoding="utf-8"):
        s = raw.strip()
        m = re.match(r"^\[\[(FIGURE|TABLE|EQ) (\d+)\]\]$", s)
        if m or s == "" or s.startswith("## "):
            if cur:
                yield ("para", " ".join(cur))
                cur = []
            if m:
                yield ("marker", m.group(1), int(m.group(2)))
            elif s.startswith("## "):
                yield ("heading", s[3:].strip())
            continue
        cur.append(s)
    if cur:
        yield ("para", " ".join(cur))


# ------------------------------------------------------------------ page, styles, page numbers
def _clean_style_font(st, size, bold, italic=False):
    st.font.name = "Times New Roman"
    st.font.size = Pt(size)
    st.font.bold = bold
    st.font.italic = italic
    st.font.color.rgb = RGBColor(0, 0, 0)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is not None:
        for a in list(rf.attrib):
            if "Theme" in a:
                del rf.attrib[a]
        rf.set(qn("w:eastAsia"), "Times New Roman")


def _page_number_footer(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for kind, txt in (("begin", None), (None, " PAGE "), ("end", None)):
        r = p.add_run()
        r.font.size = Pt(8)
        if kind:
            r._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="%s"/>' % (nsdecls("w"), kind)))
        else:
            r._r.append(parse_xml(r'<w:instrText %s xml:space="preserve">%s</w:instrText>' % (nsdecls("w"), txt)))


def set_page(doc, body_pt=BODY_PT, tight=False):
    """A4 portrait, margins 46.8 pt, body font size, heading styles, page numbers at the bottom centre.
    Standard: body 9 pt, tables 8 pt; only if over 20 pages body 8.5 pt. Headings and captions stay"""
    global LINE_SPACING, PARA_AFTER, BLOCK_GAP, H1_BEFORE, H2_BEFORE
    if tight:  # only when the report is over 20 pages: smaller gaps first (figures and text size stay)
        LINE_SPACING, PARA_AFTER, BLOCK_GAP, H1_BEFORE, H2_BEFORE = 1.08, 2, 10, 14, 9
    s = doc.sections[0]
    s.orientation = WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = Pt(595.3), Pt(841.9)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = MARGIN
    st = doc.styles["Normal"]
    st.font.size = Pt(body_pt)
    st.font.name = "Times New Roman"
    st.paragraph_format.space_after = Pt(PARA_AFTER)
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.line_spacing = LINE_SPACING
    for name, size, before, after, italic in (("Heading 1", H1_PT, H1_BEFORE, 5, False),
                                              ("Heading 2", H2_PT, H2_BEFORE, 3, False),
                                              ("Heading 3", H3_PT, H3_BEFORE, 2, True)):
        h = doc.styles[name]
        _clean_style_font(h, size, True, italic)
        pf = h.paragraph_format
        pf.space_before, pf.space_after = Pt(before), Pt(after)
        pf.keep_with_next = True
        pf.line_spacing = 1.0
    # thin rule under chapter headings
    ppr = doc.styles["Heading 1"].element.get_or_add_pPr()
    ppr.append(parse_xml(r'<w:pBdr %s><w:bottom w:val="single" w:sz="4" w:space="1" w:color="808080"/></w:pBdr>' % nsdecls("w")))
    _page_number_footer(s)
    _STATE["last"] = "start"
    return s


def _usable_width(section):
    return section.page_width - section.left_margin - section.right_margin


def _spacer_before(doc, p, pt):
    """put an exact-height empty paragraph in front of paragraph p (used right after equations)"""
    sp = _spacer(doc, pt)
    p._p.addprevious(sp._p)


def _after_block(doc, p, text=""):
    """text that follows a figure, table or equation gets about one line of air above it; a worked 'Example ...' line sits
    right under its equation and the text after that example gets the line"""
    last = _STATE["last"]
    if last == "block" or last == "example":
        p.paragraph_format.space_before = Pt(BLOCK_GAP)
        if last == "example":
            _spacer_before(doc, p, 8)
    elif last == "eq":
        p.paragraph_format.space_before = Pt(0 if text.startswith("Example") else BLOCK_GAP)
        if not text.startswith("Example"):
            _spacer_before(doc, p, 8)


# ------------------------------------------------------------------ headings and body text
def _is_chapter(text):
    import re
    return text.strip().lower() == "abstract" or bool(re.match(r"^\d+\.\s", text))


def add_title(doc, text=None):
    """The report title: the FIRST thing on page 1, centred, bold, above the 'Abstract' heading. Call it once, right after set_page.
    Without text it prints the fixed title of the report (REPORT_TITLE, same as skill/outline.md)."""
    text = text or REPORT_TITLE
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(TITLE_PT)
    r.font.name = "Times New Roman"
    r.font.color.rgb = RGBColor(0, 0, 0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.1
    p.paragraph_format.keep_with_next = True
    _STATE["last"] = "heading"
    return p


def add_heading(doc, text):
    """Abstract and '1. Title' = chapter (large, rule below); '3.2. Title' = section (bold). The level is read from the text."""
    level = 1 if _is_chapter(text) else 2
    p = doc.add_heading(text, level=level)
    p.paragraph_format.keep_with_next = True
    if _STATE["last"] in ("block", "eq", "example"):
        p.paragraph_format.space_before = Pt(max(BLOCK_GAP, H1_BEFORE if level == 1 else H2_BEFORE))
    _STATE["last"] = "heading"
    return p


def add_body(doc, text, body_pt=None, bold=False, align=None):
    """One body paragraph: justified, line spacing and gap from the styles, first line indented unless it follows a heading,
    figure, table or equation. A paragraph that starts with '### ' is a sub-heading (bold italic)."""
    if text.startswith("### "):
        p = doc.add_heading(text[4:].strip(), level=3)
        p.paragraph_format.keep_with_next = True
        _after_block(doc, p, text)
        _STATE["last"] = "heading"
        return p
    import re
    p = doc.add_paragraph()
    # **text** in the draft means bold (Abstract labels, run-in labels); the asterisks themselves are never printed
    for k, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not part:
            continue
        r = p.add_run(part)
        r.bold = bool(bold or k % 2 == 1)
        if body_pt:
            r.font.size = Pt(body_pt)
    p.alignment = align if align is not None else WD_ALIGN_PARAGRAPH.JUSTIFY
    if _STATE["last"] == "body" and not text.startswith("**"):
        p.paragraph_format.first_line_indent = Pt(INDENT_PT)
    _after_block(doc, p, text)
    _STATE["last"] = "example" if (_STATE["last"] == "eq" and text.startswith("Example")) else "body"
    return p


add_paragraph = add_body  # old name


# ------------------------------------------------------------------ equation, figure, table
def _spacer(doc, pt):
    """an empty paragraph of exactly `pt` points height"""
    sp = doc.add_paragraph()
    pf = sp.paragraph_format
    pf.space_before = pf.space_after = Pt(0)
    pf.line_spacing = Pt(pt)
    from docx.enum.text import WD_LINE_SPACING
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    return sp


def add_equation(doc, n):
    """eqN.xml is one complete <m:oMathPara>. Paste it whole; never rebuild its tags (Word calls the file damaged).
    Only the look is set here: every text run bold, size EQ_PT, some air above and below."""
    from lxml import etree
    el = etree.fromstring(io.open(os.path.join(ASSETS, "equations", "eq%d.xml" % n), "rb").read())
    W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    for r in el.iter("{%s}r" % M):
        rpr = r.find("{%s}rPr" % W)
        if rpr is None:
            continue
        if rpr.find("{%s}b" % W) is None:
            b = etree.Element("{%s}b" % W)
            rf = rpr.find("{%s}rFonts" % W)
            if rf is not None:
                rf.addnext(b)
            else:
                rpr.insert(0, b)
        if rpr.find("{%s}sz" % W) is None:
            sz = etree.SubElement(rpr, "{%s}sz" % W)
            sz.set("{%s}val" % W, str(int(EQ_PT * 2)))
    if _STATE["last"] == "eq":
        # Word does not open a gap between two equation paragraphs by spacing alone: put a spacer of exact height between them
        _spacer(doc, 3 if n in EQ_ATTACH else 12)
    p = doc.add_paragraph()
    p.paragraph_format.keep_together = True
    p.paragraph_format.space_before = Pt(7 if n in EQ_ATTACH else BLOCK_GAP)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.first_line_indent = Pt(0)
    p._p.append(el)
    _STATE["last"] = "eq"
    return p


def _caption(doc, label, title, body_pt=None):
    """'Figure 5 — title' : the label part bold, the title in normal weight"""
    if _STATE["last"] in ("eq", "example"):
        _spacer(doc, 10)   # Word ignores space-before right after an equation paragraph
    p = doc.add_paragraph()
    r1 = p.add_run(label + " — ")
    r1.bold = True
    r2 = p.add_run(title)
    for r in (r1, r2):
        r.font.size = Pt(CAPTION_PT)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(BLOCK_GAP)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    return p


def add_figure(doc, n, title, body_pt=None):
    """caption line 'Figure N — title' directly above the picture, both on the same page. n is 1 or 3..14 (figure 2: add_figure2)"""
    w, h = FIG_SIZE[n]
    cap = _caption(doc, "Figure %d" % n, title, body_pt)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_together = True
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    p.add_run().add_picture(os.path.join(ASSETS, "figures", "fig%02d.png" % n), width=Pt(w), height=Pt(h))
    _STATE["last"] = "block"
    return cap, p


def add_figure2(doc, title, body_pt=None):
    """Figure 2 = fig02a and fig02b side by side on ONE landscape A4 page with ONE caption line 'Figure 2 — title'.
    A new landscape section starts, and a portrait section follows so the text goes on in portrait."""
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Pt(841.9), Pt(595.3)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = MARGIN
    cap = _caption(doc, "Figure 2", title, body_pt)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    for name, (w, h) in zip(("fig02a.png", "fig02b.png"), FIG2_SIZE):
        p.add_run().add_picture(os.path.join(ASSETS, "figures", name), width=Pt(w), height=Pt(h))
    back = doc.add_section(WD_SECTION.NEW_PAGE)
    back.orientation = WD_ORIENT.PORTRAIT
    back.page_width, back.page_height = Pt(595.3), Pt(841.9)
    back.left_margin = back.right_margin = back.top_margin = back.bottom_margin = MARGIN
    _STATE["last"] = "block"
    return cap, p


def _shade(cell, fill="E3E3E3"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(r'<w:shd %s w:val="clear" w:color="auto" w:fill="%s"/>' % (nsdecls("w"), fill)))


def _table_look(t):
    """thin grey lines, a little padding inside the cells"""
    tblPr = t._tbl.tblPr
    tblPr.append(parse_xml(
        r'<w:tblBorders %s>'
        r'<w:top w:val="single" w:sz="6" w:space="0" w:color="404040"/><w:left w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>'
        r'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="404040"/><w:right w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>'
        r'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/><w:insideV w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>'
        r'</w:tblBorders>' % nsdecls("w")))
    tblPr.append(parse_xml(
        r'<w:tblCellMar %s><w:top w:w="25" w:type="dxa"/><w:left w:w="70" w:type="dxa"/>'
        r'<w:bottom w:w="25" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar>' % nsdecls("w")))


def add_table_from_csv(doc, n, title, body_pt=None):
    """(body_pt is ignored: table text is always TABLE_PT = 8 pt) caption 'Table N — title' directly above a real Word table made from tableN.csv. Column widths fixed by the
    ratios in outline.md (both gridCol and every cell, or Word makes all columns equal). Header row bold and shaded, rows not split."""
    rows = list(csv.reader(io.open(os.path.join(ASSETS, "tables", "table%d.csv" % n), encoding="utf-8-sig")))
    ratios = (TABLE_RATIO or _outline_ratios()).get(n)
    ncol = len(rows[0])
    if not ratios or len(ratios) != ncol:
        ratios = [1] * ncol
    sec = doc.sections[-1]
    total = _usable_width(sec)
    widths = [int(total * r / float(sum(ratios))) for r in ratios]
    cap = _caption(doc, "Table %d" % n, title)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    t.autofit = False
    _table_look(t)
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(Emu(w).twips)))
    for ri, row in enumerate(rows):
        tr = t.rows[ri]
        trPr = tr._tr.get_or_add_trPr()
        trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls("w")))
        if ri == 0:
            trPr.append(parse_xml(r'<w:tblHeader %s/>' % nsdecls("w")))
        for ci, val in enumerate(row):
            c = tr.cells[ci]
            c.width = Emu(widths[ci])
            c.text = ""
            para = c.paragraphs[0]
            para.paragraph_format.space_after = Pt(0)
            para.paragraph_format.line_spacing = 1.0
            # a table may run over to the next page; only the caption + header + first row stay together, and the last two rows stay together
            if ri in (0, 1) or ri == len(rows) - 2:
                para.paragraph_format.keep_with_next = True
            run = para.add_run(val)
            run.font.size = Pt(TABLE_PT)
            run.bold = (ri == 0)
            if ri == 0:
                _shade(c)
    _STATE["last"] = "block"
    return cap, t


def add_references(doc, body_pt=BODY_PT, heading="References"):
    """all references, numbered, from references.json (authors, title, year, PMID, doi, and url / note for documents), hanging indent"""
    refs = json.load(io.open(os.path.join(ASSETS, "references.json"), encoding="utf-8"))
    add_heading(doc, heading)
    out = []
    for i, ref in enumerate(refs, 1):
        bits = ["%d. %s" % (i, ref.get("authorString", "").strip()), (ref.get("title") or "").strip(), "(%s)." % ref.get("pubYear", "")]
        line = " ".join(b for b in bits if b)
        if ref.get("id"):
            line += " PMID: %s." % ref["id"]
        if ref.get("doi"):
            line += " doi: %s" % ref["doi"]
        if ref.get("url"):
            line += " %s" % ref["url"]
        if ref.get("note"):
            line += " %s" % ref["note"]
        p = doc.add_paragraph()
        rr = p.add_run(line)
        rr.font.size = Pt(body_pt)
        p.paragraph_format.left_indent = Pt(14)
        p.paragraph_format.first_line_indent = Pt(-14)
        p.paragraph_format.space_after = Pt(2)
        out.append(p)
    return out
