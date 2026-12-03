# BioMolecular Atlas

A structured, evidence-based biomedical knowledge base integrating genomics, transcriptomics, proteomics, biological pathways, disease mechanisms and pharmacogenomics.

**Current focus:** psychiatric, neurodevelopmental and autoimmune/immune-mediated research.

## Project status

| Area | Current coverage |
|---|---|
| Markdown documents | 267 |
| Disease medication catalogs | 74 |
| Gene registry | 371 genes; identity reconciled with HGNC, NCBI, Ensembl and UniProt ([audit](genes/IDENTITY_AUDIT.md)) |
| Gene profiles | 29 |
| Transcripts | MANE Select pairs for 369 genes ([table](transcripts/MANE_SELECT.md)) |
| Proteins | Canonical UniProt accessions for 370 genes ([table](proteins/UNIPROT.md)) |
| Medication mentions | 838 literal strings; RxNorm pass in [NORMALIZATION.md](medications/NORMALIZATION.md) |
| Medication profiles | 12 |
| Research batches | 1–62 initial content; 63, 65–67 and 74 automated gates (see [RESEARCH_PROGRAM.md](RESEARCH_PROGRAM.md)) |
| Scientific validation | Identifiers checked; disease, drug and variant claims still unvalidated |

Counts are computed by [tools/consistency_audit.py](tools/consistency_audit.py) ([latest report](evidence/consistency-audit.md)). Registry inclusion is not evidence validation.

## Learning path

Start with molecular biology, then learn brain signaling, disease genetics, medication mechanisms and advanced molecular research. Chapters progress from basics to intermediate and advanced topics.

### 1. Molecular and neurological foundations

| Chapter | Topics |
|---|---|
| [Molecular biology](foundations/molecular-biology.md) | Genes, variants and biological identifiers |
| [DNA, RNA and proteins](foundations/dna-rna-proteins.md) | Transcription, translation and RNA types |
| [Genetic code](foundations/genetic-code.md) | All 64 standard RNA codons |
| [Inheritance and variants](foundations/inheritance-and-variants.md) | SNPs, CNVs, haplotypes and nomenclature |
| [Gene expression](foundations/gene-expression.md) | RNA-seq, epigenetics and eQTLs |
| [Brain biology](foundations/brain-biology.md) | Brain regions, neurons and glia |

### 2. Biological pathways

| Chapter | Topics |
|---|---|
| [Neurotransmitters](pathways/neurotransmitters.md) | Receptors, enzymes and transporters |
| [Dopamine](pathways/dopamine.md) | Synthesis, signaling and metabolism |
| [Serotonin](pathways/serotonin.md) | Receptor signaling and medication targets |
| [Glutamate and GABA](pathways/glutamate-gaba.md) | Excitatory and inhibitory signaling |

### 3. Psychiatric and neurodevelopmental research

| Chapter | Topics |
|---|---|
| [Gene–drug–disorder overview](psychiatry/gene-drug-disorder.md) | Disease associations versus drug targets and metabolism |
| [Schizophrenia](psychiatry/schizophrenia.md) | Common and rare variants, synaptic biology |
| [Bipolar disorder](psychiatry/bipolar-disorder.md) | Polygenic susceptibility and lithium research |
| [Depression](psychiatry/depression.md) | Genetic architecture and candidate-gene limitations |
| [ADHD](psychiatry/adhd.md) | Neurodevelopment and catecholamine pharmacology |
| [OCD](psychiatry/ocd.md) | Genetic loci, circuits and RNA modification |
| [PTSD](psychiatry/ptsd.md) | Trauma, stress regulation and genetic susceptibility |
| [Anxiety disorders](psychiatry/anxiety.md) | Stress signaling, GABA and serotonin |
| [Autism](psychiatry/autism.md) | Neurodevelopment, rare variants and CNVs |

### 4. Pharmacology

- [Antipsychotics](pharmacology/antipsychotics.md): receptor actions, metabolism and safety.
- [Antidepressants](pharmacology/antidepressants.md): medication classes, mechanisms and pharmacogenomics.

### 5. Gene atlas

