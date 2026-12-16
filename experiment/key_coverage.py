#!/usr/bin/env python3
"""Deterministic coverage check of a draft against the answer key (no model judgment).

Usage:  python experiment/key_coverage.py report/draft_v1.md
Prints one line per answer-key item that has a gap and writes report/coverage_<name>.json.
Last line is a fixed token: COVERAGE_OK or COVERAGE_GAPS <n>   (exit 0 / 1).

For every key item it checks, in the section of the draft where the item belongs:
  numbers : each number the key's 'numbers' line asks for (e.g. 25.66, 410, 8EF5)
  terms   : each coded name the key mentions outside its 'do not write' part (e.g. KPIC, OPRM1, GSE92742)
Meaning (is the sentence right?) is NOT checked here; that needs a reader who did not write the text.
"""
import glob
import io
import json
import os
import re
import sys

KEY = "skill/answer_key"
ITEM = re.compile(r"^#{2,3}\s+([A-Z]\d?(?:-\d)?|[A-Z]0-\d|[A-Z]\d+)\.\s")
SEC_HEAD = re.compile(r"^##\s+(\d+(?:\.\d+)?)(?:\s|$)")
LETTER_SEC = {"A": "Abstract", "B": "5", "C": "4.5", "I": "1"}
NUM_LABEL = "**숫자**"          # **숫자**
DONT = "**쓰지 말 것**"  # **쓰지 말 것**
TERM = re.compile(r"\b(?:[A-Z]{2,}[A-Za-z0-9-]*|[A-Za-z]*[A-Z][a-z]+[A-Z][A-Za-z0-9]*|[A-Z][A-Za-z]*\d[A-Za-z0-9]*|[A-Za-z]+\d{3,}[A-Za-z0-9]*)\b")
# coded names that are only words of the report's own wording, not data names
TERM_SKIP = set(["SOURCES", "README", "L", "OK", "AND", "OR", "NOT", "PDF", "DOCX", "CSV", "JSON", "MD", "TBD", "ATC", "CID", "NCT", "PB", "NF", "II", "III", "FAERS", "EC50", "PMC", "NAC", "PMID"])  # FAERS / EC50 are named in the key only to say they are NOT written in the text


def norm(s):
    return (s.replace(",", "").replace("−", "-").replace("’", "'")
            .replace("“", '"').replace("”", '"'))


def _banned_patterns():
    """what check_draft.py forbids in a sentence. A name that check_draft would reject must never be demanded here
    (run_17: this tool demanded rs4680 and four ATC codes while check_draft counted them as errors; Solar could not satisfy both)."""
    import ast
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        tree = ast.parse(io.open(os.path.join(here, "check_draft.py"), encoding="utf-8").read())
    except Exception:
        return []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "LEAK":
            return ast.literal_eval(node.value)
    return []


_BANNED = None


def banned_by_checker(term):
    global _BANNED
    if _BANNED is None:
        _BANNED = _banned_patterns()
    for frame in ("The record carries %s here.", "%s"):
        s = frame % term
        for pat in _BANNED:
            if re.search(pat, s, flags=re.I):
                return True
    return False


def key_blocks():
    """item -> {'section': str, 'numbers': [..], 'terms': [..]}"""
    blocks = {}
    for f in sorted(glob.glob(KEY + "/*.md")):
        cur, sec = None, None
        for ln in io.open(f, encoding="utf-8"):
            m = SEC_HEAD.match(ln)
            if m:
                sec = m.group(1)
                cur = None
                continue
            m = ITEM.match(ln)
            if m:
                cur = m.group(1)
                section = LETTER_SEC[cur[0]] if re.match(r"[ABCI]\d$", cur) else sec
                blocks[cur] = {"section": section, "numbers": [], "terms": []}
                continue
            if ln.startswith("#"):
                cur = None  # every other heading (a table/figure reading block) ends the item above it
                continue
            if not cur:
                continue
            s = ln.strip()
            keep = re.split(r"\*\*\uc4f0\uc9c0 \ub9d0 \uac83[^*]*\*\*", s, 1)[0]  # also the variants "쓰지 말 것(더)", "쓰지 말 것(영어)"
            if s.lstrip("- ").startswith(NUM_LABEL) or (NUM_LABEL + ":") in s:
                seg = s.split(NUM_LABEL + ":", 1)[1] if (NUM_LABEL + ":") in s else s
                seg = re.split(r"\*\*대조\*\*|숫자 대조|\*\*주의|\*\*쓰지|\*\*방향", seg)[0]
                toks = re.findall(r"[A-Za-z]*\d+(?:[.,]\d+)*[A-Za-z0-9]*", seg)
                toks = [x.rstrip(".,") for x in toks if len(re.sub(r"\D", "", x)) >= 2 or re.search(r"[A-Za-z]", x)]
                blocks[cur]["numbers"] += toks
            for t in TERM.findall(keep):
                if t not in TERM_SKIP and len(t) >= 3 and t not in blocks[cur]["terms"] and not banned_by_checker(t):
                    blocks[cur]["terms"].append(t)
    return blocks


