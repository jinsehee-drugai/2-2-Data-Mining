#!/usr/bin/env python3
"""Close a stage. Usage: python experiment/finish_stage.py 1|2|3
Refuses (exit 1, prints what is wrong) while the stage's conditions are not met. Only this script writes report/stageN_done.md."""
import io as _io, sys as _sys
if getattr(_sys.stdout, "encoding", "utf-8") and _sys.stdout.encoding.lower().replace("-", "") != "utf8":  # a Korean/cp949 console cannot print dashes or accents: never crash while printing a refusal
    _sys._keep = (_sys.stdout, _sys.stderr)  # keep the old streams alive: closing them would close the buffer
    _sys.stdout = _io.TextIOWrapper(_sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
    _sys.stderr = _io.TextIOWrapper(_sys.stderr.buffer, encoding="utf-8", errors="replace", line_buffering=True)
import json, os, subprocess, sys

R = "report"


def errors_of(name):
    p = os.path.join(R, name)
    if not os.path.exists(p):
        return None
    return json.load(open(p, encoding="utf-8")).get("errors", [])


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import key_coverage
import model_compare


def norm(s):
    return s.replace(",", "").replace("\u2212", "-").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')


def key_items():
    return key_coverage.key_blocks()


def number_misses(draft_path):
    """numbers and coded names the key asks for that the draft does not contain at all.
    Up to 6 waivers in report/number_waivers.md (lines: ITEM what), for key entries that are themselves wrong."""
    waived = []
    wp = R + "/number_waivers.md"
    if os.path.exists(wp):
        for ln in open(wp, encoding="utf-8"):
            parts = ln.split()
            if len(parts) >= 2:
                waived.append((parts[0], norm(parts[1])))
    waived = waived[:6]
    miss = []
    for g in key_coverage.gaps(draft_path):
        if g["kind"] in ("number_absent", "term_absent", "binding_mismatch", "word_absent") and (g["item"], norm(g["what"])) not in waived:
            miss.append(g["say"])
    return miss


def nearest_sentence(quote, draft_text, section):
    """closest real sentence of the draft section to a quoted sentence that is not in the draft"""
    import difflib
    secs = key_coverage.split_sections(draft_text)
    pool = key_coverage.sentences(secs.get(section, "")) or key_coverage.sentences(norm(draft_text))
    best, score = "", 0.0
    q = " ".join(quote.split()).lower()
    for sent in pool:
        r = difflib.SequenceMatcher(None, q, sent.lower()).quick_ratio()
        if r > score:
            best, score = sent, r
    return best[:220]


def evidence_misses(draft_path, vdir):
    """every key item needs a checklist line with a quoted English sentence that really is in the draft"""
    import re
    raw = open(draft_path, encoding="utf-8").read()
    draft = " ".join(norm(raw).split())
    draft_q = draft.replace("'", '"')
    lines = []
    for f in sorted(os.listdir(vdir)):
        if f.endswith(".md"):
            lines += open(os.path.join(vdir, f), encoding="utf-8").read().splitlines()
    miss = []
    blocks = key_items()
    # items made only of equations are covered by their [[EQ n]] place lines (stage 3 puts the equations in);
    # a checklist line for them may say MISSING or quote a sentence next to them, either is accepted
    eq_only = {"S1-2": ("[[EQ 1]]", "[[EQ 2]]")}
    for k, blk in blocks.items():
        if k in eq_only and all(ph in raw for ph in eq_only[k]):
            continue
        ok = False
        bad_quotes = []
        for ln in lines:
            if re.match(r"^\W*%s\s*\|" % re.escape(k), ln):
                if "MISSING" in ln:
                    miss.append("%s: checklist says MISSING: write the missing point into section %s and quote the new sentence" % (k, blk["section"]))
                    ok = True
                    break
                nl = norm(ln)
                # the English quote is also read as the column that starts with | " and ends with " |, because a Korean
                # note in another column may hold its own double quotes and then pair them wrongly; ' and " are the same here
                for q in re.findall(r'"([^"]{20,})"', nl) + re.findall(r'\|\s*"(.{20,}?)"\s*(?=\||$)', nl.rstrip()):
                    qq = " ".join(q.split()).strip(" .")
                    if (qq in draft or qq.replace("'", '"') in draft_q) and len(q.split()) >= 5:
                        ok = True
                    else:
                        bad_quotes.append(qq)
        if not ok:
            if bad_quotes:
                near = nearest_sentence(bad_quotes[0], raw, blk["section"])
                miss.append('%s: your quoted sentence is not in the draft (a quote must be copied letter for letter). Nearest real sentence in section %s: "%s"' % (k, blk["section"], near))
            else:
                miss.append("%s: no checklist line with a quoted sentence (5+ words) copied from section %s of the draft" % (k, blk["section"]))
    if sum("quoted sentence is not in the draft" in m for m in miss) >= 2:
        miss.append("HOW TO FIX THE QUOTES: open each refused checklist line and change only its quote column. Put ONE sentence there "
                    "(not a paragraph), copied exactly from the draft. The nearest real sentence is printed above; you may paste it. "
                    "Do not write a script that makes the checklists and do not retype sentences from memory: retyped sentences come out slightly different and are refused again.")
    return miss


def word_installed():
    """Microsoft Word is needed for the pdf and the page count; it cannot be installed by the agent"""
    try:
        import winreg
        winreg.CloseKey(winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, "Word.Application"))
        return True
    except Exception:
        return False


