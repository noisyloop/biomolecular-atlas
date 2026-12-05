# Pharmacogenomic variant candidates
| Gene | dbSNP | Context |
|---|---|---|
| CYP2C19 | [rs4244285](https://www.ncbi.nlm.nih.gov/snp/rs4244285) | *2 splice defect |
| CYP2C19 | [rs12248560](https://www.ncbi.nlm.nih.gov/snp/rs12248560) | *17 regulatory variant |
| CYP2D6 | [rs3892097](https://www.ncbi.nlm.nih.gov/snp/rs3892097) | *4-associated splice variant |
| CYP2C9 | [rs1799853](https://www.ncbi.nlm.nih.gov/snp/rs1799853) | *2-associated |
| CYP2C9 | [rs1057910](https://www.ncbi.nlm.nih.gov/snp/rs1057910) | *3-associated |
| TPMT | [rs1800460](https://www.ncbi.nlm.nih.gov/snp/rs1800460) | *3B component |
| TPMT | [rs1142345](https://www.ncbi.nlm.nih.gov/snp/rs1142345) | *3C component |
| NUDT15 | [rs116855232](https://www.ncbi.nlm.nih.gov/snp/rs116855232) | p.Arg139Cys |
| CYP3A5 | [rs776746](https://www.ncbi.nlm.nih.gov/snp/rs776746) | *3-associated |
| VKORC1 | [rs9923231](https://www.ncbi.nlm.nih.gov/snp/rs9923231) | regulatory variant |
| CYP4F2 | [rs2108622](https://www.ncbi.nlm.nih.gov/snp/rs2108622) | *3-associated |

Candidate annotations pending direct dbSNP and PharmVar reconciliation. Do not infer diplotypes from isolated SNPs. CYP2D6 structural variants and HLA typing require appropriate methods. [PharmVar](https://www.pharmvar.org/).

## Thiopurine variant reconciliation — 2026-12-04

Source: [2022 joint AMP/CPIC/CAP/DPWG/ESPT/PharmGKB consensus](https://pmc.ncbi.nlm.nih.gov/articles/PMC9808500/), allele nomenclature table, consulted 2026-12-04. Coordinates are GRCh38, 1-based, forward genomic strand. Status applies to literature concordance only; direct dbSNP and PharmVar release checks remain pending.

| record_id | subject_id | rsID | assembly | genomic_HGVS | transcript_HGVS | protein_HGVS | review_status | limitations |
|---|---|---|---|---|---|---|---|---|
| PGX-rs1800460 | TPMT | rs1800460 | GRCh38 | NC_000006.12:g.18138997C>T | NM_000367.5:c.460G>A | NP_000358.1:p.Ala154Thr | source-checked (literature) | *3B or component of *3A |
| PGX-rs1142345 | TPMT | rs1142345 | GRCh38 | NC_000006.12:g.18130687T>C | NM_000367.5:c.719A>G | NP_000358.1:p.Tyr240Cys | source-checked (literature) | *3C or component of *3A |
| PGX-rs116855232 | NUDT15 | rs116855232 | GRCh38 | NC_000013.11:g.48045719C>T | NM_018283.4:c.415C>T | NP_060753.1:p.Arg139Cys | source-checked (literature) | shared by *2 and *3 |

## Claim-specific evidence

| record_id | subject_id | relationship | object_id | context | source_id | evidence_type | review_status | limitations |
|---|---|---|---|---|---|---|---|---|
| PGX-PHASE-TPMT | TPMT*3A | contains_in_cis | rs1800460 + rs1142345 | human germline | [PMC9808500](https://pmc.ncbi.nlm.nih.gov/articles/PMC9808500/) TPMT*3A discussion | consensus | source-checked | unphased double heterozygosity cannot exclude *3B/*3C |
| PGX-ALL-TPMT | rs1142345 | associated_with | mercaptopurine dose intensity | pediatric ALL maintenance; discovery n=657, replication n=371 | [PMID:25624441](https://pubmed.ncbi.nlm.nih.gov/25624441/) abstract | GWAS | source-checked | P=8.6e-9; effect allele, beta, CI and ancestry-specific estimates NA |
| PGX-ALL-NUDT15 | rs116855232 | associated_with | mercaptopurine dose intensity | pediatric ALL maintenance; discovery n=657, replication n=371 | [PMID:25624441](https://pubmed.ncbi.nlm.nih.gov/25624441/) abstract | GWAS | source-checked | P=8.8e-9; effect allele, beta, CI and ancestry-specific estimates NA |

Older NCBI Medical Genetics Summaries [nomenclature table](https://www.ncbi.nlm.nih.gov/books/NBK100661/table/azathioprine.Te/) uses NM_000367.2 for TPMT; retain that version as historical rather than treating it as a different variant. No dosing recommendation, somatic actionability, or complete diplotype inferred. Direct database release, ClinVar review status, and source reuse terms NA. Remaining eight original candidate rows are unchanged.
