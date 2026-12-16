#!/usr/bin/env python3
"""List which section files differ between two draft folders.
Usage: python experiment/changed_sections.py report/draft_v1 report/draft_v2"""
import io as _io, sys as _sys
if getattr(_sys.stdout, "encoding", "utf-8") and _sys.stdout.encoding.lower().replace("-", "") != "utf8":  # a Korean/cp949 console cannot print dashes or accents: never crash while printing a refusal
    _sys._keep = (_sys.stdout, _sys.stderr)  # keep the old streams alive: closing them would close the buffer
    _sys.stdout = _io.TextIOWrapper(_sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
    _sys.stderr = _io.TextIOWrapper(_sys.stderr.buffer, encoding="utf-8", errors="replace", line_buffering=True)
import os
import sys

a, b = sys.argv[1], sys.argv[2]
names = sorted(set(f for f in os.listdir(a) + os.listdir(b) if f.endswith(".md")))
n = 0
for f in names:
    pa, pb = os.path.join(a, f), os.path.join(b, f)
    ta = open(pa, encoding="utf-8").read() if os.path.exists(pa) else None
    tb = open(pb, encoding="utf-8").read() if os.path.exists(pb) else None
    if ta != tb:
        n += 1
        print("CHANGED", f)
print("%d of %d files changed" % (n, len(names)))
