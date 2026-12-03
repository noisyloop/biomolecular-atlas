"""Shared helpers for BioMolecular Atlas validation scripts (stdlib only)."""
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "biomolecular-atlas-validator/0.1"


def http_json(url, data=None, headers=None, retries=4, pause=0.0):
    hdrs = {"Accept": "application/json", "User-Agent": UA}
    if headers:
        hdrs.update(headers)
    body = None
    if data is not None:
        body = json.dumps(data).encode() if not isinstance(data, bytes) else data
        hdrs.setdefault("Content-Type", "application/json")
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=body, headers=hdrs)
            with urllib.request.urlopen(req, timeout=60) as r:
                out = json.loads(r.read().decode())
            if pause:
                time.sleep(pause)
            return out
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == retries - 1:
                raise
        except Exception:
            if attempt == retries - 1:
                raise
        time.sleep(2 ** attempt)


def md_table_rows(path, first_header):
    """Yield cell lists for rows of the Markdown table whose first header cell equals first_header."""
    rows, inside = [], False
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[0] == first_header:
                inside = True
                continue
            if inside and set("".join(cells)) <= set("-: "):
                continue
            if inside:
                rows.append(cells)
        elif inside and line.startswith("#"):
            inside = False
    return rows


def write_tsv(path, header, rows):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\t".join(header) + "\n")
        for r in rows:
            f.write("\t".join("NA" if r.get(h) in (None, "", []) else str(r.get(h)) for h in header) + "\n")


def read_tsv(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    return [dict(zip(header, l.split("\t"))) for l in lines[1:]]


def quote(s):
    return urllib.parse.quote(s, safe="")


LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
