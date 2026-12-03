# Medication profile schema

One canonical ingredient record; separate salts, combinations, routes and products. Fields: local ID, normalized name, RxCUI and term type, UNII, PubChem CID where applicable, ChEMBL ID, target accession, mechanism, assay, metabolism, transporter, indication, jurisdiction, formulation, label version, safety, interaction, evidence and review status. Do not force small-molecule identifiers onto biologics. Use NA for unavailable data; distinguish not applicable from unverified.

[NLM RxNorm overview](https://www.nlm.nih.gov/research/umls/rxnorm/overview.html) | [RxNorm API](https://lhncbc.nlm.nih.gov/RxNav/APIs/) | [DailyMed](https://dailymed.nlm.nih.gov/)
