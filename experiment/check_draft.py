#!/usr/bin/env python3
"""Check a report draft (markdown) against the fixed structure.

Usage:   python experiment/check_draft.py report/draft_v1.md [report/numbers.md]
Output:  report/check_<name>.json  (next to the draft) and a short summary on screen.

It checks the form only (headings, placeholders, paragraph counts, item labels,
forbidden words, Hangul, numbers that are not in the numbers table).
It does not judge meaning. Meaning is checked against the answer key by the writer.
"""
import json
import os
import glob
import re
import sys

EXPECTED = [
    "Abstract",
    "1 Introduction",
    "2 Data",
    "2.1 Data sources",
    "2.2 Data linkage",
    "3 Results, by data source",
    "3.1 Where the verdict comes from: the same people measured twice",
    "3.2 Blood drug levels: was it the liver?",
    "3.3 Same site, half the activation",
    "3.4 Genes that make people differ",
    "3.5 Brains in opioid use disorder: the answer is no",
    "3.6 When the order is reversed: withdrawal in the emergency room",
    "3.7 Nine things the links let us say",
    "4 Discussion, by question",
    "4.1 What we used to decide",
    "4.2 What happened: three paths",
    "4.3 Differences between individuals: do people respond differently?",
    "4.4 Psychiatric connections: where does the pair meet mental illness?",
    "4.5 Limitations and future work",
    "5 Conclusion",
]
SUBHEADINGS = {
    "2.1": "Beyond databases: 11 papers and 1 agency document",
    "3.1": "Is it chance?",
    "3.3": "Same receptor, different degree of activation",
    "3.4": "Six variants pointed out by ClinPGx",
}
PARAS = {"Abstract": 5, "3": 3, "4.5": 2, "5": 4}
ABSTRACT_LABELS = ["Key answer.", "Background.", "Methods.", "Results.", "Conclusion."]
# placeholder order in the report (number -> section where it must be)
FIG_SECTION = {1: "1", 2: "2.1", 3: "2.2", 4: "2.2", 5: "3.1", 6: "3.1", 7: "3.3", 8: "3.5",
               9: "3.6", 10: "4.1", 11: "4.3", 12: "4.3", 13: "4.3", 14: "4.4"}
TAB_SECTION = {1: "3.2", 2: "3.3", 3: "3.4", 4: "3.5", 5: "3.7", 6: "4.4"}
EQ_SECTION = {1: "3.1", 2: "3.1", 3: "3.1", 4: "3.1", 5: "3.2"}

FORBIDDEN = [
    (r"\bprov(?:e|es|ed|en|ing)\b", "prove"),
    (r"\bdemonstrat\w*", "demonstrate"),
    (r"(?<!not )(?<!cannot )(?<!n't )\bconfirm(?:s|ed|ing)?\b", "confirm"),
    (r"\bcaus(?:e|es|ed|ing|al)\b", "cause"),
    (r"\bsynerg\w*", "synergy"),
    (r"\bprotective\b", "protective"),
    (r"\bprotects?\b", "protects"),
    (r"\bprotection\b", "protection"),
    (r"\bsafe\b", "safe"),
    (r"\bbeneficial\b", "beneficial"),
    (r"because of the receptor", "because of the receptor"),
    (r"\baddicts?\b", "addict"),
    (r"\bmutations?\b", "mutation"),
    (r"\bprobabl[ey]\b", "probably"),
]
ITEM_LABEL = re.compile(r"^\W*(?:A[1-5]|B[1-4]|C[12]|I[1-9]|D[1-8]|E[1-7]|R0-[1-3]|S1-[1-5]|S2-[1-3]|S3-1|"
                        r"T[1-8]|U[12]|V[12]|W1|X0|Y[1-7]|Z[1-3]|P1|M1|N[12])\b[\s.:)—-]")
HANGUL = re.compile(r"[㄰-㆏가-힣]")
PLACEHOLDER = re.compile(r"^\s*\[\[(FIGURE|TABLE|EQ)\s+(\d+)\]\]\s*$")
STRAY = re.compile(r"^\W*(?:Figure|Table)\s+\d+\W*$")


def norm_heading(h):
    h = re.sub(r"^#+\s*", "", h.strip())
    h = re.sub(r"^(\d+(?:\.\d+)?)\.?\s+", r"\1 ", h)
    return re.sub(r"\s+", " ", h).strip().rstrip(".").lower()


def sec_key(name):
    return name.split(" ")[0] if name != "Abstract" else "Abstract"


def tokens(text):
    out = []
    for m in re.finditer(r"(?<![A-Za-z0-9_.])[-−+]?\d[\d,]*(?:\.\d+)?(?![A-Za-z0-9_])", text):
        t = m.group(0).replace(",", "").replace("−", "-").lstrip("+-")
        out.append(t)
    return out


