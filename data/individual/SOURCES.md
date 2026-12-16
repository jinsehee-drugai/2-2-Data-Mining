# Individual-difference evidence — sources and receipts

Every number in the report block "Differences between people, and which of them
this design can measure" is produced from a file in this folder, and every file
here was retrieved on 2026-12-12 with the response recorded in `RECEIPTS.json`.

| Claim in the report | File here | Origin |
| --- | --- | --- |
| Two to four fentanyl challenges per person, escalating dose | `figure_data/adzv_long.csv`, `adzv_escalation.json` | Trial data underlying the paired respiratory analysis |
| Stopping rules; which challenges are missing and why | `figure_data/lasagna.json` | Same trial, protocol-defined stopping criteria |
| Dose-normalised exposure 2.5-fold across 18 people, CV 23 %, correlation -0.52 with protection | `zenodo_exposure_response.json` (18 records) | Deposited dataset for the same trial |
| PDYN top 0.6 %, OPRM1 top 7.6 %, ARRB2 steady; median CV 22.4 % accumbens vs 16.8 % prefrontal cortex | `geo_cv_distribution.json`, `geo_individual_variation.json`, `figure_data/geo_cv_genes.csv`, `_cvdist_meta.json` | GEO GSE174409, 20 OUD donors per region; CV computed over donors |
| Donor characteristics used to group the expression data | `geo_donor_metadata.json` | GEO GSE174409 sample metadata |
| Heritability 30 % by respiratory rate, 12 % by CO2, familial resemblance 31 % | reported in `RECEIPTS.json`; figure `r48_heritability_forest.py` | Angst et al., PMID 22713632, Table 6 — 114 twin pairs analysed (121 recruited; "One hundred and twenty one twin pairs were recruited", "114 monozygotic and dizygotic twin pairs"), alfentanil |

Supporting retrievals kept for completeness, not quoted as numbers in the report:
`aopwiki_applicability.json`, `clinicaltrials_summary.json`, `dbsnp_summary.json`,
`gtex_eqtl_counts.json`, `opentargets_summary.json`, `vep_summary.json`,
`moss_supplementary/`, `raw/`.

## Boundary

The heritability row is a different opioid (alfentanil) and a different endpoint,
and its CO2 interval includes zero. It is reported as the closest published
attempt, not as a value for this drug pair. No individual-difference result in
this report is used to support a claim about the direction or size of the drug
interaction.
