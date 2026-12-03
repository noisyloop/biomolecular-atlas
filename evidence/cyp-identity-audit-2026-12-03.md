# CYP identity audit — 2026-12-03

Partial delivery for batches 65, 66 and 73. Human genes only. Source-checked means the stated NCBI fields were inspected, not that all clinical claims or independent HGNC records were validated.

| record_id | symbol | NCBI GeneID | HGNC cross-reference | Ensembl cross-reference | source_id | source record updated | review_status | limitations |
|---|---|---|---|---|---|---|---|---|
| CYP-ID-1557 | CYP2C19 | 1557 | HGNC:2621 | ENSG00000165841 | [NCBI Gene 1557](https://www.ncbi.nlm.nih.gov/gene?cmd=retrieve&list_uids=1557) | 2026-09-10 | source-checked | HGNC and Ensembl direct checks pending |
| CYP-ID-1555 | CYP2B6 | 1555 | HGNC:2615 | ENSG00000197408 | [NCBI Gene 1555](https://www.ncbi.nlm.nih.gov/gene?cmd=retrieve&list_uids=1555) | 2026-11-26 | source-checked | Related CYP2B7 pseudogene complicates transcript attribution; direct cross-reference checks pending |
| CYP-ID-1565 | CYP2D6 | 1565 | HGNC:2625 | ENSG00000100197 | [NCBI Gene 1565](https://www.ncbi.nlm.nih.gov/gene?cmd=retrieve&list_uids=1565) | 2026-11-26 | source-checked | Copy number and structural alleles require separate records; direct cross-reference checks pending |

## Versioned genomic intervals

Coordinates are 1-based inclusive, not variant positions or downloaded sequences. Source: [NCBI Datasets CYP2C19](https://www.ncbi.nlm.nih.gov/datasets/gene/1557/), annotation release 2025-08-01, consulted 2026-12-03.

| record_id | subject_id | assembly | assembly_accession | chromosome_accession | start | end | strand | annotation | review_status |
|---|---|---|---|---|---|---|---|---|---|
| CYP-DNA-1557-GRCh38 | NCBIGene:1557 | GRCh38.p14 | GCF_000001405.40 | NC_000010.11 | 94762681 | 94855547 | + | RS_2025_08 | source-checked |
| CYP-DNA-1557-T2T | NCBIGene:1557 | T2T-CHM13v2.0 | GCF_009914755.1 | NC_060934.1 | 95641807 | 95734675 | + | RS_2025_08 | source-checked |

## Evidence limitations

NCBI lists CYP2C19 at 10q23.33, while its historical RefSeq summary refers to 10q24; retain this discrepancy and prefer assembly-specific coordinates for computational use. No transcript accession, protein isoform, variant or prescribing recommendation is validated here. NCBI cross-references are not independent HGNC or Ensembl checks. Source reuse terms and database release metadata beyond the stated annotation remain to be reviewed. Next: reconcile these rows with the centralized registry and inspect direct HGNC records.