The [complete gene registry](genes/REGISTRY.md) lists 371 genes across neurotransmission, stress regulation, medication metabolism and safety, signaling, immunity, cardiometabolic, oncology and rare-disease modules. Identifiers for every row are reconciled in the [gene identity audit](genes/IDENTITY_AUDIT.md). Selected profiles:

| Individual profile | Focus |
|---|---|
| [COMT](genes/comt.md) | Catecholamine metabolism |
| [DRD2](genes/drd2.md) | Dopamine receptor |
| [SLC6A4](genes/slc6a4.md) | Serotonin transporter |
| [CYP2C19](genes/cyp2c19.md) | Drug metabolism |
| [BDNF](genes/bdnf.md) | Neurotrophic signaling |
| [CACNA1C](genes/cacna1c.md) | Calcium channels |
| [GRIN2A](genes/grin2a.md) | NMDA receptor |

All 29 profiles are linked from the registry; the remaining 342 genes are registry entries awaiting individual profiles and claim-specific evidence verification.

## Research roadmap

| Batch | Scope | Status |
|---|---|---|
| 1–2 | Project foundation, inheritance and schizophrenia | Initial chapters |
| 3 | Genetic code, expression and brain biology | Initial chapters |
| 4 | Neurotransmitters and signaling | Initial chapters |
| 5 | Bipolar disorder, depression and pharmacology | Initial chapters |
| 6 | Individual gene profiles | 7 starter profiles |
| 7 | ADHD, OCD, PTSD, anxiety, autism and gene inventory | Initial chapters and registry |
| 8 | Stimulants, anxiolytics, mood stabilizers and anticonvulsants | Initial chapter(s) |
| 9 | CYP enzymes, HLA alleles and pharmacogenomics | Initial chapter(s) |
| 10 | Transcriptomics and versioned RNA accessions | Initial chapter(s) |
| 11 | Proteomics and molecular binding | Initial chapter(s) |
| 12 | Variant catalog and HGVS | Initial chapter(s) |
| 13 | Advanced signaling pathways | Initial chapter(s) |
| 14 | Clinical evidence and biomarkers | Initial chapter(s) |
| 15 | Computational genetics | Initial chapter(s) |
| 16 | Cross-disorder integration and validation | Initial chapter(s) |

See [ROADMAP.md](ROADMAP.md) for detailed milestones. Additional psychiatric conditions and broader disease modules remain future work.

## Repository structure

```text
biomolecular-atlas/
├── README.md
├── METHODOLOGY.md
├── ROADMAP.md
├── DATA_DICTIONARY.md
├── LICENSE
├── foundations/
├── pathways/
├── psychiatry/
├── pharmacology/
├── genes/
├── genomics/
├── omics/
├── clinical/
├── autoimmune/
├── immunology/
├── neuroimmunology/
└── neurology/
```

## Research standards and limitations

See [METHODOLOGY.md](METHODOLOGY.md) for evidence, identifiers and reproducibility conventions. Distinguish disease associations, molecular functions, expression findings, drug targets, metabolism and clinical actionability. Preserve conflicting and negative results. Current chapters are introductory research drafts, not exhaustive systematic reviews; transcript accessions, variant-level statistics and references still need comprehensive verification.

## Data strategy

Markdown is the canonical format. Use consistent headings, identifiers and tables for future Python validation and export to CSV, JSON, SQLite and knowledge graphs. Validation scripts in [tools/](tools/README.md) use only the Python 3 standard library; dated TSV snapshots are in `data/`.

## Maintenance checklist

Every research batch must update this README and the roadmap before it is considered delivered:

- Index every new or renamed research document with a working relative link.
- Reconcile document and gene counts against the actual repository inventory.
- Update batch status and distinguish initial coverage from scientific validation.
- Update gene registry/profile status when applicable.
- Record outstanding evidence gaps and the next research priorities.
- Check local links and preserve the existing license.

## Scope and license

Educational research only, not a diagnostic or prescribing tool. Do not upload personal genomic or medical records to this public repository. See [LICENSE](LICENSE); external datasets retain their own terms.

## Batches 8–16: expanded research index