def main():
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')  # the console may be cp949; never crash on a dash
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    draft_path = sys.argv[1]
    numbers_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(draft_path), "numbers.md")
    text = open(draft_path, encoding="utf-8").read()
    lines = text.splitlines()
    errors, warnings = [], []

    def err(section, kind, msg):
        errors.append({"section": section, "kind": kind, "detail": msg})

    def warn(section, kind, msg):
        warnings.append({"section": section, "kind": kind, "detail": msg})

    # ---- split into sections
    sections = []  # (heading, [lines])
    cur = None
    for ln in lines:
        if ln.startswith("## "):
            cur = [ln[3:].strip(), []]
            sections.append(cur)
        elif cur is not None:
            cur[1].append(ln)
        elif ln.strip():
            err("(before first heading)", "stray_text", ln[:80])
    heads = [norm_heading(s[0]) for s in sections]
    exp = [norm_heading(e) for e in EXPECTED]
    for e in EXPECTED:
        if norm_heading(e) not in heads:
            err(e, "heading_missing", "expected heading not found")
    order = [h for h in heads if h in exp]
    if order != [h for h in exp if h in heads]:
        err("(all)", "heading_order", "headings are not in the fixed order")
    for h, s in zip(heads, sections):
        if h not in exp:
            err(s[0], "heading_unknown", "heading not in the fixed list")

    body = {}
    for h, (title, ls) in zip(heads, sections):
        for e in EXPECTED:
            if norm_heading(e) == h:
                body[e] = ls

    # ---- placeholders
    seen = {"FIGURE": [], "TABLE": [], "EQ": []}
    where = {}
    for e, ls in body.items():
        for ln in ls:
            m = PLACEHOLDER.match(ln)
            if m:
                kind, n = m.group(1), int(m.group(2))
                seen[kind].append(n)
                where[(kind, n)] = sec_key(e)
    for kind, count in (("FIGURE", 14), ("TABLE", 6), ("EQ", 5)):
        if sorted(seen[kind]) != list(range(1, count + 1)):
            tab = {"FIGURE": FIG_SECTION, "TABLE": TAB_SECTION, "EQ": EQ_SECTION}[kind]
            miss = ["[[%s %d]] in section %s" % (kind, n, tab[n]) for n in range(1, count + 1) if n not in seen[kind]]
            dup = sorted(set(n for n in seen[kind] if seen[kind].count(n) > 1))
            err("(all)", "placeholders", f"[[{kind} n]]: expected 1..{count} once each, found {seen[kind]}. Missing: " + "; ".join(miss) + (f". Written twice: {dup}" if dup else ""))
        elif seen[kind] != sorted(seen[kind]):
            err("(all)", "placeholder_order", f"[[{kind} n]] not in number order: {seen[kind]}")
    for kind, table in (("FIGURE", FIG_SECTION), ("TABLE", TAB_SECTION), ("EQ", EQ_SECTION)):
        for n, sec in table.items():
            w = where.get((kind, n))
            if w and w != sec:
                err(sec, "placeholder_place", f"[[{kind} {n}]] is in section {w}, should be in {sec}")
    # a marker written in the wrong shape (for example ^[TABLE 3]^ or [FIGURE 4]) is not read as a marker
    NEAR = re.compile(r"^\W*(FIGURE|TABLE|EQ)\s*(\d+)\W*$")
    for i, ln in enumerate(lines, 1):
        m = NEAR.match(ln.strip())
        if m and not PLACEHOLDER.match(ln):
            err("(line %d)" % i, "placeholder_shape", "'%s' is not a marker; write exactly [[%s %s]] alone on its line" % (ln.strip(), m.group(1), m.group(2)))
    # inline text with a placeholder inside a sentence
    for i, ln in enumerate(lines, 1):
        if "[[" in ln and not PLACEHOLDER.match(ln):
            err("(all)", "placeholder_inline", f"line {i}: placeholder must be alone on its line")

    # ---- paragraphs
    def paragraphs(ls):
        out, buf = [], []
        for ln in ls:
            if not ln.strip():
                if buf:
                    out.append(" ".join(buf)); buf = []
                continue
            if PLACEHOLDER.match(ln) or ln.startswith("### "):
                if buf:
                    out.append(" ".join(buf)); buf = []
                continue
            if re.match(r"^\*\*[^*]+\*\*\s*$", ln.strip()):  # bold-only line = subheading
                if buf:
                    out.append(" ".join(buf)); buf = []
                continue
            buf.append(ln.strip())
        if buf:
            out.append(" ".join(buf))
        return out

    for e, ls in body.items():
        k = sec_key(e)
        ps = paragraphs(ls)
        if k in PARAS and len(ps) != PARAS[k]:
            err(e, "paragraph_count", f"expected {PARAS[k]} paragraphs, found {len(ps)}")
        if k == "Abstract":
            for i, lab in enumerate(ABSTRACT_LABELS):
                if i < len(ps) and not re.match(r"^\W*" + re.escape(lab.rstrip(".")), ps[i]):
                    err(e, "abstract_label", f"paragraph {i+1} should start with '{lab}'")
        if k in ("2", "3", "4") and len(ps) == 0:
            err(e, "paragraph_count", "no paragraph")
        for ln in ls:
            if ITEM_LABEL.match(ln.strip()):
                err(e, "item_label", ln.strip()[:60])
            if STRAY.match(ln.strip()):
                err(e, "stray_caption_line", ln.strip())
        if k in SUBHEADINGS:
            if SUBHEADINGS[k].lower() not in " ".join(ls).lower():
                err(e, "subheading_missing", SUBHEADINGS[k])

    # ---- words
    for i, ln in enumerate(lines, 1):
        if HANGUL.search(ln):
            err("(all)", "hangul", f"line {i}")
        if ln.startswith("#"):
            continue
        for pat, name in FORBIDDEN:
            for m in re.finditer(pat, ln, flags=re.I):
                warn("(line %d)" % i, "forbidden_word", f"{name}: ...{ln[max(0,m.start()-40):m.end()+40]}...")
    # ---- instructions that leaked into the prose (rules written for the author, not sentences of the report)
    LEAK = [r"\bmust (be said|be two|not|also be kept)", r"\bshould not\b", r"\bare referred to here\b", r"\bmay be used or omitted\b", r"\bnamed every time\b", r"\bis not written\b", r"\bone-liner\b", r"\bmay need to be looked at\b", r"\bis used here\b", r"\bis used here\b", r"\bnot be dropped\b", r"\bnot dropped\b",
            r"\bthe last sentence\b", r"\bthis paragraph\b", r"\bthis sentence\b", r"\banswer key\b",
            r"\bnot yet confirmed\b", r"\bsits (above|below)\b", r"\bplaced by the builder\b",
            r"\bsaying only one\b", r"causes? misunderstanding", r"do not read it this way", r"is drawn to show", r"\bassay notes\b", r"\(below figure", r"in the text we write", r"\bunlisted path\b", r"do not change in one place", r"\bmacaques?\b", r"resources?[^.]{0,80}\bABCB1\b", r"\bFormula \d\b", r"\bomits? (?:those|them)\b", r"EC50 values[^.]*(?:omit|exclude|not use)", r"\bpoints? to the receptor\b", r"only OPRM1 (?:was|is) also linked to psychiatric", r"\bEq\.? ?\d\b", r"report/assets", r"(?<!multiplicity)\.md\b", r"\bthe columns are\b", r"\bthe nine rows range\b", r"\bsix rows draw on\b", r"\(leading to figure", r"are stated here", r"\bX percentage points\b", r"this report excludes", r"confirmed results", r"\bis titled\b", r"\bthe direction is:", r"breathing trial also drew", r"writing only one", r"\bthe reason is in\b", r"\bboth .{1,30} and .{1,30} are written\b", r"\bis placed here\b", r"\bpapers are mixed\b", r"\bliterature bias\b", r"\btable \d rows\b", r"\bthe table rows\b", r"\bthe cell text\b", r"\brows are marked\b", r"\brows \(#", r"\bafter figure \d+, one paragraph\b", r"\(possibility\)", r"^\s*(?:\*\*)?(?:one-line reading|plain-language notes|few does not mean none|how to read the figure|the four strands|what each line carries|places that did not respond|the rest of the material|the six-row summary|one candidate)\b", r"\brows are:", r"\brows \(in fixed order\)", r"\bin fixed order\b", r"\(in order\)", r"\btext below the (?:figure|table)\b", r"\bis followed by a paragraph\b", r"\btable above the table\b", r"\bparagraph after the table\b", r"\banswer below the (?:figure|table)\b", r"\bthe numbers (?:are|were) [\d-]", r"\b(?:heading|subheading|caption) line\b", r"\bis meant to be read\b", r"\breferenced as follows\b", r"\bare not written as\b", r"\bthe latter two\b['\"\u2019]? means\b", r"\bis written\b", r"\bwrong impression\b", r"\bthe card\b", r"\bnumbers table\b", r"\bpoints? (?:to|toward|towards) the receptor\b", r"\bevidence points\b", r"CYP3A4[^.]{0,60}\brs4680\b|\brs4680\b[^.]{0,60}CYP3A4", r"\bPubMed and PMC\b", r"\bblood ventilation\b", r"\b(?:the )?latter two\b", r"\b(?:the )?former two\b", r"\bis explained as\b", r"\b(?:is|are) named together\b", r"\bnamed together with\b", r"\b(?:the|so the|and the) (?:former|latter)\b", r"\b(?:other )?resources (?:used )?include\b", r"\bFAERS\b", r"original assay[^.]*(?:EC50|significance marker)", r"\bOne clue is\b", r"COMT variant rs4680", r"(?:^|[.!?]\s+)(?:Pharmacology|Physiology|Molecular biology|Pharmacovigilance|The role|What was absent|What is absent|Roles?)\s*(?::|\u2014|\u2013|--)", r"\bprotection\b", r"\brs4680\b", r"adverse[- ]event reporting system", r"\bFDA adverse", r"\b[Rr]esources (?:used )?(?:include|included)\b", r"\b(?:is|are) stated\b", r"\bcited by name\b", r"\bN0[1-7][A-Z]{2}\d{2}\b", r"\*\*(?:First|Second|Third)\b", r"\bPerson (?:mu|receptors?)\b", r"multipl\w+ (?:the original p[- ]value )?by \(?(?:the )?number of comparisons", r"rank\s*\+\s*1", r"\(4\s*\+\s*3\)", r"^\s*(?:Role|What was absent|What was seen|What it shows|The rows|The columns|Basis|Source|Limit)\s?:",
            r"part of what the (?:figure|chart|plot|graph) (?:conveys|shows|says)", r"\bnamed with its details\b", r"\bevery time it is mentioned\b",
            r"\b(?:Path|Option|Case|Group|Branch|Part|Step)\s+[A-C]\s*(?::|—|–)",
            r"(?:^|[.!?]\s+)(?:First|Second|Third|Fourth|Fifth)(?: question| line| point)?,?[^.:;]{0,40}\s*(?::|—|–|--)\s",
            r"\(\s*\d+\s*(?:plus|\+|minus|times)\s*\d+\s*\)",
            r"\b[Rr]esources (?:involved|used|that)\b[^.]{0,40}\b(?:include|are)\b",
            r"\bthe direction is\b", r"participants[^.]{0,80}cell membranes", r"cell membranes[^.]{0,80}participants", r"multipl\w+ (?:it |this )?by \(\s*\d+\s*[\u2212-]", r"\bis always named\b", r"\bone mechanism, two directions\b", r"\bthe panels? (?:showing|on the)\b", r"\bthe (?:bars|points|lines|dots) (?:and (?:points|lines|bars) )?in this figure\b", r"\bit is because the two drugs\b", r"\bbecause the two drugs bind\b", r"without comparison to confirm", r"\b(?:is|was) drawn to show\b", r"\bnamed each time\b", r"\bis named every time\b",
            r"multipl\w+ (?:it |this |the original p[- ]value |the p[- ]value )?by \(?(?:the )?number of comparisons"]
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#") or PLACEHOLDER.match(ln):
            continue
        for pat in LEAK:
            m = re.search(pat, ln, flags=re.I)
            if m:
                err("(line %d)" % i, "instruction_leak", "...%s..." % ln[max(0, m.start() - 40):m.end() + 40])
    # ---- direction words: a smaller drop must never be called an "additional" one (25.66 is the difference between two drops)
    BAD_DIRECTION = [r"\badditional (?:drop|fall|decrease|reduction)\b", r"\bextra (?:drop|fall|decrease)\b"]
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#"):
            continue
        for pat in BAD_DIRECTION:
            m = re.search(pat, ln, flags=re.I)
            if m:
                err("(line %d)" % i, "direction_wording", "...%s... : say 'smaller drop by X percentage points' for a difference between two drops" % ln[max(0, m.start() - 40):m.end() + 40])
    # ---- text that only repeats numbers, openers that look like item labels, text printed again and again
    full = "\n".join(l for l in lines if not l.startswith("#") and not PLACEHOLDER.match(l))
    for para in re.split(r"\n\s*\n", full):
        for sent in re.split(r"(?<=[.!?])\s+", " ".join(para.split())):
            nums = re.findall(r"(?<![A-Za-z0-9])\d[\d,.]*", sent)
            wrds = re.findall(r"[A-Za-z][A-Za-z'-]*", sent)
            if len(nums) >= 3 and len(wrds) <= 8 and not re.search(r"[=\u00d7|]", sent):
                err("(text)", "number_echo", "a line of numbers with almost no words (write a sentence, or leave it out): ..." + sent[:110])
    abstract_done = False
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        if pt.startswith("**") or pt.startswith("[["):
            continue
        sents = re.split(r"(?<=[.!?])\s+", pt)
        first = re.findall(r"[A-Za-z][A-Za-z'-]*", sents[0]) if sents else []
        VERB = {"ends","end","stops","begins","starts","holds","hold","lies","stands","remains","stay","stays","appears","appear","ends","is","are","was","were","be","been","has","have","had","did","does","do","can","could","will","would","may","might","means","mean","shows","show","gives","give","reads","read","comes","come","rose","fell","fall","falls","drop","dropped","looked","opened","used","found","made","held","stay","stays","go","goes","let","say","said","lets","needs","need","not","no"}
        first_s = sents[0] if sents else ""
        starts_q = re.match(r"^(?:What|How|Why|Where|Which|When|Who)\b", first_s) and first_s.endswith(".") and len(first) <= 9
        no_verb = 0 < len(first) <= 7 and first_s.endswith(".") and not any(w.lower() in VERB for w in first)
        if len(sents) >= 2 and (0 < len(first) <= 3 and first_s.endswith(".") and first_s.rstrip(".") not in ("Key answer", "Background", "Methods", "Results", "Conclusion")):
            err("(text)", "label_like_opener", "paragraph opens with a short label-like phrase (an item title, not a sentence): ..." + pt[:90] + " -> start with a real sentence or delete the phrase")
        elif len(sents) >= 2 and no_verb and not starts_q and first_s.rstrip(".") not in ("Key answer", "Background", "Methods", "Results", "Conclusion") and not re.match(r"^(?:This|These|We|Here|In|At|On)\b", first_s):
            err("(text)", "label_like_opener", "paragraph opens with a phrase that has no verb, like an item title: ..." + first_s[:70] + " -> start with a real sentence or delete the phrase")
        elif len(sents) >= 2 and re.match(r"^(?:The )?(?:source|basis|evidence|question|limits?|answer|reason)\b(?: and the \w+)? (?:of|for|that|on)\b", first_s) and len(first) <= 14 and first_s.endswith(".") and "," not in first_s:
            err("(text)", "label_like_opener", "this paragraph starts with a noun phrase that is an item title, not a sentence ('" + first_s[:70] + "'). Start with a real sentence that says something, or delete the phrase")
        elif len(sents) >= 2 and starts_q:
            err("(text)", "label_like_opener", "this paragraph starts with a title-like phrase ('" + first_s[:70] + "'). Item titles are for you, not for the report: start with a real sentence, or delete the phrase")
    def shingles(txt):
        w = re.findall(r"[A-Za-z0-9'-]+", txt.lower())
        out = {}
        for i in range(len(w) - 9):
            out[" ".join(w[i:i + 10])] = out.get(" ".join(w[i:i + 10]), 0) + 1
        return out
    total = {}
    for e, ls in body.items():
        sec_txt = "\n".join(l for l in ls if not l.startswith("#") and not PLACEHOLDER.match(l))
        sh = shingles(sec_txt)
        for k, v in sh.items():
            total[k] = total.get(k, 0) + v
        again = [k for k, v in sh.items() if v >= 2]
        if again:
            err(e, "repeated_text", "the same 10 words appear twice in this one section (a sentence or list written again): ..." + again[0][:100])
    # a sentence written twice in other words (same words, more than 70% overlap) inside one section
    for e, ls in body.items():
        sec_txt = " ".join(l for l in ls if not l.startswith("#") and not PLACEHOLDER.match(l))
        sl = [x for x in re.split(r"(?<=[.!?])\s+", sec_txt) if len(re.findall(r"[A-Za-z]+", x)) >= 8]
        ws = [set(re.findall(r"[a-z0-9]+", x.lower())) for x in sl]
        done = False
        for i in range(len(sl)):
            for j in range(i + 1, len(sl)):
                if len(ws[i] & ws[j]) / float(len(ws[i] | ws[j])) >= 0.6 and not done:
                    err(e, "repeated_sentence", "two sentences say the same thing: '" + sl[i][:70] + "' / '" + sl[j][:70] + "' -> keep one")
                    done = True
    # the paragraph right after [[TABLE n]] must not list the table again (6 or more numbers, 70% of them already in the table)
    import csv as _csv
    for e, ls in body.items():
        for k, ln in enumerate(ls):
            m = re.match(r"^\s*\[\[TABLE (\d+)\]\]\s*$", ln)
            if not m:
                continue
            tp = os.path.join("report", "assets", "tables", "table%s.csv" % m.group(1))
            if not os.path.exists(tp):
                continue
            tnums = set(re.findall(r"\d[\d,.]*\d|\d", open(tp, encoding="utf-8-sig").read()))
            j = k + 1
            while j < len(ls) and not ls[j].strip():
                j += 1
            para = []
            while j < len(ls) and ls[j].strip() and not PLACEHOLDER.match(ls[j]) and not ls[j].startswith("#"):
                para.append(ls[j]); j += 1
            nums = re.findall(r"(?<![A-Za-z0-9])\d[\d,.]*\d|(?<![A-Za-z0-9])\d", " ".join(para))
            if len(nums) >= 6 and sum(1 for x in nums if x in tnums) >= 0.7 * len(nums):
                err(e, "table_relisted", "the paragraph after Table %s lists the table's numbers again (%d numbers, most already in the table): say what the table shows in plain words, do not copy its cells" % (m.group(1), len(nums)))
    # any paragraph that copies the numbers of a table placed in the same section (4 or more numbers with a decimal point or 3+ digits, 70% of them in the table)
    for e, ls in body.items():
        tnums = set()
        for ln in ls:
            m = re.match(r"^\s*\[\[TABLE (\d+)\]\]\s*$", ln)
            if m:
                tp = os.path.join("report", "assets", "tables", "table%s.csv" % m.group(1))
                if os.path.exists(tp):
                    tnums |= set(re.findall(r"\d+\.\d+|\d{3,}", re.sub(r"(?<=\d),(?=\d{3}\b)", "", open(tp, encoding="utf-8-sig").read())))
        if not tnums:
            continue
        for para in re.split(r"\n\s*\n", "\n".join(ls)):
            if "[[" in para or para.startswith("#"):
                continue
            nums = re.findall(r"\d+\.\d+|\d{3,}", re.sub(r"(?<=\d),(?=\d{3}\b)", "", para))
            if len(nums) >= 4 and sum(1 for x in nums if x in tnums) >= 0.7 * len(nums):
                err(e, "table_relisted", "this paragraph repeats the table's numbers (" + ", ".join(nums[:5]) + "...): say what the table shows in plain words and keep only the numbers the key asks for: ..." + " ".join(para.split())[:80])

    # ---- checks added after run_14 (the reader found these although the older checks passed)
    from decimal import Decimal, ROUND_HALF_UP
    def _num_list(t):
        t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)
        return re.findall(r"(?<![\w.])\d+\.\d+|(?<![\w.])\d{3,}", t)
    def _same_number(x, y):
        try:
            dx, dy = Decimal(x), Decimal(y)
        except Exception:
            return x == y
        d = min(-dx.as_tuple().exponent, -dy.as_tuple().exponent)
        q = Decimal(1).scaleb(-d)
        return dx.quantize(q, rounding=ROUND_HALF_UP) == dy.quantize(q, rounding=ROUND_HALF_UP)
    # (a) the paragraphs of a section that holds a table must not list that table's numbers, even when rounded differently (1.0596 for 1.060)
    for e, ls in body.items():
        if sec_key(e) == "Abstract":
            continue
        tn = []
        for ln in ls:
            m = re.match(r"^\s*\[\[TABLE (\d+)\]\]\s*$", ln)
            tp = os.path.join("report", "assets", "tables", "table%s.csv" % m.group(1)) if m else None
            if tp and os.path.exists(tp):
                tn += _num_list(open(tp, encoding="utf-8-sig").read())
        if not tn:
            continue
        for para in re.split(r"\n\s*\n", "\n".join(ls)):
            if "[[" in para or para.startswith("#"):
                continue
            nums = _num_list(para)
            hit = [x for x in nums if any(_same_number(x, y) for y in tn)]
            if len(hit) >= 3 and len(hit) >= 0.6 * len(nums):
                err(e, "table_relisted", "this paragraph copies the numbers of the table in this section (" + ", ".join(hit[:5]) + "...): say in plain words what the table shows and keep only the one or two numbers the key asks for: ..." + " ".join(para.split())[:80])
    # (b) a table must not be retold row by row
    for i, para in enumerate(re.split(r"\n\s*\n", full)):
        pt = " ".join(para.split())
        if re.match(r"^The table (?:lists|shows|gives|holds|has)\b", pt):
            err("(text)", "table_retold", "a paragraph that begins 'The table lists/shows ...' retells the table: say what it means in plain words instead: ..." + pt[:80])
        if len(re.findall(r"\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|last)\s+rows?\b", pt, flags=re.I)) >= 2:
            err("(text)", "table_retold", "the paragraph goes through the table row by row ('the first row ... the second row'): do not retell the table (at the end of 4.4 name the rows by their circled numbers \u2460-\u2465, not 'the third row'): ..." + pt[:80])
    for e, ls in body.items():
        if sec_key(e) != "4.4":
            for ln in ls:
                m = re.search(r"\b(?:same|equal) weight\b|\badds? no new result\b", ln, flags=re.I)
                if m and not ln.startswith("#"):
                    err(e, "table_retold", "a remark on the weight of the table rows belongs only to the end of section 4.4: ..." + ln[max(0, m.start() - 50):m.end() + 40])
    # (c) a formula that has its own [[EQ n]] must not be typed in the prose as well
    pieces = []
    for n in range(1, 6):
        fp = os.path.join("report", "assets", "equations", "eq%d.xml" % n)
        if os.path.exists(fp):
            for t in re.findall(r"<m:t[^>]*>([^<]*)</m:t>", open(fp, encoding="utf-8").read()):
                t = " ".join(t.split())
                if len(t) >= 14:
                    pieces.append((n, t.lower()))
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#") or PLACEHOLDER.match(ln):
            continue
        low = " ".join(ln.lower().split())
        done = False
        for n, t in pieces:
            if t in low and not done:
                err("(line %d)" % i, "formula_in_prose", "the formula of [[EQ %d]] is also typed in the text ('%s'): the equation object is the only place for it; write in words what it computes" % (n, t[:50]))
                done = True
        if not done and re.search(r"=\s*[^.;]{0,120}[\u00d7\u00f7]|[\u00d7\u00f7][^.;]{0,120}=", ln):
            err("(line %d)" % i, "formula_in_prose", "a formula or calculation is typed in the text (an '=' with a multiplication/division): put it in an [[EQ n]] equation, or say it in words: ..." + ln[:90])
    # (d) a paragraph must not open with a figure's title as its first sentence
    titles = []
    # cards are separate files in the repository (skill/cards/fig*.md) but ONE file in a run folder (skill/cards_all.md)
    _card_files = sorted(glob.glob(os.path.join("skill", "cards", "fig*.md"))) + [x for x in [os.path.join("skill", "cards_all.md")] if os.path.exists(x)]
    for fp in _card_files:
        for m in re.finditer(r"\uadf8\ub9bc \uc18d \uc601\uc5b4 \uc81c\ubaa9\*\*: \"([^\"]+)\"", open(fp, encoding="utf-8").read()):
            if m.group(1) not in titles:
                titles.append(m.group(1))
    assert titles, "figure titles not found in skill/cards or skill/cards_all.md: the figure_title_opener check would do nothing"
    def _words(x):
        return set(re.findall(r"[a-z0-9]+", x.lower()))
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        first_s = re.split(r"(?<=[.!?])\s+", pt)[0] if pt else ""
        fw = _words(first_s)
        for t in titles:
            tw = _words(t)
            _sw = set("the a an and or of to in on at for with by from as is are was were be been it its this that these those which who than then so but not no nor if when while where there here we our us they them their can could may might will would should do does did has have had into over under about between both each other such only also just more most less any all one two".split())
            fc, tc = set(w for w in fw if w not in _sw and len(w) > 2), set(w for w in tw if w not in _sw and len(w) > 2)
            if tw and len(tw) >= 3 and (len(fw & tw) / float(len(fw | tw)) >= 0.7 or (len(fc) >= 3 and len(tc) >= 3 and len(fc & tc) / float(min(len(fc), len(tc))) >= 0.6 and len(first_s.split()) <= 22)):
                err("(text)", "figure_title_opener", "the paragraph opens with a figure title as its first sentence ('%s'): the figure already carries its title; open with the reading of the figure" % first_s[:80])
                break
    # (e) the same thing said twice in other words (content words, overlap coefficient) inside one section
    STOP = set("the a an and or of to in on at for with by from as is are was were be been it its this that these those which who than then so but not no nor if when while where there here we our us they them their he she his her can could may might will would should do does did has have had into over under about between both each other such only also just more most less any all one two".split())
    for e, ls in body.items():
        if sec_key(e) in ("Abstract", "5"):
            continue
        txt = " ".join(l for l in ls if not l.startswith("#") and not PLACEHOLDER.match(l))
        sents = [x for x in re.split(r"(?<=[.!?])\s+", txt) if len(re.findall(r"[A-Za-z]+", x)) >= 8]
        cw = [set(w for w in re.findall(r"[a-z0-9]+", x.lower()) if w not in STOP and len(w) > 2) for x in sents]
        found = False
        for i in range(len(sents)):
            for j in range(i + 1, len(sents)):
                m = min(len(cw[i]), len(cw[j]))
                if m >= 5 and len(cw[i] & cw[j]) / float(m) >= 0.8 and not found and not (re.search(r"\d", sents[i]) and re.search(r"\d", sents[j])):
                    err(e, "repeated_sentence", "two sentences say the same thing in other words: '" + sents[i][:70] + "' / '" + sents[j][:70] + "' -> keep one")
                    found = True
    # (f) a line that is only an item title: a short label line, or a label with a colon at the start of a line
    for i, ln in enumerate(lines, 1):
        t = ln.strip()
        if not t or t.startswith("#") or PLACEHOLDER.match(t):
            continue
        if re.match(r"^(?:Key answer|Background|Methods|Results|Conclusion)\b", t):
            continue
        prev_blank = i == 1 or not lines[i - 2].strip()
        next_blank = i >= len(lines) or not lines[i].strip() or bool(PLACEHOLDER.match(lines[i].strip()))
        short_alone = prev_blank and next_blank and len(t.split()) <= 7 and t.endswith((".", ":")) and not re.search(r"\d", t) and len(re.findall(r"[A-Za-z]+", t)) >= 2
        if re.match(r"^[A-Z][\w-]*(?: [\w-]+){0,3}:\s*$", t) or short_alone:
            err("(line %d)" % i, "item_title_line", "a line of its own that is only a short title ('%s'): the report has no such lines; join it to a real sentence or delete it" % t[:60])
    # (g) the very same sentence twice anywhere in the report (a paragraph pasted into the wrong place)
    seen_s = {}
    for para in re.split(r"\n\s*\n", full):
        if para.lstrip().startswith("#") or PLACEHOLDER.match(para.strip()):
            continue
        for x in re.split(r"(?<=[.!?])\s+", " ".join(para.split())):
            if len(re.findall(r"[A-Za-z]+", x)) >= 8:
                k = re.sub(r"[^a-z0-9 ]", "", x.lower())
                seen_s[k] = seen_s.get(k, 0) + 1
    for k, v in seen_s.items():
        if v >= 2:
            err("(all)", "duplicate_sentence", "the same sentence appears %d times: '%s' -> one place only (a paragraph may have been pasted into the wrong section)" % (v, k[:70]))
            break
    # (h) a paragraph that starts by describing the drawing, or that starts as a fragment
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        if not pt or pt.startswith("#") or PLACEHOLDER.match(pt):
            continue
        if re.match(r"^(?:The|This) (?:figure|chart|plot|graph|panel|diagram)\b", pt):
            err("(text)", "figure_description_opener", "the paragraph starts by describing the drawing ('%s'): say what the figure shows as a result (a finding), do not describe the drawing" % pt[:70])
        if re.match(r"^\d+(?:\.\d+)?\s+(?:if|when|means|is|are|was|were)\b", pt):
            err("(text)", "fragment_start", "the paragraph starts as a cut-off fragment ('%s'): write a full sentence with a subject" % pt[:60])
    # (i) long table-cell numbers (4 or more decimals) that the answer key does not use were copied from a table
    _kt = ""
    for kf in glob.glob(os.path.join("skill", "answer_key", "0*.md")):
        _kt += open(kf, encoding="utf-8").read()
    if _kt:
        _bad = sorted(set(t for t in re.findall(r"(?<![\d.])\d+\.\d{4,}(?!\d)", full) if t not in _kt))
        if _bad:
            err("(all)", "table_cell_number", "numbers with many decimals that are in a table but not in the answer key: " + ", ".join(_bad[:6]) + " -> do not retell table cells in the text")
    # (j) checks added after run_17 (the reader found these although every older check passed)
    _VERBS = set("is are was were be been am has have had do does did can could will would may might means mean shows show gives give reads read comes come rose fell fall falls drop dropped looked opened used found made held stay stays go goes let say said lets needs need ends end stops begins starts holds hold lies stands remains appears appear differ differs differed passes pass passed move moved moves ran run runs gave took take takes taken see saw seen carry carries carried tell tells told come came belong belongs includes include included rely relies count counts counted".split())
    # label sentences: a short noun phrase + colon at the start of a sentence ("Attached to breathing or drowsiness: buprenorphine 0, ...")
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        if not pt or pt.startswith("#") or PLACEHOLDER.match(pt):
            continue
        for m in re.finditer(r"(?:^|(?<=[.!?])\s+)((?:[A-Z][A-Za-z'\-]*)(?:\s+[A-Za-z'\-]+){1,6}):\s+(?=[a-z0-9(])", pt):
            ph = m.group(1)
            ws = [w.lower() for w in re.findall(r"[A-Za-z'\-]+", ph)]
            if any(w in _VERBS for w in ws) or any(w.endswith("ed") for w in ws[1:]) or ws[0] in ("for", "in", "as", "here", "there", "one", "two", "three", "note", "that", "this", "these", "if", "when", "because", "although", "with", "to"):
                continue
            err("(text)", "label_sentence", "a sentence that starts with a label and a colon ('%s: ...'): the report has no labels; write one real sentence with a subject and a verb" % ph[:60])
    # a sentence that only describes the drawing (axes, panels, line thickness), anywhere in a paragraph
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        if not pt or pt.startswith("#") or PLACEHOLDER.match(pt):
            continue
        for sent in re.split(r"(?<=[.!?])\s+", pt):
            if re.match(r"^(?:The |This )?(?:horizontal|vertical|x|y)[- ]axis\b", sent, flags=re.I) or re.match(r"^(?:The |This )?(?:left|right|upper|lower|top|bottom|first|second) panel\b", sent, flags=re.I) \
               or re.match(r"^(?:The )?(?:thickness|colou?r|size|width|height|length|shade) of (?:each|every|the) \w+(?: \w+)? (?:shows|means|marks|stands|tells|is)\b", sent, flags=re.I):
                err("(text)", "figure_description_opener", "a sentence that describes the drawing (axes, panels, thickness): say what the figure found, not how it is drawn: '%s'" % sent[:80])
                break
    # the table is not retold, in any sentence
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        if re.search(r"(?:^|[.!?]\s+)(?:The|This) table (?:shows|lists|gives|holds|has|contains|reports|presents)\b", pt):
            err("(text)", "table_retold", "a sentence says what the table lists/shows: do not retell the table; say what it means in plain words: ..." + pt[:80])
    # 'confirm' is an error unless it is negated ("not confirmed", "could not confirm", "nothing was confirmed")
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#"):
            continue
        for m in re.finditer(r"\bconfirm(?:s|ed|ing)?\b", ln, flags=re.I):
            before = ln[max(0, m.start() - 40):m.start()].lower()
            if not re.search(r"(?:\bnot\b|n't|\bcannot\b|\bnothing\b|\bnever\b|\bno\b|\bunable\b|\bneither\b|\bnor\b|\bwithout\b|\bcould\b[^.]{0,6}\bnot)", before):
                err("(line %d)" % i, "forbidden_verb", "'confirm' is not used for a result (only 'could not be confirmed' is allowed); say what was seen or checked: ..." + ln[max(0, m.start() - 40):m.end() + 40])
    # a sentence that is a list of many codes or names (a resource list)
    for para in re.split(r"\n\s*\n", full):
        for sent in re.split(r"(?<=[.!?])\s+", " ".join(para.split())):
            codes = re.findall(r"\b(?:[A-Z]{3,}[A-Za-z0-9-]*|[A-Z][A-Za-z]*\d[A-Za-z0-9]*|[A-Za-z]+[A-Z][a-z]+[A-Z]\w*)\b", sent)
            if len(set(codes)) >= 8:
                err("(text)", "name_list", "a sentence that lists %d names or codes (resources, genes, accession numbers): the report does not list them in a sentence: ..." % len(set(codes)) + sent[:90])
    # a cut-off fragment inside a paragraph: a short sentence that starts with a number and has no verb ("11 papers, 1 document.")
    for para in re.split(r"\n\s*\n", full):
        for sent in re.split(r"(?<=[.!?])\s+", " ".join(para.split())):
            w = re.findall(r"[A-Za-z][A-Za-z'\-]*", sent)
            if sent.endswith(".") and re.match(r"^\d", sent) and 2 <= len(w) <= 8 and not any(x.lower() in _VERBS for x in w) and ";" not in sent and "et al" not in sent:
                err("(text)", "fragment_sentence", "a short sentence that starts with a number and has no verb (a fragment): '%s' -> write a full sentence or delete it" % sent[:70])
    # equation 5 sits right before the table: [[EQ 5]], one lead-in paragraph, [[TABLE 1]]
    for e, ls in body.items():
        if sec_key(e) != "3.2":
            continue
        txt_l = [l.strip() for l in ls]
        if "[[EQ 5]]" in txt_l and "[[TABLE 1]]" in txt_l:
            a, b = txt_l.index("[[EQ 5]]"), txt_l.index("[[TABLE 1]]")
            mid = [l for l in txt_l[a + 1:b] if l]
            if b < a or len(mid) != 1 or len(mid[0].split()) > 70:
                err(e, "marker_order", "in section 3.2 write: the paragraphs of the items S2-1 to S2-3, then [[EQ 5]], then ONE short lead-in line for the table, then [[TABLE 1]]; found %d paragraph(s) between [[EQ 5]] and [[TABLE 1]]" % len(mid) if b > a else "[[TABLE 1]] must come after [[EQ 5]]")
    # (k) checks added after run_18 (the reader found these in a draft whose older checks all passed)
    _NW = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
    for para in re.split(r"\n\s*\n", full):
        pt = " ".join(para.split())
        if not pt or pt.startswith("#") or PLACEHOLDER.match(pt):
            continue
        sents = re.split(r"(?<=[.!?])\s+", pt)
        # a recap sentence that repeats numbers the paragraph already gave
        for k, sent in enumerate(sents):
            if k == 0:
                continue
            nums = re.findall(r"(?<![A-Za-z0-9])\d[\d,.]*\d|(?<![A-Za-z0-9])\d", sent)
            before = " ".join(sents[:k])
            if len(nums) >= 3 and len(sent.split()) <= 24 and all(x in before for x in nums):
                err("(text)", "recap_sentence", "a sentence that only repeats numbers the paragraph already gave (a recap): '%s' -> delete it" % sent[:80])
            if re.match(r"^(?:These|Those|The|This)(?: [\w-]+){0,3} (?:numbers|counts|figures|values|totals|sizes|levels)\s+(?:from [\w\s-]{0,30}?)?(?:are|were|is|was)\b", sent):
                err("(text)", "recap_sentence", "a sentence that announces the numbers of the paragraph ('%s'): put each number in the sentence that carries its point, then stop" % sent[:70])
        # a list whose count does not match the number word in front of it ("The seven are A, B, C, D, E and F")
        for sent in sents:
            m = re.search(r"\b(?:the |these |those )?(two|three|four|five|six|seven|eight|nine)\b[^.:;]{0,30}\b(?:are|were|include|includes)\b\s*:?\s*([^.]*)", sent, flags=re.I)
            if m:
                items = [x.strip() for x in re.split(r",\s*(?:and\s+)?|\s+and\s+", m.group(2)) if x.strip()]
                if 3 <= len(items) <= 12 and all(len(x.split()) <= 3 for x in items) and len(items) != _NW[m.group(1).lower()]:
                    err("(text)", "list_count", "'%s' is followed by a list of %d names: the count and the list must match" % (m.group(1), len(items)))
        for sent in sents:
            if re.match(r"^What [^.:]{0,40}:\s", sent):
                err("(text)", "label_sentence", "a sentence that starts with a question-like label and a colon ('%s'): write one real sentence" % sent[:60])
            if re.search(r"\b(?:are|is|were|was|include|includes)\s*:\s", sent):
                err("(text)", "colon_list", "'... are: ...' introduces a list with a colon: write the items as a sentence: '%s'" % sent[:80])
            w = re.findall(r"[A-Za-z][A-Za-z'\-]*", sent)
            if re.match(r"^(?:In|On|At|For|Of) ", sent) and sent.endswith(".") and 3 <= len(w) <= 8 and not any(x.lower() in _VERBS or x.lower().endswith("ed") for x in w[1:]):
                err("(text)", "fragment_sentence", "a short sentence without a verb (a fragment): '%s' -> write a full sentence or delete it" % sent[:70])
            if re.search(r"\((?:left|right|top|bottom|upper|lower)\)", sent):
                err("(text)", "figure_description_opener", "a sentence that points to a panel position: say what was found, not where it is drawn: '%s'" % sent[:80])
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#") or PLACEHOLDER.match(ln):
            continue
        m = re.search(r"(?<![A-Z.])\b[a-z]{2,}[.!?](?=[A-Z][a-z]{2,})", ln)
        if m and "et al" not in ln[max(0, m.start() - 8):m.end()]:
            err("(line %d)" % i, "run_on", "two sentences are glued together without a space: ...%s..." % ln[max(0, m.start() - 20):m.end() + 20])
    # (l) where each figure / table / equation stands: counted in text paragraphs of its section
    # (blank-line separated blocks; headings and other markers are not counted). Positions are those of the Korean final.
    MARKER_POS = {
        "EQ 1": ("3.1", (1,)), "EQ 2": ("3.1", (1,)), "EQ 3": ("3.1", (5,)), "EQ 4": ("3.1", (5,)), "EQ 5": ("3.2", (3,)),
        "FIGURE 1": ("1", (4,)), "FIGURE 2": ("2.1", (8,)), "FIGURE 3": ("2.2", (0,)), "FIGURE 4": ("2.2", (5,)),
        "FIGURE 5": ("3.1", (2,)), "FIGURE 6": ("3.1", (6,)), "FIGURE 7": ("3.3", (2, 3)), "FIGURE 8": ("3.5", (3, 4)),
        "FIGURE 9": ("3.6", (2,)), "FIGURE 10": ("4.1", (7,)), "FIGURE 11": ("4.3", (1,)), "FIGURE 12": ("4.3", (3,)),
        "FIGURE 13": ("4.3", (4,)), "FIGURE 14": ("4.4", (2, 3)),
        "TABLE 1": ("3.2", (4,)), "TABLE 2": ("3.3", (1,)), "TABLE 3": ("3.4", (7,)), "TABLE 4": ("3.5", (1,)),
        "TABLE 5": ("3.7", (1,)), "TABLE 6": ("4.4", (1,)),
    }
    _sec, _n, _seen = None, 0, {}
    for ln in lines:
        if ln.startswith("## "):
            _m = re.match(r"^## (\d+(?:\.\d+)?)\b", ln)
            _sec = _m.group(1) if _m else ln[3:12]
            _n = 0
            continue
        if ln.startswith("###") or not ln.strip():
            continue
        _mm = re.match(r"^\[\[((?:FIGURE|TABLE|EQ) \d+)\]\]\s*$", ln.strip())
        if _mm:
            _seen[_mm.group(1)] = (_sec, _n)
        elif _sec is not None and not ln.lstrip().startswith("|"):
            _n += 1
    for _k, (_ws, _wn) in MARKER_POS.items():
        if _k in _seen and (_seen[_k][0] != _ws or _seen[_k][1] not in _wn):
            err("(text)", "marker_position", "[[%s]] belongs in section %s right after text paragraph %s of that section (blank-line separated blocks; headings and markers are not counted); it stands after paragraph %s of section %s" % (_k, _ws, " or ".join(str(x) for x in _wn), _seen[_k][1], _seen[_k][0]))
    # (m) formulas retold in words, and a paragraph that says again what another paragraph of the section said
    _secs, _cur = {}, None
    for ln in lines:
        if ln.startswith("## "):
            _cur = ln[3:].split(" ")[0].rstrip(".")
            _secs[_cur] = [""]
        elif _cur is not None:
            if not ln.strip() or ln.startswith("###") or re.match(r"^\[\[", ln.strip()):
                _secs[_cur].append("")
            else:
                _secs[_cur][-1] += " " + ln.strip()
    for _k, _ps in _secs.items():
        _ps = [p_ for p_ in (x.strip() for x in _ps) if p_]
        _secs[_k] = _ps
        for p_ in _ps:
            if re.search(u"\u00f7", p_) or re.search(u"\\)\\s*\u00d7|\\d\\s*\u2212\\s*\\d\\s*\\+", p_) or re.search(r"\bEquation \d gives [^.]{0,90}:\s", p_):
                err("(text)", "formula_retold", "a formula is written out in words or symbols in a sentence; the formula stands only in [[EQ n]]: '%s'" % p_[:90])
        _words = [set(w for w in re.findall(r"[a-z][a-z\-]{3,}|\d+(?:\.\d+)?%?", p_.lower())) for p_ in _ps]
        for i in range(len(_ps)):
            for j in range(i + 1, len(_ps)):
                a_, b_ = _words[i], _words[j]
                small = min(len(a_), len(b_))
                if small >= 8 and len(a_ & b_) >= 0.7 * small:
                    err("(text)", "duplicated_paragraph", "section %s has a paragraph that says again what another paragraph of it says ('%s' / '%s'): keep one" % (_k, _ps[i][:50], _ps[j][:50]))
    if _secs.get("4.3"):
        _first = _secs["4.3"][0].lower()
        if "possib" not in _first or "could not" not in _first:
            err("(text)", "p1_incomplete", "the first paragraph of section 4.3 (the one before [[FIGURE 11]]) must be complete in itself: it ends by saying the link stays possible but could not be confirmed with this data")
    over = [k for k, v in total.items() if v >= 4]
    if over:
        err("(all)", "repeated_text", "the same 10 words appear 4 or more times in the report: ..." + over[0][:100])
    if "references" in " ".join(heads):
        err("References", "references_written", "do not write a reference list; the builder adds it")

    # ---- numbers
    allowed, listed = set(), []
    if os.path.exists(numbers_path):
        ntext = open(numbers_path, encoding="utf-8").read()
        for t in tokens(ntext):
            allowed.add(t)
            listed.append(t)
    clean = []
    for ln in lines:
        if ln.startswith("#") or PLACEHOLDER.match(ln):
            continue
        s = re.sub(r"\b(?:Figures?|Tables?|Eq\w*|Sections?|section|Path|Paths)\s+[\dA-C][\d.–,\sandA-C-]*", " ", ln)
        s = re.sub(r"\b(?:19|20)\d\d\b", " ", s)
        s = re.sub(r"\b\d+(?:st|nd|rd|th)\b", " ", s)
        clean.append(s)
    ctext = "\n".join(clean)
    draft_tokens = set(tokens(ctext))
    unknown = sorted(t for t in draft_tokens if t not in allowed and not (re.fullmatch(r"\d+", t) and int(t) <= 40))
    if unknown:
        # numbers that are in neither the numbers table nor the answer key come from the figure cards (what the artist drew), which are not the report's
        keyn = set()
        for kf in glob.glob(os.path.join("skill", "answer_key", "*.md")):
            keyn |= set(tokens(open(kf, encoding="utf-8").read()))
        outside = [t for t in unknown if t not in keyn] if keyn else []
        if outside:
            err("(all)", "number_not_in_key", "numbers that are in neither report/numbers.md nor the answer key (they come from the figure descriptions, which are for the drawing, not for the report): " + ", ".join(outside) + " -> delete the sentence that carries them")
        rest = [t for t in unknown if t not in outside]
        if rest:
            warn("(all)", "number_not_in_table", ", ".join(rest))
    big = sorted({t for t in set(listed) if ("." in t or len(t) >= 3) and t not in draft_tokens})
    if big:
        warn("(all)", "number_missing_in_draft", ", ".join(big))

    # ---- sentences that the answer-key model itself contains are not flagged again for STYLE rules (the model is the approved text;
    # structure rules - headings, markers, numbers, paragraph counts - are never suppressed)
    model_path = os.path.join("skill", "answer_key", "model_en", "model_draft.md")
    STYLE = {"instruction_leak", "direction_wording", "number_echo", "label_like_opener", "repeated_text", "repeated_sentence",
             "duplicate_sentence", "duplicated_paragraph", "figure_title_opener", "label_sentence", "figure_description_opener",
             "forbidden_verb", "recap_sentence"}
    if errors and os.path.exists(model_path) and not os.environ.get("CHECK_DRAFT_NO_BASELINE") \
            and os.path.abspath(draft_path) != os.path.abspath(model_path):
        import subprocess, tempfile, shutil
        tmp = tempfile.mkdtemp()
        try:
            shutil.copy(model_path, os.path.join(tmp, "model.md"))
            env = dict(os.environ, CHECK_DRAFT_NO_BASELINE="1")
            subprocess.run([sys.executable, os.path.abspath(__file__), os.path.join(tmp, "model.md"), os.path.abspath(numbers_path)],
                           env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            def sig(x):
                sec = "" if x["section"].startswith("(") else x["section"]
                return x["kind"] + "|" + sec + "|" + re.sub(r"\s+", " ", re.sub(r"\(line \d+\)", "", x["detail"])).strip()[:240]
            base = set(sig(x) for x in json.load(open(os.path.join(tmp, "check_model.json"), encoding="utf-8")).get("errors", []) if x["kind"] in STYLE)
            kept = [x for x in errors if not (x["kind"] in STYLE and sig(x) in base)]
            if len(kept) != len(errors):
                print("style findings that are the same as in the answer-key model (not flagged): %d" % (len(errors) - len(kept)))
            errors[:] = kept
        except Exception as e:
            print("model baseline not available:", e)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    words = len(re.findall(r"[A-Za-z][A-Za-z'-]*", text))
    result = {"draft": draft_path, "words": words, "errors": errors, "warnings": warnings,
              "n_errors": len(errors), "n_warnings": len(warnings)}
    out = os.path.join(os.path.dirname(draft_path) or ".", "check_" + os.path.splitext(os.path.basename(draft_path))[0].replace("draft_", "") + ".json")
    json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"words={words} errors={len(errors)} warnings={len(warnings)} -> {out}")
    for x in errors[:60]:
        print("ERROR  ", x["section"], "|", x["kind"], "|", x["detail"])
    for x in warnings[:40]:
        print("WARN   ", x["section"], "|", x["kind"], "|", x["detail"][:160])
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
