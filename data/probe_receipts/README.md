# Probe receipts

Query receipts for four numbers in the report that the rest of `data/` does not
carry. Copied here on 2026-12-14 so the package verifies on its own.

| Number | Where in the report | Receipt |
|---|---|---|
| Enriched pathway sets **122 / 199 / 82** | Discussion, how interaction was judged | `ctd_probe_20261210/RECEIPTS.json`, `ctd_probe_20261210/raw/chem_pathways_*.csv` |
| Co-mention reports **4,851** | Same section, FAERS panel | `faers_probe_20261210/RECEIPTS_COMENTION.json` (`api_total`), `comention_reports.csv` |
| Interaction flags **73** and **92** | Same panel | `faers_probe_20261210/COMENTION_SUMMARY.json` |
| Background rate **0.61%** | Same panel | `faers_probe_20261210/raw_drugchar/all_char3.json`, `all_reports.json` |

Re-queried on 2026-12-14; all four returned the same values.

`73` and `92` are `drugcharacterization` code 3 counts, not reaction terms: `92` is any
drug in the report carrying the code, `73` is buprenorphine or fentanyl carrying it.
The co-mention query ORs four drug-name fields (`medicinalproduct`, `brand_name`,
`generic_name`, `substance_name`) on each side; a single-field query returns a
different total.
