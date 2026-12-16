# Pharmacogenomic and trial-registry sources

Retrieved 2026-12-11 (ClinPGx) and 2026-12-12 (ClinicalTrials.gov).

## Naming

PharmGKB now serves as **ClinPGx**. `api.pharmgkb.org` fails DNS resolution;
`www.pharmgkb.org` redirects (301) to `clinpgx.org` and returns a JavaScript
shell only. The working endpoint is `https://api.clinpgx.org/v1/`. CPIC
guideline URLs point at `clinpgx.org` and CPIC records name the identifier
field `clinpgxid`. The report therefore writes ClinPGx, not PharmGKB.

## Values used in the report

| Value | Where it comes from |
| --- | --- |
| Buprenorphine PA448685: 22 clinical, 73 variant annotations, 8 genes, level 3 × 21 and level 4 × 1 | `raw/` ClinPGx responses |
| Fentanyl PA449599: 48 clinical, 252 variant annotations, 18 genes, level 2A × 1, level 3 × 45, level 4 × 2 | same |
| Level 1 and 2B: 0 for both. Label annotations: 0 for both | same |
| Strongest annotation across both drugs: CYP3A4 rs2242480, fentanyl, postoperative pain, dosage, level 2A | same |
| Respiratory or sedation annotations: buprenorphine 0, fentanyl 5, all level 3 | same |
| Phenotype hypoventilation annotated only to ABCB1 rs1045642, rs2032582, rs1128503 | same |
| Literature control: 554 records for mu-opioid receptor variation with respiratory depression against 1 curated annotation | Europe PMC, 2026-12-11 |
| NCT03747341: 22 healthy volunteers, 18 to 55 years, smokers and CYP3A4/CYP2C8 inducers or inhibitors excluded | `clinicaltrials_summary.json` |

## Two values that were withdrawn

An earlier reading said 16 of the 22 buprenorphine annotations were sex
findings. That was wrong: the word appeared in the subject-composition text of
`variantAnnotations`. Two are sex findings (OPRD1 rs529520 and rs581111).

An earlier reading said buprenorphine had one respiratory annotation. That was
wrong: the match was background wording. The correct count is zero.

## Boundary

These counts describe what has been curated. The literature control above shows
the curation lags the published work by a wide margin, so a low count is not
evidence that a relationship is absent.