- [DATA_DICTIONARY](DATA_DICTIONARY.md)
- [clinical/clinical evidence](clinical/clinical-evidence.md)
- [genes/cyp1a2](genes/cyp1a2.md)
- [genes/cyp2b6](genes/cyp2b6.md)
- [genes/cyp2d6](genes/cyp2d6.md)
- [genes/cyp3a4](genes/cyp3a4.md)
- [genes/drd3](genes/drd3.md)
- [genes/gabra1](genes/gabra1.md)
- [genes/hla a](genes/hla-a.md)
- [genes/hla b](genes/hla-b.md)
- [genes/htr1a](genes/htr1a.md)
- [genes/htr2a](genes/htr2a.md)
- [genes/slc6a2](genes/slc6a2.md)
- [genes/slc6a3](genes/slc6a3.md)
- [genomics/computational genetics](genomics/computational-genetics.md)
- [genomics/variant catalog](genomics/variant-catalog.md)
- [omics/proteomics](omics/proteomics.md)
- [omics/transcriptomics](omics/transcriptomics.md)
- [pathways/intracellular signaling](pathways/intracellular-signaling.md)
- [pharmacology/anxiolytics](pharmacology/anxiolytics.md)
- [pharmacology/mood stabilizers](pharmacology/mood-stabilizers.md)
- [pharmacology/pharmacogenomics](pharmacology/pharmacogenomics.md)
- [pharmacology/stimulants](pharmacology/stimulants.md)
- [psychiatry/cross disorder](psychiatry/cross-disorder.md)

All batches have initial coverage; comprehensive source verification, transcript accession extraction, normalized variants and automated validation remain pending.

## Autoimmune and immunology module (Batches 17–30)

21 disease chapters cover classical autoimmune and related immune-mediated conditions. All are initial drafts.

### autoimmune/dermatological

- [alopecia areata](autoimmune/dermatological/alopecia-areata.md)
- [psoriasis](autoimmune/dermatological/psoriasis.md)
- [vitiligo](autoimmune/dermatological/vitiligo.md)

### autoimmune/endocrine

- [addison disease](autoimmune/endocrine/addison-disease.md)
- [graves disease](autoimmune/endocrine/graves-disease.md)
- [hashimoto thyroiditis](autoimmune/endocrine/hashimoto-thyroiditis.md)
- [type 1 diabetes](autoimmune/endocrine/type-1-diabetes.md)

### autoimmune/gastrointestinal

- [autoimmune hepatitis](autoimmune/gastrointestinal/autoimmune-hepatitis.md)
- [celiac disease](autoimmune/gastrointestinal/celiac-disease.md)
- [crohn disease](autoimmune/gastrointestinal/crohn-disease.md)
- [ulcerative colitis](autoimmune/gastrointestinal/ulcerative-colitis.md)

### autoimmune/neurological

- [anti nmda receptor encephalitis](autoimmune/neurological/anti-nmda-receptor-encephalitis.md)
- [multiple sclerosis](autoimmune/neurological/multiple-sclerosis.md)
- [myasthenia gravis](autoimmune/neurological/myasthenia-gravis.md)

### autoimmune/rheumatological

- [ankylosing spondylitis](autoimmune/rheumatological/ankylosing-spondylitis.md)
- [antiphospholipid syndrome](autoimmune/rheumatological/antiphospholipid-syndrome.md)
- [lupus](autoimmune/rheumatological/lupus.md)
- [psoriatic arthritis](autoimmune/rheumatological/psoriatic-arthritis.md)
- [rheumatoid arthritis](autoimmune/rheumatological/rheumatoid-arthritis.md)
- [sjogren disease](autoimmune/rheumatological/sjogren-disease.md)
- [systemic sclerosis](autoimmune/rheumatological/systemic-sclerosis.md)

### genomics

- [autoimmune genetics](genomics/autoimmune-genetics.md)

### immunology

- [antibodies](immunology/antibodies.md)
- [complement](immunology/complement.md)
- [cytokines](immunology/cytokines.md)
- [hla mhc](immunology/hla-mhc.md)
- [immune system](immunology/immune-system.md)
- [immune tolerance](immunology/immune-tolerance.md)

### neuroimmunology

- [psychiatric immune connections](neuroimmunology/psychiatric-immune-connections.md)

### omics

- [cross disease integration](omics/cross-disease-integration.md)

### pharmacology

- [immunotherapies](pharmacology/immunotherapies.md)

## Next expansion

