### OUD model sensitivity and effect-scale definition

| region | tested | adjusted_hits | diagnosis_only_hits | shared_hits | adjusted_only | diagnosis_only_only |
| --- | --- | --- | --- | --- | --- | --- |
| DLPFC | 16977 | 15 | 289 | 12 | 3 | 277 |
| NAC | 17580 | 499 | 1173 | 391 | 108 | 782 |

| region | symbol | adjusted_log2pCPM_coefficient | adjusted_FDR | diagnosis_only_log2pCPM_coefficient | diagnosis_only_FDR |
| --- | --- | --- | --- | --- | --- |
| DLPFC | OPRM1 | 0.06961 | 0.82851 | 0.08887 | 0.69590 |
| NAC | ADRA2C | -0.59171 | 0.00129 | -0.46211 | 0.00543 |
| NAC | CHRNB2 | -0.36048 | 0.03956 | -0.27568 | 0.01437 |
| NAC | GNB2 | -0.24862 | 0.04090 | -0.16399 | 0.11922 |
| NAC | GRK2 | -0.28218 | 0.04635 | -0.26202 | 0.00787 |
| NAC | GRK6 | -0.26945 | 0.00648 | -0.23284 | 0.00314 |
| NAC | OGFR | -0.40077 | 0.02243 | -0.40048 | 0.00726 |
| NAC | OPRM1 | -0.20701 | 0.53042 | -0.13005 | 0.64304 |
| NAC | VGF | -1.17229 | 0.00193 | -0.99048 | 0.00118 |

Both models use the same expressed genes within each region. Main model: diagnosis plus age, sex, recorded race, PMI, brain pH, recorded rpf_rin and storage months. Sensitivity model: diagnosis alone. HC3 standard errors and two-sided t approximations are used, with BH separately over all tested genes in each region and model. Differences between models show covariate sensitivity; they do not identify which covariate caused a difference or establish causal confounding control. Selection of these eight genes was based on the earlier adjusted pathway results, not an independent validation set.

The effect is the OUD-minus-control regression coefficient for log2(1+CPM). Legacy CSV columns named adjusted_log2FC/unadjusted_log2FC contain these coefficients; they are not count-model log2 fold changes or log2 ratios of arithmetic mean expression. Exponentiating a coefficient does not produce a raw-expression fold change. No DESeq2/edgeR/limma-voom robustness analysis was performed here. OUD and overdose death remain inseparable. Source: GSE174409; check_oud_expression.py; full regional fit CSV; PMID 34380600.
