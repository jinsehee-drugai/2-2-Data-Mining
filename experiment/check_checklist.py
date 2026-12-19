#!/usr/bin/env python3
"""Check ONE checklist file right after writing it (stage 2). Same quote rule as finish_stage.py 2, applied to one section.
Usage: python experiment/check_checklist.py report/draft_v2_checks/<section file>.md
Prints REFUSED lines (fix them now, in that checklist file only) or CHECKLIST_OK. It writes nothing except report/draft_vN.md."""
import io as _io, sys as _sys
if getattr(_sys.stdout, "encoding", "utf-8") and _sys.stdout.encoding.lower().replace("-", "") != "utf8":
    _sys._keep = (_sys.stdout, _sys.stderr)
    _sys.stdout = _io.TextIOWrapper(_sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
    _sys.stderr = _io.TextIOWrapper(_sys.stderr.buffer, encoding="utf-8", errors="replace", line_buffering=True)
import os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finish_stage as fs
import key_coverage


def main():
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit("usage: python experiment/check_checklist.py report/draft_v2_checks/<section file>.md")
    path = os.path.normpath(sys.argv[1])
    vdir_name = os.path.basename(os.path.dirname(path))              # draft_v2_checks
    m = re.match(r"draft_v(\d+)_checks$", vdir_name)
    if not m:
        sys.exit("the checklist file must be inside report/draft_vN_checks/")
    n, name = m.group(1), os.path.basename(path)
    sec_file = os.path.join(fs.R, "draft_v" + n, name)
    if not os.path.isfile(sec_file):
        sys.exit("no section file %s: the checklist file name must equal a section file name" % sec_file)
    subprocess.run([sys.executable, os.path.join("experiment", "assemble_draft.py"), os.path.join(fs.R, "draft_v" + n)], stdout=subprocess.PIPE)
    draft = os.path.join(fs.R, "draft_v%s.md" % n)
    secs = key_coverage.split_sections(io_read(sec_file))
    items = fs.key_items()
    expected = set(k for k, b in items.items() if b["section"] in secs)
    present = set(re.findall(r"^\W*([A-Z]+\d*(?:-\d+)?)\s*\|", io_read(path), re.M))
    tmp = tempfile.mkdtemp()
    try:
        shutil.copy2(path, os.path.join(tmp, name))
        misses = fs.evidence_misses(draft, tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    want = expected | (present & set(items))
    shown = [x for x in misses if x.split(":")[0] in want or x.startswith("HOW TO FIX")]
    if any(x.startswith("HOW TO FIX") for x in shown) and sum("not in the draft" in x for x in shown) < 2:
        shown = [x for x in shown if not x.startswith("HOW TO FIX")]
    if not shown:
        if not expected:
            print("NOTHING_TO_CHECK %s: this section file has no check items of its own, so there is nothing here to fix. "
                  "This is not an error and not a refusal. Go on to the next checklist file." % name)
        else:
            print("CHECKLIST_OK %s: %d items of this section have a quoted sentence that is in the draft" % (name, len(expected)))
        return
    print("REFUSED %s: fix these lines in this checklist file now, then run this check again:" % name)
    for x in shown:
        print(" -", x)
    sys.exit(1)


def io_read(p):
    return _io.open(p, encoding="utf-8").read()


main()