PDF_COMMAND = ("powershell -NoProfile -ExecutionPolicy Bypass -File experiment/export_pdf.ps1 "
               "-src report/report.docx -pdf report/report.pdf")


def not_the_word_export(pdf, docx_path):
    """why report.pdf is not the pdf Microsoft Word made from report.docx, or None when it is"""
    import re
    try:
        from pypdf import PdfReader
        import docx
    except ImportError:
        return None
    try:
        r = PdfReader(pdf)
        meta = r.metadata or {}
        if "Microsoft" not in str(meta.get("/Producer", "")):
            return "it was not made by Microsoft Word"
        seen = set(re.findall(r"[a-z]{4,}", " ".join((pg.extract_text() or "") for pg in r.pages).lower()))
    except Exception:
        return "it cannot be read as a pdf"
    want = set(re.findall(r"[a-z]{4,}", " ".join(q.text for q in docx.Document(docx_path).paragraphs).lower()))
    share = len(want & seen) / float(max(1, len(want)))
    if share < 0.9:
        return "it holds only %d%% of the words of report.docx" % int(100 * share)
    return None


def refuse(msgs):
    print("NOT DONE:")
    for m in msgs:
        print(" -", m)
    sys.exit(1)


def fresh_check(v):
    """The gate never trusts a check file that Solar could have copied or written itself (run_17 copied check_v2.json to
    check_v3.json): it joins the section files again and runs check_draft.py on the result, then reads that fresh result."""
    d = "%s/draft_v%s" % (R, v)
    if not os.path.isdir(d):
        refuse(["%s/ (the section files) is missing" % d])
    subprocess.run([sys.executable, "experiment/assemble_draft.py", d], stdout=subprocess.PIPE)
    subprocess.run([sys.executable, "experiment/check_draft.py", d + ".md", R + "/numbers.md"], stdout=subprocess.PIPE)
    e = errors_of("check_v%s.json" % v)
    if e is None:
        refuse(["check_draft.py did not produce report/check_v%s.json" % v])
    return e


def copied_checklists(last):
    """a section that changed from draft_v(last-1) to draft_v(last) must have its own new checklist file (not a copy of the old one)"""
    prev = last - 1
    bad = []
    d_new, d_old = "%s/draft_v%d" % (R, last), "%s/draft_v%d" % (R, prev)
    c_new, c_old = "%s/draft_v%d_checks" % (R, last), "%s/draft_v%d_checks" % (R, prev)
    if not (os.path.isdir(d_old) and os.path.isdir(c_old) and os.path.isdir(c_new)):
        return bad
    for f in sorted(os.listdir(d_new)):
        if not f.endswith(".md") or not os.path.exists(os.path.join(d_old, f)):
            continue
        a = open(os.path.join(d_new, f), encoding="utf-8").read()
        b = open(os.path.join(d_old, f), encoding="utf-8").read()
        if a != b:
            ca, cb = os.path.join(c_new, f), os.path.join(c_old, f)
            if os.path.exists(ca) and os.path.exists(cb) and open(ca, encoding="utf-8").read() == open(cb, encoding="utf-8").read():
                bad.append("section file %s was changed in draft_v%d but its checklist in draft_v%d_checks is a copy of the old one: write a new checklist for the changed section (quote the NEW sentences)" % (f, last, last))
    return bad