def split_sections(text):
    secs, cur = {}, None
    for ln in text.splitlines():
        if ln.startswith("## "):
            h = ln[3:].strip()
            m = re.match(r"(\d+(?:\.\d+)?)\b", h)
            cur = m.group(1) if m else ("Abstract" if h.lower().startswith("abstract") else h)
            secs.setdefault(cur, [])
        elif cur is not None:
            secs[cur].append(ln)
    return dict((k, norm("\n".join(v))) for k, v in secs.items())


BIND_FILE = KEY + "/bindings.md"
NOT_A_COUNT = re.compile(r"(?:Figures?|Tables?|Equations?|Eq\.?|Sections?|Paths?|CID|Step)\s*$", re.I)


def load_bindings():
    fams, cur = [], None
    if not os.path.exists(BIND_FILE):
        return fams
    for ln in io.open(BIND_FILE, encoding="utf-8"):
        m = re.match(r"^##\s+family:\s*(\S+)(\s+strict)?", ln)
        if m:
            cur = {"name": m.group(1), "nums": [], "strict": bool(m.group(2))}
            fams.append(cur)
            continue
        m = re.match(r"^-\s*([-\d.,]+)\s*=\s*(.+?)\s*$", ln)
        if m and cur is not None:
            alts = [a.strip() for a in m.group(2).split("|") if a.strip()]
            cur["nums"].append((m.group(1), re.compile(r"\b(?:" + "|".join(re.escape(a) for a in alts) + ")", re.I)))
    return fams


