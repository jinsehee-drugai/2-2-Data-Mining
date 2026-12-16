### Functions of the target and selected OUD pathway genes

| Gene / human protein | NAC coefficient | BH FDR | Function context | Evidence boundary |
| --- | --- | --- | --- | --- |
| OPRM1 / P35372 | -0.20701 | 0.53042 | Mu-opioid receptor; G-protein signalling | Drug target; no adjusted regional BH hit |
| OGFR / Q9NZT2 | -0.40077 | 0.02243 | Opioid growth factor receptor; growth regulation | Not interchangeable with OPRM1; curated physical-network support is not direct binding |
| VGF / O15240 | -1.17229 | 0.00193 | Secreted precursor processed into neuropeptides | Many annotations by similarity; no OPRM1 STRING edge returned |
| CHRNB2 / P17787 | -0.36048 | 0.03956 | Neuronal nicotinic acetylcholine receptor subunit | Different transmitter system; not a newly demonstrated drug target |
| ADRA2C / P18825 | -0.59171 | 0.00129 | Catecholamine GPCR; Gi/o signalling | OPRM1 edge is low-score text-mining support only |
| GNB2 / P62879 | -0.24862 | 0.04090 | G-protein beta signalling subunit | Candidate, not member, in inspected Reactome beta-subunit entity |
| GRK2 / P25098 | -0.28218 | 0.04635 | Activated-GPCR phosphorylation and desensitization | Grouped KEGG relation; no physical OPRM1 edge returned |
| GRK6 / P43250 | -0.26945 | 0.00648 | GPCR phosphorylation and signal regulation | Generic function does not establish drug-specific activation |

Coefficients are adjusted log2(1+CPM) group differences, not measured protein changes. Functions summarize saved human UniProt annotations, with accession keys to gene_functions.csv and id_crosswalk.csv; original evidence qualifiers and paper identifiers remain there. These are contextual roles, not proof of neurotoxicity or effects of this drug pair. STRING source channels and Reactome member/candidate roles remain distinct. Source: experiment/context_extension/gene_functions.csv, id_crosswalk.csv and data/context_extension/EVIDENCE.md; GSE174409.
