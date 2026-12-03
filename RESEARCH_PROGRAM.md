# Coordinated research program: batches 63–74

## Workstreams and dependencies
| Batch | Workstream | Deliverable | Acceptance gate |
|---|---|---|---|
| 63 | Identity | Normalize medication mentions | Exact RxNorm concept or documented exception |
| 64 | Pharmacology | Ingredient profiles | Label-specific indication and target evidence |
| 65 | Identity | Gene profiles | HGNC and NCBI identity reconciled |
| 66 | Identity | Transcript records | Versioned MANE/RefSeq/Ensembl |
| 67 | Identity | Protein records | UniProt accession, organism and isoform |
| 68 | Mechanisms | Variant records | Assembly, alleles, HGVS and evidence |
| 69 | Mechanisms | Somatic oncology | Tumor type, alteration, evidence tier |
| 70 | Pharmacology | Gene/RNA therapy | Product, molecular substrate and eligibility |
| 71 | Mechanisms | Pathogen targets | Taxonomy, strain and target accession |
| 72 | Mechanisms | Pathway edges | Direction, context and source |
| 73 | Validation | Claim reconciliation | Exact source locator and review status |
| 74 | Validation | Consistency audit | Counts, links, duplicates and unresolved records |

Identity reconciliation precedes verified edges; source collection and candidate extraction can proceed concurrently. Do not treat a candidate as validated. Use small reviewable groups of records, not one commit per fact. No claim of ongoing autonomous work.

## Definition of done
Every record has stable local ID, source accession, source version/date, relationship type, scope, review status and explicit missing fields. Clinical claims require exact indication, jurisdiction and source locator. Conflicts are retained. README and ROADMAP reflect actual completed gates, not planned counts.
