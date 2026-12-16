#!/usr/bin/env python3
"""After a mathematical review, record the selected correspondence digests."""

import argparse
import json

import check_formal_artifact as audit


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selector", nargs="?", choices=audit.PASSAGES)
    parser.add_argument("--all", action="store_true", help="establish a reviewed initial baseline")
    args = parser.parse_args()
    if bool(args.selector) == args.all:
        parser.error("specify one passage selector or --all")
    manifest = json.loads(audit.CLAIMS.read_text(encoding="utf-8"))
    audit.check_selectors(manifest["claims"])
    signatures = audit.terminal_signatures(audit.reviewer_sources(manifest))
    for row in manifest["claims"]:
        if args.all or audit.passage_key(row) == args.selector:
            row.update(audit.digests(row, signatures))
    audit.CLAIMS.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")


if __name__ == "__main__":
    main()
