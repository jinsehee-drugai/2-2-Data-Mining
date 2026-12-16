# Context extension: evidence, scope and interpretation

Acquired 2026-11-15 UTC. This is an optional extension of stages 2–3–5, not Step 6 and not a final Solar report. Original numerical results remain unchanged.

## Question and fixed scope
Do documented protein associations and curated reactions make the link between OPRM1 and the prior OUD expression results more specific? Do they provide direct evidence about the two drugs together?

The STRING input was fixed to OPRM1, OGFR, VGF, CHRNB2, ADRA2C, GNB2, GRK2 and GRK6: the drug target plus the seven prior NAC pathway hits. This is a significance-selected exploratory context analysis, not an unbiased discovery or enrichment test. Human taxon 9606, STRING version 12.5, functional and physical separately, required_score=0, add_nodes=0. All returned low-score edges are retained, not called high-confidence. No threshold was lowered iteratively to manufacture connections. OPRM1's nonsignificant expression results remain unchanged.

## Identity and KEGG
`id_crosswalk.csv` is reconstructed from reviewed human UniProt records and STRING identity responses. All eight STRING Ensembl protein IDs occur in the corresponding UniProt Ensembl cross-references. GeneID supplies the human KEGG gene identifier. Reactome pathway cross-references are preserved as one-to-many lists, not a claim that every pathway or reaction is equivalent across databases.

Current KGML maps hsa04080 and hsa05032 were retrieved. The former includes OPRM1, OGFR, VGF, CHRNB2 and ADRA2C; the latter includes OPRM1, GNB2, GRK2 and GRK6. `kegg_membership.csv` records every selected gene/map combination, including absence. Entries can group several genes: OPRM1 and OGFR share an hsa04080 box; GRK2 and GRK6 share the kinase box in hsa05032. The hsa05032 KGML relation from entry379 (five GRK genes) to entry95 (OPRM1) has activation/phosphorylation labels. Preserve these map labels, but do not treat this as five independent measured interactions or evidence that the two drugs activated the pathway. `kegg_relations.csv` retains grouped source/target IDs rather than expanding them into confirmed pairwise events.

## STRING findings
The roles below summarize the retrieved UniProt function annotations; they are not measured consequences of co-treatment. Isoform/processed-peptide-specific comments and evidence qualifiers are retained in `gene_functions.csv`.

|Gene|Role relevant to the map|Boundary|
|---|---|---|
|OPRM1|Opioid receptor coupled to G-protein signalling|Drug target; no significant prior regional RNA result|
|OGFR|Opioid growth factor receptor, associated with growth regulation|Not interchangeable with OPRM1 despite shared KEGG box|
|VGF|Secreted precursor processed into neuropeptides|Many functional annotations are by similarity; no OPRM1 edge returned|
|CHRNB2|Subunit of a ligand-gated neuronal acetylcholine channel|Another neurotransmitter system; not newly demonstrated drug target|
|ADRA2C|Catecholamine GPCR linked to Gi/o signalling|Low-score text-only OPRM1 association in the extract|
|GNB2|G-protein beta signalling subunit|Candidate membership in the inspected Reactome beta-subunit set|
|GRK2|Kinase involved in activated-GPCR phosphorylation and desensitization|Grouped KEGG arrow; physical OPRM1 edge not returned|
|GRK6|Kinase involved in activated-GPCR phosphorylation and desensitization|Generic function does not prove a drug-specific or OPRM1-specific assay|

Among 28 possible unordered pairs, 13 functional and 4 physical-subnetwork edges were returned; 15 and 24, respectively, were not returned. Of seven OPRM1-partner comparisons, six functional and two physical edges were returned. VGF had no returned edge to OPRM1, and was isolated in the complete queried set. No returned edge is not proof of biological absence.