Neurological initial chapters are delivered; metabolic, cardiovascular, oncology, rare genetic and infectious disease modules are planned, alongside evidence validation.

## Neurological diseases

- [als](neurology/als.md)
- [alzheimer disease](neurology/alzheimer-disease.md)
- [epilepsy](neurology/epilepsy.md)
- [huntington disease](neurology/huntington-disease.md)
- [parkinson disease](neurology/parkinson-disease.md)

## Disease medication coverage

- [Medication catalog standard](pharmacology/CATALOG_STANDARD.md)
- [Bipolar medication inventory](pharmacology/disease-catalogs/bipolar-disorder.md): expanded draft; label audit pending.
- All eight psychiatric and neurodevelopmental catalogs now have expanded initial inventories. The 26 autoimmune and neurological catalogs now have expanded initial inventories; future chapters require explicit verification status.

### Psychiatric medication catalogs

- [schizophrenia](pharmacology/disease-catalogs/schizophrenia.md)
- [depression](pharmacology/disease-catalogs/depression.md)
- [adhd](pharmacology/disease-catalogs/adhd.md)
- [ocd](pharmacology/disease-catalogs/ocd.md)
- [ptsd](pharmacology/disease-catalogs/ptsd.md)
- [anxiety](pharmacology/disease-catalogs/anxiety.md)
- [autism](pharmacology/disease-catalogs/autism.md)

## Repository-wide medication inventory status

All 34 disease chapters now have linked initial medication catalogs (8 psychiatric, 21 autoimmune/immune-mediated, 5 neurological). No catalog has completed individual regulatory label and claim-level guideline reconciliation. Next: normalized individual medication records, safety, identifiers and centralized registry.

### Autoimmune and neurological medication catalogs

- [alopecia areata](pharmacology/disease-catalogs/alopecia-areata.md)
- [psoriasis](pharmacology/disease-catalogs/psoriasis.md)
- [vitiligo](pharmacology/disease-catalogs/vitiligo.md)
- [addison disease](pharmacology/disease-catalogs/addison-disease.md)
- [graves disease](pharmacology/disease-catalogs/graves-disease.md)
- [hashimoto thyroiditis](pharmacology/disease-catalogs/hashimoto-thyroiditis.md)
- [type 1 diabetes](pharmacology/disease-catalogs/type-1-diabetes.md)
- [autoimmune hepatitis](pharmacology/disease-catalogs/autoimmune-hepatitis.md)
- [celiac disease](pharmacology/disease-catalogs/celiac-disease.md)
- [crohn disease](pharmacology/disease-catalogs/crohn-disease.md)
- [ulcerative colitis](pharmacology/disease-catalogs/ulcerative-colitis.md)
- [anti nmda receptor encephalitis](pharmacology/disease-catalogs/anti-nmda-receptor-encephalitis.md)
- [multiple sclerosis](pharmacology/disease-catalogs/multiple-sclerosis.md)
- [myasthenia gravis](pharmacology/disease-catalogs/myasthenia-gravis.md)
- [ankylosing spondylitis](pharmacology/disease-catalogs/ankylosing-spondylitis.md)
- [antiphospholipid syndrome](pharmacology/disease-catalogs/antiphospholipid-syndrome.md)
- [lupus](pharmacology/disease-catalogs/lupus.md)
- [psoriatic arthritis](pharmacology/disease-catalogs/psoriatic-arthritis.md)
- [rheumatoid arthritis](pharmacology/disease-catalogs/rheumatoid-arthritis.md)
- [sjogren disease](pharmacology/disease-catalogs/sjogren-disease.md)
- [systemic sclerosis](pharmacology/disease-catalogs/systemic-sclerosis.md)
- [als](pharmacology/disease-catalogs/als.md)
- [alzheimer disease](pharmacology/disease-catalogs/alzheimer-disease.md)
- [epilepsy](pharmacology/disease-catalogs/epilepsy.md)
- [huntington disease](pharmacology/disease-catalogs/huntington-disease.md)
- [parkinson disease](pharmacology/disease-catalogs/parkinson-disease.md)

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

## Batches 47–62: starter expansion

