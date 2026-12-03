# Disease medication catalog standard

Every disease chapter must link to a disease-specific medication inventory. Coverage means all agents within a declared jurisdiction, guideline edition, disease subtype and treatment context, not every historical or experimental compound worldwide.

## Required records
| Field | Meaning |
|---|---|
| drug_id | RxNorm or other stable identifier |
| generic_name | Active ingredient |
| brand | Example jurisdiction-specific brand |
| formulation | Route and formulation |
| disease_id | Controlled disease identifier |
| phase_subtype | Treatment phase and phenotype |
| role | Core, adjunct, symptomatic, rescue, preventive or replacement |
| regulatory_status | Approved, off-label, investigational, withdrawn or unverified |
| jurisdiction | Regulatory authority |
| guideline_status | Recommendation and edition |
| targets | Protein and gene identifiers |
| metabolism | Enzymes and transporters |
| pgx | Drug-specific guideline and allele |
| safety | Major adverse effects, interactions and monitoring |
| source | Exact label or guideline link |
| reviewed_date | Verification date |

Separate combinations, formulations, age groups and indications where they differ. Include negative recommendations and historical agents in separate sections. Never infer efficacy from molecular target. For diseases without approved disease-modifying therapy, explicitly record that distinction. Avoid dosing advice.

## Coverage tracking
All 34 existing disease chapters require catalog review. Bipolar has an expanded initial inventory; exact label verification is pending. The seven other psychiatric catalogs now have expanded initial inventories; 26 autoimmune and neurological catalogs now have expanded initial inventories. A catalog is complete only after reconciliation against specified guidelines and regulatory labels.

## Sources
- [DailyMed](https://dailymed.nlm.nih.gov/)
- [Drugs@FDA](https://www.accessdata.fda.gov/scripts/cder/daf/)
- [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/)
- [CPIC](https://cpicpgx.org/guidelines/)

All eight psychiatric medication inventories are now linked from their disease chapters; individual label audits and normalized drug records remain pending.

## Repository-wide medication inventory status

All 34 disease chapters now have linked initial medication catalogs (8 psychiatric, 21 autoimmune/immune-mediated, 5 neurological). No catalog has completed individual regulatory label and claim-level guideline reconciliation. Next: normalized individual medication records, safety, identifiers and centralized registry.

## Batches 47–62: starter expansion

257 Markdown documents; 74 disease catalogs; 838 literal medication mentions; 372 gene candidate rows. Added 28 disease chapters with linked medication inventories and 12 omics chapters. All are starter drafts, not exhaustive or claim-level audited. Earlier integration and normalization remain open.