Key distinctions:
- OPRM1–GRK2: functional0.960, experimental channel0.280, curated0.900, text0.494; no physical edge returned.
- OPRM1–GRK6: functional0.945, experimental0, curated0.900, text0.476; no physical edge returned.
- OPRM1–OGFR: functional0.940; physical0.900, supported by the database channel, with physical experimental channel0. It is not a newly demonstrated direct binding interaction.
- OPRM1–GNB2: functional0.687, physical0.500; the physical score is database-derived in this response.
- OPRM1–ADRA2C: functional0.165 from text mining only. OPRM1–CHRNB2 functional0.429 has text/coexpression support, no experimental channel contribution in this response.

All seven channels are retained in `string_all_pairs.csv`: nscore neighborhood, fscore fusion, pscore co-occurrence, ascore coexpression, escore experiments, dscore curated databases, tscore text mining. Scores are neither binding strength nor drug-effect magnitude nor a probability of clinical harm. A zero channel is no support in this returned channel, not a negative experiment. Physical-network evidence may describe shared complexes or transferred/curated information, not direct binary binding. Individual source studies behind every STRING channel were not independently audited; do not call these eight-gene edges independently experimentally validated. The precise curated provenance causing the OGFR edge was not resolved here; the KEGG grouped box is not proof of its source.

## Reactome: roles and limits
Release98. Search receipts preserve queries, species filter, timestamps, statuses and full responses; entity and reaction JSON preserve stable IDs and role fields.

