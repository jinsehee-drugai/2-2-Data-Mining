# -*- coding: utf-8 -*-
"""Compare a draft with the model draft (skill/answer_key/model_en/model_draft.md), paragraph by paragraph, loosely.
Wording may differ. It reports only
  - a model paragraph whose content words are mostly absent from the same section of the draft (a paragraph was left out or
    replaced by something else), and
  - a draft paragraph whose content words are mostly absent from the same section of the model (a new paragraph/claim).
Usage: python experiment/model_compare.py report/draft_v1.md"""
import io
import os
import re
import sys

MODEL = os.path.join("skill", "answer_key", "model_en", "model_draft.md")
MIN_WORDS = 8
LIMIT = 0.5


def _sec_key(h):
    m = re.match(r"(\d+(?:\.\d+)?)\b", h)
    return m.group(1) if m else ("Abstract" if h.lower().startswith("abstract") else h)


def paragraphs(text):
    out, sec, buf = [], None, []

    def flush():
        if buf and sec is not None:
            t = " ".join(" ".join(buf).split())
            if t and not t.startswith("[["):
                out.append((sec, t))
        del buf[:]
    for ln in text.splitlines():
        if ln.startswith("## "):
            flush()
            sec = _sec_key(ln[3:].strip())
        elif ln.startswith("#"):
            flush()
        elif not ln.strip():
            flush()
        else:
            buf.append(ln.strip())
    flush()
    return out


def words(t):
    return set(w for w in re.findall(r"[a-z0-9][a-z0-9.\-]*", t.lower().replace("−", "-")) if len(w) >= 4 or re.search(r"\d", w))


def gaps(draft_path, model_path=MODEL):
    if not os.path.exists(model_path):
        return ["model draft not found: %s" % model_path]
    mp = paragraphs(io.open(model_path, encoding="utf-8").read())
    dp = paragraphs(io.open(draft_path, encoding="utf-8").read())

    def by_section(ps):
        d = {}
        for s, t in ps:
            d.setdefault(s, []).append(words(t))
        return d
    mpool, dpool = by_section(mp), by_section(dp)

    def best(w, others):
        """largest share of w found in ONE paragraph of the other text, or in two neighbouring paragraphs together"""
        top = 0.0
        for i, o in enumerate(others):
            top = max(top, len(w & o) / float(len(w)))
            if i + 1 < len(others):
                top = max(top, len(w & (o | others[i + 1])) / float(len(w)))
        return top
    msgs = []
    for s, t in mp:
        w = words(t)
        if len(w) < MIN_WORDS:
            continue
        cov = best(w, dpool.get(s, []))
        if cov < LIMIT:
            msgs.append("MODEL_PARAGRAPH_MISSING | section %s | only %d%% of this model paragraph's content is in one place of your section: '%s...' -> write that paragraph (in your own words, same points, numbers and names)" % (s, round(100 * cov), t[:70]))
    for s, t in dp:
        w = words(t)
        if len(w) < MIN_WORDS:
            continue
        cov = best(w, mpool.get(s, []))
        if cov < LIMIT:
            msgs.append("NEW_PARAGRAPH_NOT_IN_MODEL | section %s | only %d%% of this paragraph's content is in one place of the model's same section: '%s...' -> delete it, or move its point to the section where the model has it" % (s, round(100 * cov), t[:70]))
    return msgs


if __name__ == "__main__":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    g = gaps(sys.argv[1])
    for m in g:
        print(m)
    print("MODEL_COMPARE_OK" if not g else "MODEL_COMPARE_GAPS %d" % len(g))