257 Markdown documents; 74 disease catalogs; 838 literal medication mentions; 372 gene candidate rows. Added 28 disease chapters with linked medication inventories and 12 omics chapters. All are starter drafts, not exhaustive or claim-level audited. Earlier integration and normalization remain open.

- [infectious-diseases/covid-19.md](infectious-diseases/covid-19.md)
- [infectious-diseases/hepatitis-b.md](infectious-diseases/hepatitis-b.md)
- [infectious-diseases/hepatitis-c.md](infectious-diseases/hepatitis-c.md)
- [infectious-diseases/hiv.md](infectious-diseases/hiv.md)
- [infectious-diseases/hpv.md](infectious-diseases/hpv.md)
- [infectious-diseases/influenza.md](infectious-diseases/influenza.md)
- [infectious-diseases/malaria.md](infectious-diseases/malaria.md)
- [infectious-diseases/tuberculosis.md](infectious-diseases/tuberculosis.md)
- [neurology/als.md](neurology/als.md)
- [neurology/alzheimer-disease.md](neurology/alzheimer-disease.md)
- [neurology/ataxia.md](neurology/ataxia.md)
- [neurology/epilepsy.md](neurology/epilepsy.md)
- [neurology/frontotemporal-dementia.md](neurology/frontotemporal-dementia.md)
- [neurology/huntington-disease.md](neurology/huntington-disease.md)
- [neurology/migraine.md](neurology/migraine.md)
- [neurology/narcolepsy.md](neurology/narcolepsy.md)
- [neurology/parkinson-disease.md](neurology/parkinson-disease.md)
- [neurology/restless-legs-syndrome.md](neurology/restless-legs-syndrome.md)
- [omics/cross-disease-integration.md](omics/cross-disease-integration.md)
- [omics/epigenomics.md](omics/epigenomics.md)
- [omics/exposomics.md](omics/exposomics.md)
- [omics/glycomics.md](omics/glycomics.md)
- [omics/immunomics.md](omics/immunomics.md)
- [omics/interactomics.md](omics/interactomics.md)
- [omics/lipidomics.md](omics/lipidomics.md)
- [omics/metabolomics.md](omics/metabolomics.md)
- [omics/microbiomics.md](omics/microbiomics.md)
- [omics/nutrigenomics.md](omics/nutrigenomics.md)
- [omics/proteomics.md](omics/proteomics.md)
- [omics/structural-biology.md](omics/structural-biology.md)
- [omics/systems-biology.md](omics/systems-biology.md)
- [omics/toxicogenomics.md](omics/toxicogenomics.md)
- [omics/transcriptomics.md](omics/transcriptomics.md)
- [oncology/breast-cancer.md](oncology/breast-cancer.md)
- [oncology/colorectal-cancer.md](oncology/colorectal-cancer.md)
- [oncology/leukemia.md](oncology/leukemia.md)
- [oncology/lung-cancer.md](oncology/lung-cancer.md)
- [oncology/lymphoma.md](oncology/lymphoma.md)
- [oncology/melanoma.md](oncology/melanoma.md)
- [oncology/ovarian-cancer.md](oncology/ovarian-cancer.md)
- [oncology/pancreatic-cancer.md](oncology/pancreatic-cancer.md)
- [oncology/prostate-cancer.md](oncology/prostate-cancer.md)
- [rare-diseases/cystic-fibrosis.md](rare-diseases/cystic-fibrosis.md)
- [rare-diseases/ehlers-danlos-syndromes.md](rare-diseases/ehlers-danlos-syndromes.md)
- [rare-diseases/fragile-x-syndrome.md](rare-diseases/fragile-x-syndrome.md)
- [rare-diseases/marfan-syndrome.md](rare-diseases/marfan-syndrome.md)
- [rare-diseases/muscular-dystrophy.md](rare-diseases/muscular-dystrophy.md)
- [rare-diseases/sickle-cell-disease.md](rare-diseases/sickle-cell-disease.md)

## Coordinated research program (63–74)

- [Research program](RESEARCH_PROGRAM.md)
- [Research queue](evidence/WORK_QUEUE.md)
- [Source matrix](evidence/SOURCE_MATRIX.md)

Coordination documents delivered; scientific workstreams remain open. Baseline: 74 disease catalogs, 372 gene candidates, 838 medication mentions. No new molecular claims validated in this coordination update.
