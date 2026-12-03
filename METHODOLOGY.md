# Research methodology

## Scope
Educational human biomedical research, starting with psychiatry. No personal records, diagnostic predictions or individualized prescribing.

## Evidence
Separate disease association, molecular function, expression, drug target, drug metabolism and clinical actionability. A drug target is not necessarily a disease-causing gene. Record null results and conflicting studies. Prefer primary research, curated databases and clinical guidelines. Do not infer causation from correlation.

## Markdown conventions
Use UTF-8, stable lowercase filenames, relative links, consistent headings (Basics, Intermediate, Advanced, References), and simple tables. Each association row should have a stable local record ID, subject ID, relationship, object ID, context, evidence type, source ID and limitations. Use one row per claim per source. Use NA for missing data, never zero. Keep narrative and structured tables distinct for future Python parsing.

## Advanced extraction
For variants record assembly, position, reference and alternate alleles, transcript version and rsID. For association studies record effect allele, effect size, units, confidence interval, p-value, sample size, ancestry and replication. For expression record tissue, cell type, assay, comparison, fold change and adjusted p-value. For drug evidence record target versus metabolism, indication, guideline version and population. Preserve source-specific evidence grades; do not combine clinical actionability with research strength into one score.

## Sources and reproducibility
Record DOI/PMID, database release, retrieval date, license and review status. Preserve raw data separately if imported later. Use Git history. Respect controlled-access data restrictions. Check identifiers and citations before marking records verified.

## Standards
- [FAIR principles](https://www.go-fair.org/fair-principles/)
- [HGNC](https://www.genenames.org/)
- [GWAS Catalog](https://www.ebi.ac.uk/gwas/)
- [CPIC](https://cpicpgx.org/guidelines/)
- [PRISMA](https://www.prisma-statement.org/) for formal systematic reviews

## Disease medication coverage

- [Medication catalog standard](pharmacology/CATALOG_STANDARD.md)
- [Bipolar medication inventory](pharmacology/disease-catalogs/bipolar-disorder.md): expanded draft; label audit pending.
- All eight psychiatric and neurodevelopmental catalogs now have expanded initial inventories. The 26 autoimmune and neurological catalogs now have expanded initial inventories; future chapters require explicit verification status.

All eight psychiatric medication inventories are now linked from their disease chapters; individual label audits and normalized drug records remain pending.

## Repository-wide medication inventory status

All 34 disease chapters now have linked initial medication catalogs (8 psychiatric, 21 autoimmune/immune-mediated, 5 neurological). No catalog has completed individual regulatory label and claim-level guideline reconciliation. Next: normalized individual medication records, safety, identifiers and centralized registry.