1. [R-HSA-112042](https://reactome.org/content/detail/R-HSA-112042): OPRM1 and an opioid-peptide set form an Opioid:MOR complex. OPRM1 entity R-HSA-60951 maps to P35372. The ligand set R-HSA-167443 contains endogenous peptides, not the two project drugs. PMID7905839 was verified at original-article abstract level: cloned human receptor characterization. This is receptor context, not two-drug treatment.
2. [R-HSA-167408](https://reactome.org/content/detail/R-HSA-167408): Opioid:MOR plus a GDP-bound G-protein complex forms a larger complex. Catalyst activity111868 refers to the liganded receptor. The beta-subunit entity R-HSA-6814413 has **GNB1 as member and GNB2 as candidate**; do not promote GNB2 to the directly demonstrated component of the source experiment. PMID10215864 describes a human receptor expressed in yeast with reconstituted inhibitory G proteins; PMID11786497 concerns DAMGO/SNC80 in SH-SY5Y cells. These abstracts support model-specific signalling, not the present drug pair's respiratory effect.
3. R-HSA-374298 is a general opioid-receptor/peptide-set binding reaction, also not a co-treatment assay.
4. [R-HSA-211948](https://reactome.org/content/detail/R-HSA-211948) concerns loperamide N-demethylation, not either project drug. This was retained only as an exclusion/control example from the CYP3A4 query. Catalyst set R-HSA-3229233 lists CYP3A4 as member, CYP3A5/3A7/3A43 as candidates. PMID15365656 abstract concerns loperamide in human liver microsomes. Do not transfer its reaction to buprenorphine or fentanyl.

The human-filtered search for buprenorphine, buprenorphin, fentanyl, norbuprenorphine and norfentanyl returned HTTP404 with explicit 'No entries found' messages. This is a bounded search gap, not proof the database contains no mention anywhere: the OPRM1 reference annotation itself mentions fentanyl and buprenorphin, but that is not a drug-specific reaction. CAS and hyphenated synonym searches returned tokenized unrelated hits (79/38/nor); those are rejected as identity evidence, not counted as drug hits. No curated reaction explicitly representing the pair together, or their drug-specific metabolism, was established within this search scope. The OPRM1 keyword also retrieves transcriptional MECP2 reactions based on mouse studies; these were not substituted for human ligand signalling experiments.

The earlier drug-specific metabolism evidence remains preferable: PMID15743975 (buprenorphine, human microsomes/recombinant CYP3A4 and CYP2C8) and PMIDs8886601/9311623 (fentanyl/norfentanyl, CYP3A4). Original-article abstracts were retrieved again; the quantitative human paired exposure results remain those of stage2C. Enzyme sharing is not direct evidence of metabolic interaction in coadministration.

## New original-paper lead, separately classified
[PMID16415903 / PMC1751342](https://pmc.ncbi.nlm.nih.gov/articles/PMC1751342/) is cited by Reactome R-HSA-167408. The original HTML full text, Methods, Results, Figure2 and Table1 were inspected. Europe PMC XML returned500 (preserved); PMC HTML succeeded with actual article content. This is a new inspected mechanistic source in this extension, not an additional human respiratory cohort.

The experiment used human MOR expressed in HEK293-cell membranes and reconstituted G proteins. Each drug was evaluated individually. Table1 maximal activation, relative to DAMGO, is fentanyl69±4 and72±3%, buprenorphine29±4 and48±2% for G-alpha-i1 and G-alpha-oA, respectively (mean±SEM). These table rows are parsed from saved original HTML in `single_drug_assay.csv`; EC50 columns and the paper's asterisks are preserved. They are assay-system-specific effects, not clinical potency/risk rankings. No buprenorphine–fentanyl combined-treatment result was established in these Methods/Results/Table1. In particular beta1-gamma2 was supplied in this assay; do not call it direct validation of GNB2 involvement. This named-drug paper does not resolve the ChEMBL stereochemical discrepancy, and no exact-structure Ki join was restored.

## What changes and what does not
New support: the broad pathway overlap can now be narrowed to receptor/G-protein/kinase context with traceable identifiers and evidence channels. New caution: functional and physical evidence differ; some apparent links are curated-only or candidates. These are useful DB-integration findings even where a direct relation is absent.

Unchanged: OPRM1 expression is not significant at the prior BH threshold; the seven selected genes do not prove pathway activation. OUD and overdose death remain confounded. Brain donors, respiratory participants and ED patients remain separate. No new personal sensitivity predictor, receptor-competition magnitude, enzyme-interaction test or independent human combination replication was obtained.

## Enrichment decision
Not performed in this extension. The immediate question is the nature of existing links, which the role/channel analysis answers. Testing enrichment on these seven pathway-selected hits would be circular. A future separately specified analysis could use all regionally tested genes as backgrounds and a predefined pathway family, with mapping coverage and BH correction reported. The existing4/197 and3/76 remain membership counts, not enrichment statistics. No new FDR or pathway-activation claim is introduced.

## Files, execution and figure
Raw responses: `data/context_extension/*.json`. Each contains URL/status/time/body. Source hashes and URLs: `experiment/context_extension/source_manifest.csv`. Derived tables are produced by `experiment/check_context.py`; mapping/function/role CSVs record input IDs and all categories. `selected_expression.csv` is a subset of the unchanged prior regional results, not a new expression model.

Install base requirements and `requirements_context.txt` only during setup. Online acquisition: `py -3.12 experiment/fetch_context.py` (cached successful or failed receipts are preserved). Build: `py -3.12 experiment/check_context.py --build`. Offline read-only verification: `py -3.12 experiment/check_context.py`. Full acquisition is not a whole-DB survey. `protected_originals.json` carries92 pre-existing artifact hashes for preservation checks.

Figure: `experiment/context_extension/oprm1_evidence.png` and SVG. PanelA shows functional/physical scores for the seven OPRM1 partners. PanelB shows four functional evidence channels; remaining three channels are zero for these links and retained in CSV. Crosses denote no returned edge, NA denotes unavailable channel values for no edge; neither is a biological null. This is a score comparison, not a patient graph or effect/CI plot. Values are copied from API score fields, not inferred p-values. One evidence figure was chosen instead of an expanded network to keep missing and weak relationships visible.

Caption: **OPRM1 associations with seven genes selected from the prior OUD pathway analysis.** Human STRING12.5 functional and physical-subnetwork records were retrieved without added nodes, using score request0. Functional scores and their experimental, curated-database, text-mining and coexpression channels are shown separately. Database-supported physical entries do not establish direct binding; unreturned entries do not establish biological absence. Selection depends on the prior NAC expression analysis, and the figure does not test co-treatment, pathway activation or individual respiratory risk.
