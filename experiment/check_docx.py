#!/usr/bin/env python3
"""Check report/report.docx against the layout spec of skill/outline.md (page, pictures, tables, equations, captions, leaks).
Usage: python experiment/check_docx.py report/report.docx
Prints PASS/FAIL lines and a total. Every line must PASS before Stage 3 is finished."""
import io, os, re, sys, zipfile
from docx import Document
from docx.shared import Emu

FIG_SIZE = {1: (306, 273), 2: [(364, 411), (364, 430)], 3: (349, 510), 4: (290, 288), 5: (403, 285), 6: (374, 286),
            7: (403, 233), 8: (403, 279), 9: (403, 259), 10: (403, 234), 11: (379, 240), 12: (379, 247), 13: (403, 253), 14: (403, 227)}
TAB_RATIO = {1: [58, 62, 22, 110, 110, 52, 60], 2: [110, 200, 190], 3: [80, 160, 110, 150], 4: [110, 100, 70, 120, 100], 5: [16, 120, 365], 6: [150, 350]}
TABLE_CAPS = ["Fentanyl and buprenorphine blood levels", "How far each drug switches", "Six variants pointed out", "Is OPRM1 different", "Nine things the links", "Six places where this pair"]

def main():
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    path = sys.argv[1]
    doc = Document(path)
    body = doc.element.body
    res, bad = [], []
    def ok(name, cond, detail=""):
        res.append((name, bool(cond), detail))
        if not cond: bad.append(name)
    # sections
    secs = doc.sections
    land = [i for i, s in enumerate(secs) if s.orientation == 1 or s.page_width > s.page_height]
    ok("exactly one landscape section", len(land) == 1, f"landscape sections={land} of {len(secs)}")
    s0 = secs[0]
    ok("A4 portrait", abs(s0.page_width.pt - 595.3) < 3 and abs(s0.page_height.pt - 841.9) < 3, f"{s0.page_width.pt:.0f}x{s0.page_height.pt:.0f}")
    ok("margins ~46.8pt", all(abs(v.pt - 46.8) < 4 for v in (s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin)),
       f"{s0.left_margin.pt:.0f},{s0.right_margin.pt:.0f},{s0.top_margin.pt:.0f},{s0.bottom_margin.pt:.0f}")
    # pictures in order with caption before
    pics = []
    from docx.text.paragraph import Paragraph
    from docx.oxml.ns import qn
    paras = [Paragraph(e, doc) for e in body.iter(qn('w:p'))]  # includes paragraphs inside table cells
    for i, p in enumerate(paras):
        for sh in p._p.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent'):
            pics.append((i, sh.get('cx'), sh.get('cy')))
    ok("14 pictures (fig 2 = two)", len(pics) == 15, f"found {len(pics)}")
    sizes = [(int(cx) / 12700, int(cy) / 12700) for _, cx, cy in pics]
    exp = []
    for k in range(1, 15):
        v = FIG_SIZE[k]; exp += v if isinstance(v, list) else [v]
    bads = []
    for n, (s, e) in enumerate(zip(sizes, exp), 1):
        if abs(s[0] - e[0]) / e[0] > 0.04 or abs(s[1] - e[1]) / e[1] > 0.04:
            bads.append(f"pic{n}: got {s[0]:.0f}x{s[1]:.0f}, want {e[0]}x{e[1]}")
    ok("figure sizes within 4% of outline.md", not bads and len(sizes) == len(exp), "; ".join(bads[:8]))
    # captions
    capfig = []
    for i, p in enumerate(paras):
        m = re.match(r"^\s*Figure\s+(\d+)\s*[\u2014\u2013-]", p.text)
        if m: capfig.append((int(m.group(1)), i))
    ok("figure captions 'Figure N — …' in order 1..14", [c for c, _ in capfig] == list(range(1, 15)), str([c for c, _ in capfig]))
    # each caption immediately before its picture paragraph (within 2 paragraphs)
    pic_par = [i for i, _, _ in pics]
    near = 0
    for c, i in capfig:
        if any(0 <= pp - i <= 2 for pp in pic_par): near += 1
    ok("each figure caption directly above a picture", near == len(capfig) == 14, f"{near}/{len(capfig)}")
    # tables
    WP = '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent'
    tbls = [t for t in doc.tables if t._tbl.find('.//' + WP) is None]  # a table that only holds pictures is a layout aid, not a table of the report
    ok("6 real tables", len(tbls) == 6, f"found {len(tbls)}")
    for k, t in enumerate(tbls, 1):
        if k > 6: break
        grid = t._tbl.tblGrid
        ws = [int(gc.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}w')) for gc in grid] if grid is not None else []
        want = TAB_RATIO[k]
        if len(ws) == len(want):
            tot = sum(ws); r = [w / tot for w in ws]; wt = [x / sum(want) for x in want]
            dev = max(abs(a - b) for a, b in zip(r, wt))
            ok(f"table {k} column widths ~ {want}", dev < 0.06, "got " + ":".join(f"{x*100:.0f}%" for x in r))
        else:
            ok(f"table {k} column count {len(want)}", False, f"grid has {len(ws)} columns")
    capt = [p.text for p in paras if re.match(r"^\s*Table\s+\d+\s*[\u2014\u2013-]", p.text)]
    ok("table captions 1..6 in order", [int(re.match(r"\s*Table\s+(\d+)", c).group(1)) for c in capt] == list(range(1, 7)), str([c[:20] for c in capt]))
    # equations
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf8')
    n_para = xml.count('<m:oMathPara>') + xml.count('<m:oMathPara ')
    nested = len(re.findall(r"<m:oMath>(?:(?!</m:oMath>).)*?<m:oMath>", xml, re.S)) + len(re.findall(r"<m:oMath>\s*<m:oMathParaPr>", xml))
    def _mt(x):
        return "".join(re.findall(r"<m:t[^>]*>([^<]*)</m:t>", x))
    present = [_mt(m.group(0)) for m in re.finditer(r"<m:oMathPara[ >].*?</m:oMathPara>", xml, re.S)]
    missing = []
    for k in range(1, 6):
        fp = os.path.join(os.path.dirname(path) or ".", "assets", "equations", "eq%d.xml" % k)
        if os.path.exists(fp):
            want = _mt(io.open(fp, encoding="utf-8").read())
            if want not in present:
                missing.append(k)
    ok("5 equations (OMML), each a whole <m:oMathPara> from eqN.xml", n_para == 5 and nested == 0 and not missing,
       f"oMathPara={n_para}, broken nesting={nested}, equations not found in the document: {missing}. Give each [[EQ n]] its OWN new paragraph (docx_blocks.add_equation(doc, n)); do not put it into or clear an earlier paragraph; do not rebuild the tags. This check is right; the usual cause is in your build code: two marker lines in a row ([[EQ 1]] then [[EQ 2]]) joined into one paragraph so only one is used. Treat every line that holds only a marker as its own item (docx_blocks.iter_draft does this). Never cut or edit the draft to test this")
    # stray
    stray = [p.text for p in paras if re.match(r"^\W*(Figure|Table)\s+\d+\W*$", p.text.strip())]
    ok("no stray Figure/Table lines", not stray, str(stray[:4]))
    ok("no leftover [[ ]] placeholders", '[[' not in "".join(p.text for p in paras), "")
    refs = [p.text for p in paras if re.search(r"PMID|doi", p.text)]
    ok("references present (>=12 with doi/PMID)", len(refs) >= 12, f"{len(refs)}")
    hanging = [p.text for p in paras if p.style.name == "Normal" and (p.paragraph_format.first_line_indent or 0) < 0 and re.match(r"^\d{1,2}\. ", p.text)]
    ok("reference list has 14 numbered entries (12 papers + 2 agency documents)", len(hanging) >= 14, f"{len(hanging)} numbered reference paragraphs")
    hang = re.search(r"[\u3130-\u318f\uac00-\ud7a3]", "".join(p.text for p in paras))
    ok("no Hangul", not hang, "")
    # item labels
    lab = [p.text[:30] for p in paras if re.match(r"^\W*(?:[A-EIMNPRSTUVWXYZ]\d?(?:-\d)?)\.\s", p.text.strip()) and re.match(r"^\W*[A-Z]\d?(?:-\d)?\.\s", p.text.strip())]
    ok("no item labels like 'I3.' in body", not lab, str(lab[:3]))
    # leaked instructions / notes in the text
    LEAK = [r"\bsits (above|below)\b", r"\bmust (be said|be two|not|also be kept)", r"\bnot be dropped\b", r"\bare referred to here\b", r"\bmay be used or omitted\b", r"\bnamed every time\b", r"\bis not written\b", r"\bone-liner\b", r"\bmay need to be looked at\b", r"\bis used here\b", r"\banswer key\b", r"\bplaced by the builder\b", r"\bnot yet confirmed\b", r"\bthis paragraph\b"]
    leaks = [p.text[:60] for p in paras if any(re.search(x, p.text, re.I) for x in LEAK)]
    ok("no leaked instructions in the text", not leaks, str(leaks[:3]))

    # ---- the look (set by docx_blocks; do not format by hand). The fix for every FAIL below is: build the draft only with
    # add_heading / add_body / add_equation / add_figure / add_table_from_csv / add_references from experiment/docx_blocks.py
    HOW = " Fix: build every item of the draft with docx_blocks.add_heading(doc, text) and add_body(doc, text) (set_page(doc) first); do not make paragraphs or set fonts by hand."
    top = doc.paragraphs
    ok("no markdown marks printed in the text ('**', '##')", not any("**" in p.text or p.text.lstrip().startswith("##") for p in paras),
       "a **bold** mark must become bold text and the asterisks must not be printed; add_body does this." + HOW)
    first = next((p.text.strip() for p in top if p.text.strip()), "")
    ok("page 1 starts with the report title (above 'Abstract')", first.startswith("Respiratory interaction of buprenorphine and fentanyl"),
       "the first line is %r. Fix: call docx_blocks.add_title(doc) right after set_page(doc), before the Abstract heading." % first[:60])
    drafts_ = [f"report/draft_v{v}.md" for v in (3, 2, 1) if os.path.exists(f"report/draft_v{v}.md")]
    nhead = 0
    if drafts_:
        nhead = sum(1 for l in open(drafts_[0], encoding="utf-8") if l.startswith("## ") or l.startswith("### "))
    heads = [p for p in top if p.style.name.startswith("Heading")]
    ok("headings are Word headings (Heading 1/2/3)", len(heads) >= max(nhead, 1), f"{len(heads)} heading paragraphs, the draft has {nhead} headings." + HOW)
    sty = doc.styles
    def _sb(name):
        v = sty[name].paragraph_format.space_before
        return v.pt if v is not None else 0
    ok("space above headings (chapter >= 12 pt, section >= 8 pt)", _sb("Heading 1") >= 12 and _sb("Heading 2") >= 8, f"Heading 1 {_sb('Heading 1'):.0f} pt, Heading 2 {_sb('Heading 2'):.0f} pt." + HOW)
    ls = sty["Normal"].paragraph_format.line_spacing
    ok("body line spacing 1.05-1.2", ls is not None and 1.05 <= float(ls) <= 1.2, f"Normal line spacing {ls}." + HOW)
    longp = [p for p in top if p.style.name == "Normal" and len(p.text) > 200 and (p.paragraph_format.first_line_indent or 0) >= 0]  # reference lines (hanging indent) are not body text
    just = sum(1 for p in longp if p.alignment == 3)
    ok("body paragraphs justified (>=90%)", not longp or just >= 0.9 * len(longp), f"{just}/{len(longp)} justified." + HOW)
    ind = sum(1 for p in longp if (p.paragraph_format.first_line_indent or 0) > 0)
    ok("body paragraphs have a first-line indent (>=30%)", not longp or ind >= 0.3 * len(longp), f"{ind}/{len(longp)} indented." + HOW)
    foot = ""
    for sec_ in doc.sections[:1]:
        foot = sec_.footer._element.xml
    ok("page numbers in the footer", "PAGE" in foot, "set_page(doc) adds them." + HOW)
    xml2 = zipfile.ZipFile(path).read("word/document.xml").decode("utf8")
    eqs = re.findall(r"<m:oMathPara[ >].*?</m:oMathPara>", xml2, re.S)
    ok("equations are bold", len(eqs) == 5 and all("<w:b/>" in e or "<w:b " in e for e in eqs), "add_equation(doc, n) sets this; do not paste the XML yourself.")
    midkeep = []
    for k, t in enumerate(tbls, 1):
        rows = t.rows
        if len(rows) >= 6:
            for ri in range(2, len(rows) - 2):
                if any(pp._p.pPr is not None and pp._p.pPr.find(qn("w:keepNext")) is not None for c in rows[ri].cells for pp in c.paragraphs):
                    midkeep.append(k); break
    ok("long tables may continue on the next page (no row-to-row keep)", not midkeep, f"tables {midkeep} are kept in one piece, which leaves blank space; add_table_from_csv does not do this.")
    # the whole draft is in the document (a cut or half-built draft must not pass)
    drafts = [f"report/draft_v{v}.md" for v in (3, 2, 1) if os.path.exists(f"report/draft_v{v}.md")]
    if drafts:
        dwords = len(re.sub(r"\[\[(?:FIGURE|TABLE|EQ) \d+\]\]", " ", open(drafts[0], encoding="utf-8").read()).split())
        pwords = len(" ".join(p.text for p in paras).split())
        ok("document holds the whole draft text (>=95% of its words)", pwords >= 0.95 * dwords, f"draft {dwords} words, document paragraphs {pwords}")

    width = max(len(n) for n, _, _ in res)
    for n, c, d in res:
        print(("PASS " if c else "FAIL ") + n.ljust(width) + "  " + d)
    print(f"\nlayout: {len(res)-len(bad)}/{len(res)} pass")
if __name__ == "__main__":
    main()
