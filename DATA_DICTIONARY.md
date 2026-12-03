# Data dictionary
## Markdown-first conventions
Use one table row per record, stable IDs, explicit missing values (NA), and relative links. Do not silently overwrite conflicting evidence.
| Field | Meaning |
|---|---|
| record_id | Stable local identifier |
| subject_id | HGNC, NCBI, drug or other controlled identifier |
| relationship | Explicit predicate |
| object_id | Target entity identifier |
| context | Tissue, phenotype, population or assay |
| source_id | PMID, DOI or versioned database record |
| evidence_type | Association, mechanism, expression, guideline or prediction |
| review_status | Draft, checked, or needs review |
| limitations | Confounding, uncertainty or missing fields |
## Export plan
Parse Markdown tables with Python later; validate uniqueness, foreign keys, types and source links before CSV/JSON/SQLite export. Existing tables are heterogeneous and require migration before automated export. No parser is implemented yet.
