"""Batch 63: normalize literal medication mentions in medications/REGISTRY.md against RxNorm (RxNav API).
Writes data/medication_normalization.tsv.

Match levels:
  exact       - RxNav exact string match (search=0) to an ingredient-level concept (IN/PIN/MIN)
  normalized  - RxNav normalized string match (search=2); candidate, needs human review
  other-tty   - matched a non-ingredient concept (brand, class-like, dose form)
  none        - no RxNorm concept; class, placeholder, qualifier or non-drug entry
Usage: python3 tools/medication_normalize.py
"""
import datetime
import sys

from atlas_common import ROOT, http_json, md_table_rows, quote, write_tsv

BASE = "https://rxnav.nlm.nih.gov/REST"
INGREDIENT_TTYS = {"IN", "PIN", "MIN"}


def lookup(name, search):
    res = http_json(f"{BASE}/rxcui.json?name={quote(name)}&search={search}", pause=0.06) or {}
    return (res.get("idGroup") or {}).get("rxnormId") or []


def props(rxcui):
    res = http_json(f"{BASE}/rxcui/{rxcui}/properties.json", pause=0.06) or {}
    return res.get("properties") or {}


def main():
    today = datetime.date.today().isoformat()
    version = (http_json(f"{BASE}/version.json") or {}).get("version")
    out = []
    for cells in md_table_rows(ROOT / "medications/REGISTRY.md", "Source mention"):
        mention = cells[0]
        r = {"mention": mention, "catalog_count": cells[1].count("]("), "rxnorm_version": version, "checked": today}
        level, ids = "exact", lookup(mention, 0)
        if not ids:
            level, ids = "normalized", lookup(mention, 2)
        if not ids:
            r["match_level"] = "none"
        else:
            p = [props(i) for i in ids]
            r.update({"rxcui": ";".join(ids), "rxnorm_name": ";".join(x.get("name", "") for x in p),
                      "tty": ";".join(x.get("tty", "") for x in p)})
            ttys = {x.get("tty") for x in p}
            r["match_level"] = level if ttys & INGREDIENT_TTYS else "other-tty"
        r["review_status"] = {"exact": "source-checked", "normalized": "candidate",
                              "other-tty": "needs review", "none": "needs review"}[r["match_level"]]
        out.append(r)
        print(mention, r["match_level"], r.get("rxcui"), file=sys.stderr)
    header = ["mention", "catalog_count", "match_level", "rxcui", "rxnorm_name", "tty", "rxnorm_version",
              "review_status", "checked"]
    write_tsv(ROOT / "data/medication_normalization.tsv", header, out)
    print(f"wrote {len(out)} rows (RxNorm {version})", file=sys.stderr)


if __name__ == "__main__":
    main()
