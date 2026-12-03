# Research roadmap

- [x] Markdown-first foundation and initial gene–drug example
- [x] Introductory genetic terminology, variant nomenclature and inheritance
- [x] Initial schizophrenia chapter: common and rare variants, synaptic biology, antipsychotic targets
- [ ] Schizophrenia: detailed variant extraction and updated evidence review
- [ ] Depression: polygenic architecture, antidepressant mechanisms and pharmacogenomics
- [ ] Bipolar disorder, anxiety, PTSD, OCD, ADHD and autism
- [ ] Transcriptomics: mRNA, splicing, noncoding RNA, brain and cell-specific expression
- [ ] Proteomics, receptors, enzymes, transporters and neurotransmitter pathways
- [ ] Epigenomics, metabolites, environmental factors and developmental biology
- [ ] Clinical evidence, adverse effects, biomarkers and negative findings
- [ ] Cross-disorder synthesis and evidence validation
- [ ] Python schema validation and CSV/JSON export
- [ ] Autoimmune research as a separate module after psychiatric foundations

## Resource registry
| Resource | Purpose |
|---|---|
| [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/) | Gene identifiers |
| [dbSNP](https://www.ncbi.nlm.nih.gov/snp/) | Variant identifiers |
| [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/) | Clinical variant interpretations |
| [GWAS Catalog](https://www.ebi.ac.uk/gwas/) | Trait associations |
| [PsychENCODE](https://psychencode.org/) | Brain molecular data |
| [GTEx](https://gtexportal.org/) | Tissue expression |
| [UniProt](https://www.uniprot.org/) | Proteins |
| [Reactome](https://reactome.org/) | Pathways |
| [CPIC](https://cpicpgx.org/) | Gene-drug guidelines |
| [PharmVar](https://www.pharmvar.org/) | Pharmacogene alleles |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Literature |

## Expansion status

- [x] Standard genetic code, expression and brain biology introductory chapters
- [x] Dopamine, serotonin, glutamate and GABA pathway chapters
- [x] Initial bipolar disorder and depression chapters
- [x] Initial antipsychotic and antidepressant pharmacology chapters
- [x] Seven starter gene profiles
- [ ] Verify transcript accessions, variant annotations and source-specific evidence
- [ ] Update historical GWAS benchmarks with newer literature
- [ ] Add remaining psychiatric disorders and drug classes

## Batch 7

- [x] ADHD, OCD, PTSD, anxiety and autism introductory research chapters
- [x] Registry accounting for all previously planned additional genes (82 total including earlier profiles and new candidates)
- [ ] Individual profiles and claim-specific evidence verification for registry-only genes
- [ ] Extract primary GWAS supplements and variant-level statistics

## Batches 8–16 delivery

Initial chapters delivered for pharmacology, pharmacogenomics, transcriptomics, proteomics, variant catalog, intracellular signaling, clinical evidence, computational genetics and cross-disorder integration. See README for links.

- [x] Data dictionary
- [x] 12 additional priority gene profiles
- [ ] Independent evidence and identifier audit
- [ ] Versioned transcript and normalized variant extraction
- [ ] Remaining registry profiles where justified
- [ ] Python parser and validation
- [ ] Additional psychiatric disorders and autoimmune module

## Batches 17–30

Initial coverage delivered: immune fundamentals, innate/adaptive immunity, HLA, cytokines, antibodies/tolerance, neurological, endocrine, rheumatological, gastrointestinal and dermatological diseases, immunotherapies, autoimmune genetics, neuroimmunology and cross-disease integration. 21 disease chapters; 162 registry genes total. Claim-level validation remains pending.

## Next disease modules

- [x] Neurological: Alzheimer, Parkinson, ALS, epilepsy, Huntington (initial drafts)
- [ ] Metabolic
- [ ] Cardiovascular
- [ ] Oncology
- [ ] Rare genetic diseases
- [ ] Infectious diseases

## Disease medication coverage

- [Medication catalog standard](pharmacology/CATALOG_STANDARD.md)
- [Bipolar medication inventory](pharmacology/disease-catalogs/bipolar-disorder.md): expanded draft; label audit pending.
- All eight psychiatric and neurodevelopmental catalogs now have expanded initial inventories. The 26 autoimmune and neurological catalogs now have expanded initial inventories; future chapters require explicit verification status.

All eight psychiatric medication inventories are now linked from their disease chapters; individual label audits and normalized drug records remain pending.

## Repository-wide medication inventory status

All 34 disease chapters now have linked initial medication catalogs (8 psychiatric, 21 autoimmune/immune-mediated, 5 neurological). No catalog has completed individual regulatory label and claim-level guideline reconciliation. Next: normalized individual medication records, safety, identifiers and centralized registry.

## Integration batches 31–44: first delivery

388 distinct literal medication mentions indexed from all 34 catalogs; not normalized ingredients. Selected gene reconciliation added 55 candidates. Individual profiles, identifier audits, variant normalization, PGx claim validation and actual graph remain pending.

- [adverse-effects/README.md](adverse-effects/README.md)
- [biomarkers/README.md](biomarkers/README.md)
- [evidence/RELATIONSHIPS.md](evidence/RELATIONSHIPS.md)
- [evidence/VALIDATION.md](evidence/VALIDATION.md)
- [interactions/README.md](interactions/README.md)
- [medications/PROFILE_STANDARD.md](medications/PROFILE_STANDARD.md)
- [medications/REGISTRY.md](medications/REGISTRY.md)
- [medications/mentions-a.md](medications/mentions-a.md)
- [medications/mentions-b.md](medications/mentions-b.md)
- [proteins/REGISTRY.md](proteins/REGISTRY.md)
- [transcripts/REGISTRY.md](transcripts/REGISTRY.md)

## Integration: populated priority records

165 Markdown documents; 29 gene profiles; 12 medication profiles; 18 source-checked PGx pair records (coverage or exposure, not full recommendations). 11 variant candidates, 10 interaction candidates, 10 biomarker candidates, 9 safety candidates. Remaining identifier and label audits, full registry normalization and transcript/protein reconciliation pending.

- [pharmacogenomics/clinical-pairs.md](pharmacogenomics/clinical-pairs.md)
- [genomics/pgx-variant-candidates.md](genomics/pgx-variant-candidates.md)
- [interactions/priority-pairs.md](interactions/priority-pairs.md)
- [biomarkers/priority-records.md](biomarkers/priority-records.md)
- [adverse-effects/priority-records.md](adverse-effects/priority-records.md)
- [medications/aripiprazole.md](medications/aripiprazole.md)
- [medications/atomoxetine.md](medications/atomoxetine.md)
- [medications/azathioprine.md](medications/azathioprine.md)
- [medications/carbamazepine.md](medications/carbamazepine.md)
- [medications/lamotrigine.md](medications/lamotrigine.md)
- [medications/lithium.md](medications/lithium.md)
- [medications/mercaptopurine.md](medications/mercaptopurine.md)
- [medications/phenytoin.md](medications/phenytoin.md)
- [medications/sertraline.md](medications/sertraline.md)
- [medications/tacrolimus.md](medications/tacrolimus.md)
- [medications/thioguanine.md](medications/thioguanine.md)
- [medications/warfarin.md](medications/warfarin.md)

## Batches 45–46: metabolic and cardiovascular starter delivery

189 Markdown documents; 46 disease chapters and medication catalogs; 530 distinct literal medication mentions; 289 gene candidates counted from registry rows. Twelve new disease chapters and catalogs added. These are initial inventories, not exhaustive or independently label-audited. Earlier integration tasks remain open.

- [cardiovascular/aortic-aneurysm.md](cardiovascular/aortic-aneurysm.md) — [medication catalog](pharmacology/disease-catalogs/aortic-aneurysm.md)
- [cardiovascular/atrial-fibrillation.md](cardiovascular/atrial-fibrillation.md) — [medication catalog](pharmacology/disease-catalogs/atrial-fibrillation.md)
- [cardiovascular/cardiomyopathy.md](cardiovascular/cardiomyopathy.md) — [medication catalog](pharmacology/disease-catalogs/cardiomyopathy.md)
- [cardiovascular/coronary-artery-disease.md](cardiovascular/coronary-artery-disease.md) — [medication catalog](pharmacology/disease-catalogs/coronary-artery-disease.md)
- [cardiovascular/hypertension.md](cardiovascular/hypertension.md) — [medication catalog](pharmacology/disease-catalogs/hypertension.md)
- [cardiovascular/long-qt-syndrome.md](cardiovascular/long-qt-syndrome.md) — [medication catalog](pharmacology/disease-catalogs/long-qt-syndrome.md)
- [metabolic/familial-hypercholesterolemia.md](metabolic/familial-hypercholesterolemia.md) — [medication catalog](pharmacology/disease-catalogs/familial-hypercholesterolemia.md)
- [metabolic/metabolic-syndrome.md](metabolic/metabolic-syndrome.md) — [medication catalog](pharmacology/disease-catalogs/metabolic-syndrome.md)
- [metabolic/mitochondrial-disorders.md](metabolic/mitochondrial-disorders.md) — [medication catalog](pharmacology/disease-catalogs/mitochondrial-disorders.md)
- [metabolic/obesity.md](metabolic/obesity.md) — [medication catalog](pharmacology/disease-catalogs/obesity.md)
- [metabolic/phenylketonuria.md](metabolic/phenylketonuria.md) — [medication catalog](pharmacology/disease-catalogs/phenylketonuria.md)
- [metabolic/type-2-diabetes.md](metabolic/type-2-diabetes.md) — [medication catalog](pharmacology/disease-catalogs/type-2-diabetes.md)
