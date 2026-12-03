# Validation tools

Python 3 standard library only. Run from the repository root.

| Script | Batch | Network | Output |
|---|---|---|---|
| `python3 tools/gene_identity.py` | 65–67 | HGNC, NCBI E-utilities, Ensembl REST, UniProt REST | `data/gene_identity.tsv` |
| `python3 tools/medication_normalize.py` | 63 | RxNav (RxNorm) | `data/medication_normalization.tsv` |
| `python3 tools/render_reports.py` | 63, 65–67 | none | `genes/IDENTITY_AUDIT.md`, `transcripts/MANE_SELECT.md`, `proteins/UNIPROT.md`, `medications/NORMALIZATION.md` |
| `python3 tools/consistency_audit.py > evidence/consistency-audit.md` | 74 | none | Link, table, duplicate and count audit; exits 1 on broken links |

TSV snapshots in `data/` are dated and use `NA` for missing values. Re-run the network scripts before relying on a value; upstream databases change. External data retain their own terms (HGNC, NCBI, Ensembl and UniProt are freely reusable with attribution; RxNorm is from the US National Library of Medicine).