def sentences(text):
    flat = " ".join(text.split())
    return [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\[(])", flat) if x]


def binding_gaps(text):
    out = []
    for fam in load_bindings():
        for sent in sentences(text):
            occ = []
            for num, _ in fam["nums"]:
                for m in re.finditer(r"(?<![\d.,\-])" + re.escape(num) + r"(?![\d]|[.,]\d)", sent):
                    if not NOT_A_COUNT.search(sent[:m.start()]):
                        occ.append((m.start(), num))
            if not occ:
                continue
            hits = []  # (pos, owner number)
            for num, rx in fam["nums"]:
                for m in rx.finditer(sent):
                    hits.append((m.start(), num))
            if not hits:
                continue
            present = []
            for pos, num in sorted(occ):
                if num not in present:
                    present.append(num)
            small = lambda n: re.fullmatch(r"\d+", n) is not None and int(n) <= 40
            if any(small(n) for n in present) and len(present) < 3:
                continue  # a lone small integer is too often something else; judge only listings of the family
            own = dict((n, any(h[1] == n for h in hits)) for n in present)
            wrong = []
            for pos, num in occ:
                owner, hpos = min(((h[1], h[0]) for h in hits), key=lambda h: abs(h[1] - pos))
                if owner == num:
                    continue
                if own[num] or (len(present) == 1 and not small(num) and abs(hpos - pos) <= 60):
                    wrong.append(num)
            if len(present) >= 3 or (fam.get("strict") and len(present) >= 2):
                wrong += [n for n in present if not own[n]]  # a listing of the family must name every item
            for n in present:
                if not own[n] and len(present) >= 2 and n not in wrong and len(present) < 3:
                    out.append({"item": "bindings", "kind": "binding_unnamed", "what": n, "section": "-",
                                "say": "bindings(%s): the number %s has no name of its own in this sentence (advice: say which one it is): \"%s\"" % (fam["name"], n, sent[:140])})
            if not wrong:
                continue
            first_hit = {}
            for pos, owner in sorted(hits):
                if owner in present and owner not in first_hit:
                    first_hit[owner] = pos
            order_by_label = [n for n, _ in sorted(first_hit.items(), key=lambda kv: kv[1])]
            if all(own.values()) and len(present) > 1 and order_by_label == present:
                continue
            for num in sorted(set(wrong)):
                out.append({"item": "bindings", "kind": "binding_mismatch", "what": num, "section": "-",
                            "say": "bindings(%s): the number %s is next to the wrong name here: \"%s\"" % (fam["name"], num, sent[:160])})
    return out


REQ_FILE = KEY + "/required_words.md"
PLACE = re.compile(r"^\s*\[\[(?:FIGURE|TABLE|EQ)\s+\d+\]\]\s*$")


def section_paragraphs(text):
    secs = {}
    cur = None
    for ln in text.splitlines():
        if ln.startswith("## "):
            h = ln[3:].strip()
            m = re.match(r"(\d+(?:\.\d+)?)\b", h)
            cur = m.group(1) if m else ("Abstract" if h.lower().startswith("abstract") else h)
            secs[cur] = [[]]
        elif cur is not None:
            if not ln.strip():
                secs[cur].append([])
            elif PLACE.match(ln) or ln.startswith("### ") or re.match(r"^\*\*[^*]+\*\*\s*$", ln.strip()):
                secs[cur].append([])
            else:
                secs[cur][-1].append(ln.strip())
    return dict((k, [" ".join(p) for p in v if p]) for k, v in secs.items())


def word_gaps(text):
    out = []
    if not os.path.exists(REQ_FILE):
        return out
    paras = section_paragraphs(text)
    for ln in io.open(REQ_FILE, encoding="utf-8"):
        m = re.match(r"^-\s*(\S+)\s*@(\d+|sec[\d.]+)\s*=\s*(.+?)\s*$", ln)
        if not m:
            continue
        item, n_raw, words = m.group(1), m.group(2), [w.strip() for w in m.group(3).split(";") if w.strip()]
        if n_raw.startswith("sec"):  # anywhere in that whole section
            sec = n_raw[3:]
            para = " ".join(paras.get(sec, [])).lower()
            n = 0
        else:
            n = int(n_raw)
            sec = LETTER_SEC.get(item[0]) if re.match(r"[ABC]\d$", item) else None
            plist = paras.get(sec, [])
            para = plist[n - 1].lower() if len(plist) >= n else ""
        for w in words:
            if not any(alt.strip().lower() in para for alt in w.split("/")):
                out.append({"item": item, "kind": "word_absent", "what": w, "section": sec,
                            "say": "%s: %s of %s should contain %s (a point of this item); it does not" % (item, ("paragraph %d" % n) if n else "the text", "the Abstract" if sec == "Abstract" else "section " + str(sec), " or ".join("'%s'" % a.strip() for a in w.split("/")))})
    return out


def gaps(draft_path):
    text = io.open(draft_path, encoding="utf-8").read()
    secs = split_sections(text)
    whole = norm(text)
    out = []
    for item, b in key_blocks().items():
        body = secs.get(b["section"], "")
        for x in b["numbers"]:
            if norm(x) not in whole:
                out.append({"item": item, "kind": "number_absent", "what": x, "section": b["section"],
                            "say": "%s: the number %s is not in the draft at all; it belongs in section %s" % (item, x, b["section"])})
            elif norm(x) not in body:
                out.append({"item": item, "kind": "number_elsewhere", "what": x, "section": b["section"],
                            "say": "%s: the number %s is in the draft but not in section %s, where this item is" % (item, x, b["section"])})
        for t in b["terms"]:
            if t.lower() not in whole.lower():
                out.append({"item": item, "kind": "term_absent", "what": t, "section": b["section"],
                            "say": "%s: the name %s is not in the draft; it belongs in section %s" % (item, t, b["section"])})
            elif t.lower() not in body.lower():
                out.append({"item": item, "kind": "term_elsewhere", "what": t, "section": b["section"],
                            "say": "%s: the name %s is in the draft but not in section %s, where this item is" % (item, t, b["section"])})
    for sec_text in [whole]:
        out += binding_gaps(sec_text)
    out += word_gaps(text)
    return out


def main():
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    g = gaps(path)
    name = os.path.splitext(os.path.basename(path))[0].replace("draft_", "")
    outp = os.path.join(os.path.dirname(path) or ".", "coverage_%s.json" % name)
    json.dump(g, io.open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for x in g[:60]:
        print(x["kind"].upper(), "|", x["say"])
    hard = [x for x in g if x["kind"].endswith("_absent") or x["kind"] in ("binding_mismatch",)]
    print("COVERAGE_OK" if not hard else "COVERAGE_GAPS %d" % len(hard), "(soft: %d in another section)" % (len(g) - len(hard)))
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
