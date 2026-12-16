# Actual KEGG map localization: supplemental evidence

This supplement preserves the existing report and all previous fits. Official human KEGG images and KGML were retrieved together; sources.json records URLs, acquisition time and SHA-256. Existing archived membership agrees with the new KGML for all eight selected genes. Image borders use KGML coordinates, not an invented network layout. Original map copyright belongs to Kanehisa Laboratories.

## Sources and interpretation

- https://www.kegg.jp/pathway/hsa05032 : Morphine addiction. The chronic-morphine panel shows MOR/OPRM1, grouped Gi/o and GRK, and phosphorylation/desensitization context. This is morphine-related neuronal adaptation, not a respiratory brainstem circuit or an experiment on buprenorphine plus fentanyl.
- https://www.kegg.jp/pathway/hsa04080 : Neuroactive ligand-receptor interaction. Selected entries occupy separate ligand/receptor branches, not one linear signalling cascade.
- Full selected-gene membership and coordinates: experiment/kegg_map_review/locations.csv. All matches, repeated occurrences and absences are retained. The displayed crops show representative occurrences, not all occurrences.
- Roles are interpreted together with the saved human UniProt functions in experiment/context_extension/gene_functions.csv and accession/GeneID mapping in id_crosswalk.csv. Map-level curation is not independent experimental validation of every possible gene pair.

| Gene(s) | Exact selected map location | Role and limit |
|---|---|---|
| OPRM1 | hsa05032 MOR entry 95 in displayed chronic panel; other MOR occurrences retained in CSV | Mu-opioid receptor. Highlight indicates identity, not significant expression or increased activity. |
| GNB2 | hsa05032 grouped Gi/o entry 280 in displayed panel | Beta subunit included among 21 gene IDs in this entry; not an individually measured GNB2 reaction. |
| GRK2, GRK6 | hsa05032 GRK entry 379 | Five-gene kinase box. KGML 379 to 95 has activation/phosphorylation labels; image places it in desensitization context. Do not simplify this to either GRK activating the drug pair's effect. |
| OPRM1, OGFR | hsa04080 OPR entry 125 | Shared six-gene category does not make OGFR and MOR interchangeable. |
| ADRA2C | hsa04080 ADR entry 143 | Member of grouped adrenergic receptors; no new direct drug target inferred. |
| CHRNB2 | hsa04080 CHRN entry 242 | Member of grouped nicotinic acetylcholine receptors; a different receptor system. |
| VGF | hsa04080 VGF entry 312 | Ligand-side precursor in the TLQP-21 branch; not drawn as an OPRM1 downstream gene. |

## Relation to previous expression results

The separate OUD donor analysis found selected NAC expression differences in GNB2, GRK2, GRK6, OGFR, VGF, CHRNB2 and ADRA2C. OPRM1 did not meet the regional BH threshold. No new expression test is performed here. A multi-gene map box must not be coloured as uniformly differentially expressed based on one member. Hence outlines encode location only, never direction, FDR or activation. OUD and overdose death remain inseparable in that donor sample; the donors are not the respiratory participants.

## What this adds / does not add

Adds traceable spatial and functional context: receptor, signalling subunits, receptor regulation, and separate ligand/receptor branches. Does not establish a new drug binding target, direct protein binding, pathway activation, causal disease mechanism, individual respiratory risk, or a metabolic/above-additive coadministration effect. Original arrows belong to the annotated KEGG context, not our experimental outcomes. These two maps do not supply the two drugs' metabolism evidence.

## Reproduction and report status

Offline build: `py -3.12 experiment/kegg_pathway_figures.py --build`. Offline verification without writing: `py -3.12 experiment/kegg_pathway_figures.py`. Requires matplotlib and Pillow. Inputs are saved official PNG/XML plus the previous membership CSV. Build outputs two PNGs, two PDFs, locations.csv and artifact hashes. Check mode verifies raw hashes, membership, grouped relations and saved artifact hashes; it does not replace visual inspection or rerun statistics.

The existing solar_report_07 and submission_07 remain unchanged. The current presentation layout has 25 main blocks and six images: kegg_signalling remains in the main report and kegg_branches is preserved in the supporting document. They are not part of the preserved report_07 or its 13 pages. A newly assembled report requires fresh export/layout checks. Solar should not redraw the maps, choose new edges or reinterpret the grouped entries. Existing workflow: supplied verified figures and fixed captions are inserted by assembly code; Solar writes only brief connections and executes the prescribed commands.


Report figure style: use pathway graphics, selected-entry outlines, short identification labels and source credit only. Keep explanatory paragraphs, evidence meaning and limitations in the supplied external captions/report text, never in side panels on the figure. The previous explanatory-slide layout is archived under experiment/kegg_map_review/archive_explanatory_layout; use the current top-level PNGs.


Presentation update: kegg_signalling is a main-report block; kegg_branches is an unchanged supporting block. Main layout: 25 blocks / six images. The preserved report_07 is unchanged. See data/presentation/REVIEW.md for selection criteria.
