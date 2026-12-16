#!/usr/bin/env python3
"""Join the 20 section files of a draft into one markdown file.
Usage: python experiment/assemble_draft.py report/draft_v1      ->  report/draft_v1.md
Files are joined in file-name order (00_abstract.md, 10_introduction.md, ...).
Only files whose name starts with one of the 20 section numbers are used:
00 10 20 21 22 30 31 32 33 34 35 36 37 40 41 42 43 44 45 50.
If two files start with the same number, the one written last is used and the older one is ignored.
Any other file in the folder is ignored and listed (with --tidy they are moved to report/_scratch/<folder>_ignored/) (a leftover note or a copy of a section does not enter the draft)."""
import io as _io, sys as _sys
if getattr(_sys.stdout, "encoding", "utf-8") and _sys.stdout.encoding.lower().replace("-", "") != "utf8":  # a Korean/cp949 console cannot print dashes or accents: never crash while printing a refusal
    _sys._keep = (_sys.stdout, _sys.stderr)  # keep the old streams alive: closing them would close the buffer
    _sys.stdout = _io.TextIOWrapper(_sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
    _sys.stderr = _io.TextIOWrapper(_sys.stderr.buffer, encoding="utf-8", errors="replace", line_buffering=True)
import os
import sys

OK = ["00", "10", "20", "21", "22", "30", "31", "32", "33", "34", "35", "36", "37", "40", "41", "42", "43", "44", "45", "50"]
tidy = "--tidy" in sys.argv
d = [a for a in sys.argv[1:] if not a.startswith("--")][0].rstrip("/\\")
files = sorted(f for f in os.listdir(d) if f.endswith(".md") and f[:2] in OK and f[2:3] == "_")
ignored = sorted(f for f in os.listdir(d) if f not in files)
seen = {}
for f in files:
    seen.setdefault(f[:2], []).append(f)
older = []
for k, v in list(seen.items()):
    if len(v) > 1:  # two files for one section: the one written last is the section (Solar cannot delete files)
        v.sort(key=lambda f: os.path.getmtime(os.path.join(d, f)))
        older += v[:-1]
        seen[k] = v[-1:]
files = [f for f in files if f not in older]
ignored = sorted(set(ignored) | set(older))
missing = [n for n in OK if n not in seen]
parts = []
import re
stripped = 0
for f in files:
    txt = open(os.path.join(d, f), encoding="utf-8").read()
    kept = []
    for ln in txt.splitlines():
        if re.match(r"^#+\s*\d\d_\S*\.md\s*$", ln.strip()):  # a file name written as a heading is not text of the report
            stripped += 1
            continue
        if re.match(r"^\[\[(FIGURE|TABLE|EQ) \d+\]\]\s*$", ln.strip()):  # a marker line is its own paragraph: blank line before and after
            kept += ["", ln.strip(), ""]
            continue
        kept.append(ln)
    parts.append(re.sub(r"\n{3,}", "\n\n", "\n".join(kept)).strip())
out = d + ".md"
open(out, "w", encoding="utf-8").write("\n\n".join(parts) + "\n")
print("wrote %s from %d files" % (out, len(files)))
if stripped:
    print("NOTE: %d lines that were only a file name (like '## 20_data.md') were left out of the draft; delete them from the section files" % stripped)
if ignored:
    print("IGNORED (not one of the 20 section files): " + ", ".join(ignored))
if missing:
    print("MISSING section files starting with: " + ", ".join(missing))
if tidy and ignored:
    import shutil
    dest = os.path.join(os.path.dirname(d) or ".", "_scratch", os.path.basename(d) + "_ignored")
    os.makedirs(dest, exist_ok=True)
    for f in ignored:
        shutil.move(os.path.join(d, f), os.path.join(dest, f))
    print("TIDY: moved %d ignored files to %s" % (len(ignored), dest))
