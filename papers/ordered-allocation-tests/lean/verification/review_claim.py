"""Show one checked comparison or refresh its digests after review."""

import argparse
import json
import check_formal_artifact as c

parser = argparse.ArgumentParser()
parser.add_argument("label", choices=[c.LABEL])
parser.add_argument("--types", action="store_true")
parser.add_argument("--refresh", action="store_true", help="record reviewed statement and signature digests")
args = parser.parse_args()
manifest = json.loads(c.CLAIMS.read_text())
row = manifest["claims"][0]
signatures = c.terminal_signatures(c.reviewer_sources(manifest))
if args.refresh:
    row.update(c.digests(row, signatures))
    c.check_rows(manifest, signatures)
    c.CLAIMS.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
c.check_rows(manifest, signatures)
_, _, statement, proof, _ = c.passage()
print(c.LABEL, c.COVERAGE, f"{c.MANUSCRIPT.name} lines {statement} and {proof}")
for k in ("statement_digest", "passage_digest", "context_digest", "terminal_digest",
          "objects", "hypotheses", "conclusion", "proof_route", "cautions"):
    print(k, row[k])
types = c.expected_types()
for name in row["declarations"]:
    print(name, types[name] if args.types else "")
