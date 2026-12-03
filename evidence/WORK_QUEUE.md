# Research queue

| Queue | Baseline | Next action | Status |
|---|---|---|---|
| Medication mentions | 838 literal strings | RxNorm pass: [NORMALIZATION](../medications/NORMALIZATION.md); unmatched classes/combinations need manual curation | Partly done 2026-12-03 |
| Gene registry | 371 rows (earlier "372" counted the table header) | Identity reconciled: [IDENTITY_AUDIT](../genes/IDENTITY_AUDIT.md); 4 outdated symbols renamed | Identity done 2026-12-03; claims open |
| Gene profiles | 29 | Verify existing profiles before expanding | Open |
| Medication profiles | 12 | Verify label and target claims | Open |
| Disease catalogs | 74 | Audit subtype, approval, completeness | Open |
| Transcripts/proteins | Schema | MANE Select ([MANE_SELECT](../transcripts/MANE_SELECT.md)) and canonical UniProt ([UNIPROT](../proteins/UNIPROT.md)) populated; isoforms pending | Partly done 2026-12-03 |
| Variants | Starter candidates | Normalize and verify | Open |

Baseline from previous repository inventory; not a new independent count. Prioritize high-risk claims, withdrawn products, genotype-specific eligibility and inconsistent identifiers. Review status: candidate, source-checked, independently reviewed, conflicting, superseded.
