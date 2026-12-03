"""Batch 65-67: reconcile every gene-registry symbol against HGNC, NCBI Gene,
Ensembl and UniProt. Writes data/gene_identity.tsv.

Usage: python3 tools/gene_identity.py
"""
import datetime
import sys

from atlas_common import ROOT, http_json, md_table_rows, quote, write_tsv

HGNC = "https://rest.genenames.org/fetch/{field}/{value}"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&retmode=json&id={ids}"
ENSEMBL = "https://rest.ensembl.org/lookup/id?content-type=application/json"
UNIPROT = ("https://rest.uniprot.org/uniprotkb/accessions?format=json&fields="
           "accession,reviewed,organism_id,gene_primary,protein_name,length,sequence_version,"
           "version,date_modified&accessions={q}")


def hgnc_lookup(symbol):
    for field in ("symbol", "prev_symbol", "alias_symbol"):
        res = http_json(HGNC.format(field=field, value=quote(symbol)), pause=0.12)
        docs = (res or {}).get("response", {}).get("docs", [])
        if docs:
            return field, docs
    return None, []


def main():
    today = datetime.date.today().isoformat()
    rows = md_table_rows(ROOT / "genes/REGISTRY.md", "Gene")
    out = []
    for cells in rows:
        sym = cells[0]
        field, docs = hgnc_lookup(sym)
        r = {"registry_symbol": sym, "registry_system": cells[1], "hgnc_match": field or "none",
             "hgnc_candidates": len(docs), "checked": today}
        if len(docs) == 1:
            d = docs[0]
            mane = d.get("mane_select") or []
            r.update({
                "hgnc_id": d.get("hgnc_id"), "approved_symbol": d.get("symbol"),
                "hgnc_status": d.get("status"), "name": d.get("name"),
                "locus_group": d.get("locus_group"), "locus_type": d.get("locus_type"),
                "location": d.get("location"), "hgnc_modified": d.get("date_modified"),
                "ncbi_gene_id": d.get("entrez_id"), "ensembl_gene_id": d.get("ensembl_gene_id"),
                "uniprot_ids": ";".join(d.get("uniprot_ids") or []),
                "mane_enst": next((m for m in mane if m.startswith("ENST")), None),
                "mane_refseq": next((m for m in mane if m.startswith("N")), None),
            })
        elif docs:
            r["note"] = "ambiguous: " + ";".join(f"{d['symbol']}({d['hgnc_id']})" for d in docs)
        out.append(r)
        print(sym, field, r.get("approved_symbol"), file=sys.stderr)

    # NCBI Gene cross-check
    ids = [r["ncbi_gene_id"] for r in out if r.get("ncbi_gene_id")]
    ncbi = {}
    for i in range(0, len(ids), 150):
        res = http_json(EUTILS.format(ids=",".join(ids[i:i + 150])), pause=0.4)
        for uid in res["result"]["uids"]:
            ncbi[uid] = res["result"][uid]
    for r in out:
        n = ncbi.get(r.get("ncbi_gene_id") or "")
        if n:
            gi = (n.get("genomicinfo") or [{}])[0]
            r.update({"ncbi_symbol": n.get("nomenclaturesymbol") or n.get("name"), "ncbi_locus_tag": n.get("name"),
                      "ncbi_status": "live" if str(n.get("status")) in ("", "0") and str(n.get("currentid")) in ("", "0") else f"status {n.get('status')} current {n.get('currentid')}",
                      "ncbi_chromosome": n.get("chromosome"), "ncbi_maplocation": n.get("maplocation"),
                      "grch38_chr_accession": gi.get("chraccver"),
                      "grch38_start": int(gi["chrstart"]) + 1 if gi.get("chrstart") else None,
                      "grch38_stop": int(gi["chrstop"]) + 1 if gi.get("chrstop") else None})
            if gi.get("chrstart") and int(gi["chrstart"]) > int(gi["chrstop"]):
                r["grch38_start"], r["grch38_stop"] = r["grch38_stop"], r["grch38_start"]

    # Ensembl cross-check (current release, GRCh38)
    eids = [r["ensembl_gene_id"] for r in out if r.get("ensembl_gene_id")]
    ens = {}
    for i in range(0, len(eids), 200):
        ens.update(http_json(ENSEMBL, data={"ids": eids[i:i + 200]}, pause=0.3) or {})
    for r in out:
        e = ens.get(r.get("ensembl_gene_id") or "")
        if e:
            r.update({"ensembl_symbol": e.get("display_name"), "ensembl_biotype": e.get("biotype"),
                      "ensembl_assembly": e.get("assembly_name"), "ensembl_version": e.get("version"),
                      "ensembl_chr": e.get("seq_region_name")})

    # UniProt cross-check
    accs = sorted({a for r in out for a in (r.get("uniprot_ids") or "").split(";") if a})
    uni = {}
    for i in range(0, len(accs), 100):
        q = ",".join(accs[i:i + 100])
        res = http_json(UNIPROT.format(q=q), pause=0.3)
        for e in res.get("results", []):
            uni[e["primaryAccession"]] = e
    for r in out:
        a = (r.get("uniprot_ids") or "").split(";")[0]
        u = uni.get(a)
        if u:
            genes = u.get("genes") or [{}]
            pd = u.get("proteinDescription", {})
            pname = (pd.get("recommendedName") or (pd.get("submissionNames") or [{}])[0]).get("fullName", {}).get("value")
            r.update({"uniprot_primary": a, "uniprot_reviewed": "Swiss-Prot" if "Swiss-Prot" in u.get("entryType", "") else "TrEMBL",
                      "uniprot_gene": genes[0].get("geneName", {}).get("value"),
                      "uniprot_taxon": u.get("organism", {}).get("taxonId"),
                      "uniprot_protein": pname, "uniprot_length": u.get("sequence", {}).get("length"),
                      "uniprot_seq_version": u.get("entryAudit", {}).get("sequenceVersion"),
                      "uniprot_entry_version": u.get("entryAudit", {}).get("entryVersion"),
                      "uniprot_modified": u.get("entryAudit", {}).get("lastAnnotationUpdateDate")})

    # Consistency flags
    for r in out:
        flags = []
        if r["hgnc_match"] != "symbol":
            flags.append("registry symbol not current approved symbol" if r.get("approved_symbol") else "no unique HGNC match")
        if r.get("hgnc_status") and r["hgnc_status"] != "Approved":
            flags.append("HGNC status " + r["hgnc_status"])
        if r.get("ncbi_gene_id") and r.get("ncbi_symbol") != r.get("approved_symbol"):
            flags.append("NCBI symbol differs")
        if r.get("ncbi_gene_id") and not r.get("ncbi_symbol"):
            flags.append("NCBI record not returned")
        if r.get("ensembl_gene_id") and not r.get("ensembl_symbol"):
            flags.append("Ensembl ID not in current release")
        elif r.get("ensembl_symbol") and r["ensembl_symbol"] != r.get("approved_symbol"):
            flags.append("Ensembl display name differs")
        if r.get("uniprot_gene") and r["uniprot_gene"] != r.get("approved_symbol"):
            flags.append("UniProt gene name differs")
        if r.get("locus_group") == "protein-coding gene" and not r.get("mane_enst"):
            flags.append("no MANE Select in HGNC")
        if r.get("uniprot_ids") and ";" in r["uniprot_ids"]:
            flags.append("multiple UniProt accessions")
        r["flags"] = "; ".join(flags) or "none"
        r["review_status"] = "source-checked" if r.get("hgnc_id") and r.get("ncbi_symbol") else "needs review"

    header = ["registry_symbol", "registry_system", "hgnc_match", "hgnc_candidates", "approved_symbol", "hgnc_id",
              "hgnc_status", "name", "locus_group", "locus_type", "location", "hgnc_modified", "ncbi_gene_id",
              "ncbi_symbol", "ncbi_locus_tag", "ncbi_status", "ncbi_chromosome", "ncbi_maplocation", "grch38_chr_accession",
              "grch38_start", "grch38_stop", "ensembl_gene_id", "ensembl_symbol", "ensembl_version",
              "ensembl_biotype", "ensembl_assembly", "ensembl_chr", "mane_enst", "mane_refseq", "uniprot_ids",
              "uniprot_primary", "uniprot_reviewed", "uniprot_gene", "uniprot_taxon", "uniprot_protein",
              "uniprot_length", "uniprot_seq_version", "uniprot_entry_version", "uniprot_modified", "flags",
              "review_status", "note", "checked"]
    write_tsv(ROOT / "data/gene_identity.tsv", header, out)
    print(f"wrote {len(out)} rows", file=sys.stderr)


if __name__ == "__main__":
    main()
