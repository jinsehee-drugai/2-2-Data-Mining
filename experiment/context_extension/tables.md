# Context extension evidence tables

## OPRM1 relationships
| partner | functional | physical | experiment | curated_DB | text_mining | coexpression |
| --- | --- | --- | --- | --- | --- | --- |
| OGFR | 0.94 | 0.9 | 0 | 0.9 | 0.434 | 0 |
| VGF | not returned | not returned | NA | NA | NA | NA |
| CHRNB2 | 0.429 | not returned | 0 | 0 | 0.399 | 0.089 |
| ADRA2C | 0.165 | not returned | 0 | 0 | 0.165 | 0 |
| GNB2 | 0.687 | 0.5 | 0.096 | 0.65 | 0.091 | 0 |
| GRK2 | 0.96 | not returned | 0.28 | 0.9 | 0.494 | 0 |
| GRK6 | 0.945 | not returned | 0 | 0.9 | 0.476 | 0 |

## Reactome reactions
| id | name | pmids | scope |
| --- | --- | --- | --- |
| R-HSA-112042 | Opioid binds MOR | 7905839 | general opioid signalling; NOT pair co-treatment |
| R-HSA-167408 | The high affinity receptor complex binds to G-protein | 10215864;11786497;16415903;9544801 | general opioid signalling; NOT pair co-treatment |
| R-HSA-374298 | Opioid receptors bind opioid peptides | 7057924;6281660;8201839;7905839;7624359 | general opioid signalling; NOT pair co-treatment |
| R-HSA-211948 | CYP3A4 can N-demethylate loperamide | 15365656 | other-drug metabolism; NOT transferable |

## Separate single-drug assay, NOT co-treatment
| drug | Gi1_max_pct_SEM | Gi1_EC50_nM_SEM | GoA_max_pct_SEM | GoA_EC50_nM_SEM | source |
| --- | --- | --- | --- | --- | --- |
| Fentanyl | 69±4 | 119±19 | 72±3 | 67±38 | PMID16415903 Table1; single-drug assays; normalized to DAMGO |
| Buprenorphine | 29±4 | 21±4 | 48±2 ** | 15±2 | PMID16415903 Table1; single-drug assays; normalized to DAMGO |

SEM is not a 95% confidence interval. Maximal activation is relative to DAMGO in this reconstituted assay, not human ventilation.
