#!/usr/bin/env python3
"""Write the five equations as Word equation fragments (OMML) and a plain-text list.

Output: report/assets/equations/eq1.xml ... eq5.xml and report/assets/equations.json
Each eqN.xml is one <m:oMathPara> element (namespaces declared) that a builder can
parse and append to a paragraph. The plain text in equations.json is the fallback.
The equations are the same as in the Korean final report (3.1 two, 3.1 two, 3.2 one).
"""
import json
import os

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
RPR = ('<m:rPr><m:nor m:val="1"/></m:rPr><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/></w:rPr>')


def run(t):
    return f'<m:r>{RPR}<m:t xml:space="preserve">{t}</m:t></m:r>'


def frac(num, den):
    return f'<m:f><m:fPr><m:ctrlPr><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr></m:ctrlPr></m:fPr><m:num>{run(num)}</m:num><m:den>{run(den)}</m:den></m:f>'


def para(inner):
    return f'<m:oMathPara xmlns:m="{M}" xmlns:w="{W}"><m:oMathParaPr><m:jc m:val="center"/></m:oMathParaPr><m:oMath>{inner}</m:oMath></m:oMathPara>'


EQS = {
    1: (para(run("Relative drop in breathing (%) = ") + frac("Baseline \u2212 Lowest breathing", "Baseline") + run(" \u00d7 100")),
        "Relative drop in breathing (%) = (Baseline \u2212 Lowest breathing) / Baseline \u00d7 100"),
    2: (para(run("Difference (percentage points) = Relative drop on the placebo-pretreatment day \u2212 Relative drop on the buprenorphine day")),
        "Difference (percentage points) = Relative drop on the placebo-pretreatment day \u2212 Relative drop on the buprenorphine day"),
    3: (para(run("Adjusted p = Original p \u00d7 (Number of comparisons \u2212 Rank + 1)")),
        "Adjusted p = Original p \u00d7 (Number of comparisons \u2212 Rank + 1)"),
    4: (para(run("Example (opioid-tolerant patients, relative drop): 0.0002438 \u00d7 (6 \u2212 1 + 1) = 0.0015")),
        "Example (opioid-tolerant patients, relative drop): 0.0002438 \u00d7 (6 \u2212 1 + 1) = 0.0015"),
    5: (para(run("Exposure ratio = ") + frac("Exposure area on the day buprenorphine came first", "Exposure area on the day placebo came first")),
        "Exposure ratio = (Exposure area on the day buprenorphine came first) / (Exposure area on the day placebo came first)"),
}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "..", "report", "assets")
    os.makedirs(os.path.join(out, "equations"), exist_ok=True)
    meta = {}
    for n, (xml, text) in EQS.items():
        with open(os.path.join(out, "equations", f"eq{n}.xml"), "w", encoding="utf-8") as f:
            f.write(xml)
        meta[str(n)] = {"file": f"equations/eq{n}.xml", "text": text}
    json.dump(meta, open(os.path.join(out, "equations.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", len(EQS), "equations")


if __name__ == "__main__":
    main()
