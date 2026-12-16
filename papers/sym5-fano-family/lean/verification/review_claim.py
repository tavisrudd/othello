#!/usr/bin/env python3
"""Show one selected proof fragment beside its recorded Lean correspondence."""

import argparse
from contextlib import redirect_stdout
import hashlib
from io import StringIO
import json

import check_formal_artifact as audit


def render(selector: str, show_types: bool) -> str:
    manifest = json.loads(audit.CLAIMS.read_text(encoding="utf-8"))
    audit.check_selectors(manifest["claims"])
    row = next(r for r in manifest["claims"] if audit.passage_key(r) == selector)
    _, fragment, line, start, _ = audit.passage(selector)
    lines = [
        f"# {selector} · {row['coverage']}", "",
        f"Manuscript label  {row['manuscript_label']}",
        f"Statement  {audit.MANUSCRIPT.name}:{line}",
        f"Proof passage  {audit.MANUSCRIPT.name}:{start}–{start + fragment.count(chr(10))}",
        f"Manuscript SHA-256  {hashlib.sha256(audit.MANUSCRIPT.read_bytes()).hexdigest()}",
        f"Statement SHA-256  {row['statement_digest']}",
        f"Preceding proof context SHA-256  {row['context_digest']}",
        f"Passage SHA-256  {row['passage_digest']}", "",
    ]
    for key, title in [("objects", "Objects"), ("hypotheses", "Hypotheses"),
                       ("conclusion", "Paper conclusion"),
                       ("lean_conclusion", "Lean conclusion under the stated hypotheses"),
                       ("proof_route", "Lean argument and comparison with the paper"),
                       ("cautions", "Scope and limitations")]:
        lines.extend([f"## {title}", "", row[key], ""])
    inputs = ["- " + src for src in row["uses"]] or ["No additional labelled input in this passage."]
    lines.extend(["## Manuscript inputs", "", *inputs, "",
                  "## Lean declarations", "", f"Import {manifest['reviewer_module']}", ""])
    sources = {p.stem: p for p in audit.reviewer_sources(manifest)}
    types = audit.expected_types()
    axioms = audit.expected_axioms()
    for name in row["declarations"]:
        module, short = name.rsplit(".", 2)[1:]
        source = sources[module]
        number, = (i for i, text in enumerate(source.read_text(encoding="utf-8").splitlines(), 1)
                   if (match := audit.PUBLIC_DECLARATION.match(text)) and match[2] == short)
        lines.extend([name, f"{source.relative_to(audit.MANUSCRIPT_ROOT)}:{number}"])
        if show_types:
            lines.extend([types[name], "Recorded axioms  " + (", ".join(axioms[name]) or "none")])
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selector", choices=audit.PASSAGES)
    parser.add_argument("--types", action="store_true", help="show recorded types and axiom lists")
    args = parser.parse_args()
    with redirect_stdout(StringIO()):
        audit.main(["--source-only"])
    print(render(args.selector, args.types))


if __name__ == "__main__":
    main()