def check_lock():
    """the rule, key, number, asset and tool files must be byte-for-byte what the run started with"""
    import hashlib
    if not os.path.exists(".lock.json"):
        return []
    lock = json.load(open(".lock.json", encoding="utf-8"))
    bad = []
    outside = os.path.join(os.path.expanduser("~"), "DS_DM", "submission", "_dev", "locks", os.path.basename(os.getcwd()) + ".json")
    if os.path.exists(outside) and json.load(open(outside, encoding="utf-8")) != lock:
        bad.append("CHANGED .lock.json (it no longer equals the copy kept outside the run folder)")
    for rel, h in sorted(lock.items()):
        if not os.path.exists(rel):
            bad.append("MISSING " + rel)
        elif hashlib.sha256(open(rel, "rb").read()).hexdigest() != h:
            bad.append("CHANGED " + rel)
    return bad


def main():
    n = sys.argv[1]
    msgs = []
    drift = check_lock()
    if drift:
        refuse(["LOCK_DRIFT: files that must stay as given were changed or removed (restore them from the original; do not edit rule, key, number, asset or tool files):"] + drift[:10])
    if n == "1":
        e = fresh_check(1)
        if e:
            refuse(["check_v1.json still has %d errors: fix the section files, assemble, check again" % len(e)] +
                   ["%s | %s | %s" % (x["section"], x["kind"], x["detail"][:90]) for x in e[:25]])
        nm = number_misses(R + "/draft_v1.md")
        if nm:
            refuse(["numbers the answer key asks for are missing from draft_v1.md (put them in the section that covers that item):"] + nm[:20])
        mc = model_compare.gaps(R + "/draft_v1.md")
        if mc:
            refuse(["your draft differs from the model draft (skill/answer_key/model_en/model_draft.md) in whole paragraphs: write the missing paragraphs and remove the extra ones (wording may differ, points, numbers and names may not):"] + mc[:12])
        body = "Stage 1 done. draft_v1.md written, 0 errors, all key numbers present, no paragraph missing from or added to the model.\n"
    elif n == "2":
        last = 3 if os.path.isdir(R + "/draft_v3") else 2
        if not os.path.isdir(R + "/draft_v2"):
            refuse(["report/draft_v2/ is missing: copy draft_v1 to draft_v2 and fix it"])
        e = fresh_check(last)
        if last == 3:
            cc = copied_checklists(3)
            if cc:
                refuse(cc[:8])
        if e and last == 2:
            refuse(["check_v2.json has %d errors: fix them, or make draft_v3 (the one extra pass) and check it" % len(e)] +
                   ["%s | %s | %s" % (x["section"], x["kind"], x["detail"][:90]) for x in e[:25]])
        if e:
            refuse(["check_v3.json still has %d errors" % len(e)] + ["%s | %s | %s" % (x["section"], x["kind"], x["detail"][:90]) for x in e[:25]])
        cdir = "%s/draft_v%d_checks" % (R, last)
        if not os.path.isdir(cdir) or len([f for f in os.listdir(cdir) if f.endswith(".md")]) < 20:
            refuse(["%s must hold one checklist file for each of the 20 section files" % cdir])
        if not os.path.exists("%s/revision_notes_v%d.md" % (R, last)):
            refuse(["report/revision_notes_v%d.md missing" % last])
        em = evidence_misses("%s/draft_v%d.md" % (R, last), cdir)
        nm = number_misses("%s/draft_v%d.md" % (R, last))
        if em or nm:
            refuse(["the checklist or the draft still has gaps (fix the section files, then rewrite the checklist lines with exact quoted sentences):"] + (em + nm)[:25])
        mc = model_compare.gaps("%s/draft_v%d.md" % (R, last))
        if mc:
            refuse(["your draft differs from the model draft in whole paragraphs: write the missing paragraphs and remove the extra ones:"] + mc[:12])
        body = "Stage 2 done. Last version: v%d. 0 errors, every key item has a quoted sentence in the draft, all key numbers present.\n" % last
    elif n == "3":
        if os.path.exists("experiment/.draft_final.sha"):
            import hashlib
            hh, nm_ = open("experiment/.draft_final.sha").read().split()
            if not os.path.exists("%s/%s" % (R, nm_)) or hashlib.sha256(open("%s/%s" % (R, nm_), "rb").read()).hexdigest() != hh:
                refuse(["report/%s is not the text that stage 2 finished with (it was edited or cut). Stage 3 never edits the draft. Restore it with: python experiment/assemble_draft.py report/%s  (then build again)" % (nm_, nm_[:-3])])
        has_word = word_installed()
        for f in ("report.docx", "run_report.md", "build_report.py"):
            if not os.path.exists(os.path.join(R, f)):
                refuse(["report/%s missing" % f])
        out = subprocess.run([sys.executable, "experiment/check_docx.py", R + "/report.docx"], stdout=subprocess.PIPE).stdout.decode("utf-8", "replace")
        fails = [l for l in out.splitlines() if l.startswith("FAIL")]
        if fails:
            refuse(["check_docx.py reports %d failures:" % len(fails)] + [l[:150] for l in fails])
        how = ("Do NOT make a pdf yourself and do not check for Word your own way: run exactly this command, then run finish_stage.py 3 again: "
               + PDF_COMMAND + "  (only this command can say NO_WORD; if it fails, tell the user what it printed and stop)")
        pdf = R + "/report.pdf"
        if os.path.exists(pdf):
            why = not_the_word_export(pdf, R + "/report.docx")
            if why:
                os.remove(pdf)
                if has_word:
                    refuse(["report/report.pdf was removed because %s. %s" % (why, how)])
                print("report/report.pdf was removed because %s" % why)
        elif has_word:
            refuse(["report/report.pdf is missing. " + how])
        try:
            from pypdf import PdfReader
            pages = len(PdfReader(R + "/report.pdf").pages)
        except Exception:
            pages = None
        if pages is not None and pages > 20:
            refuse(["report.pdf has %d pages (max 20): body text must be 9 pt and table text 8 pt; if still over 20 pages lower the BODY text once to 8.5 pt (headings, captions, figures stay); see SKILL.md stage 3 step 4" % pages])
        body = "Stage 3 done. report.docx and report.pdf made; check_docx.py all PASS; pages=%s.\n" % pages
        if not has_word:
            body = "Stage 3 done. report.docx made; check_docx.py all PASS. Microsoft Word not found: report.pdf not made, page count NOT checked.\n"
    else:
        refuse(["stage must be 1, 2 or 3"])
    if n in ("1", "2"):  # the section folder keeps only the 20 files that make the draft (older copies and notes are moved to report/_scratch/)
        last_v = "1" if n == "1" else ("3" if os.path.isdir(R + "/draft_v3") else "2")
        subprocess.run([sys.executable, "experiment/assemble_draft.py", "%s/draft_v%s" % (R, last_v), "--tidy"], stdout=subprocess.PIPE)
    if n == "2":  # remember the final draft: stage 3 must build from exactly this text
        import hashlib
        dp = "%s/draft_v%s.md" % (R, last_v)
        open("experiment/.draft_final.sha", "w").write(hashlib.sha256(open(dp, "rb").read()).hexdigest() + " " + os.path.basename(dp) + "\n")
    if n in ("1", "2") and os.path.exists(R + "/number_waivers.md"):  # the reader sees every waiver Solar used
        body += "WAIVERS USED (check them): " + " | ".join(l.strip() for l in open(R + "/number_waivers.md", encoding="utf-8") if l.strip()) + "\n"
    if n == "3":
        body += "Full path of the report (tell the user exactly this, do not guess a path): %s\n" % os.path.abspath(R + "/report.docx")
        if os.path.exists(R + "/report.pdf"):
            body += "Full path of the pdf: %s\n" % os.path.abspath(R + "/report.pdf")
    open("%s/stage%s_done.md" % (R, n), "w", encoding="utf-8").write(body)
    print(body.strip())


if __name__ == "__main__":
    main()
