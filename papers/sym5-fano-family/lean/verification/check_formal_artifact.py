#!/usr/bin/env python3
"""Check the static trust boundary of the paper-bundled Lean companion."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import dependency_graph
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAMESPACE = "TavisRudd.Papers.Sym5FanoFamily"
SOURCE_ROOT = ROOT / NAMESPACE.replace(".", "/")
CLAIMS = ROOT / "verification" / "claims.json"
EXPECTED_TYPES = ROOT / "verification" / "elaborated_types.json"
EXPECTED_AXIOMS = ROOT / "verification" / "expected_axioms.txt"
MANUSCRIPT_ROOT = ROOT.parent
AXIOM_AUDIT = SOURCE_ROOT / "Verification" / "AxiomAudit.lean"
MANUSCRIPT = MANUSCRIPT_ROOT / "sym5_fano_family.tex"
GRAPH = ROOT / "verification" / "dependency-graph.dot"
LEAN_README = ROOT / "README.md"
VERIFICATION_README = ROOT / "verification" / "README.md"

FORBIDDEN = {
    "sorry": re.compile(r"\bsorry\b"),
    "admit": re.compile(r"\badmit\b"),
    "project axiom": re.compile(r"(?m)^\s*axiom\s+"),
    "unsafe": re.compile(r"\bunsafe\b"),
    "native_decide": re.compile(r"\bnative_decide\b"),
    "implemented_by": re.compile(r"\bimplemented_by\b"),
    "opaque declaration": re.compile(r"(?m)^\s*opaque\s+"),
    "kernel skipping": re.compile(r"\bdebug\.skipKernelTC\b"),
    "task identifier": re.compile(r"\bC[0-9]{2,}\b"),
}
def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)




PUBLIC_DECLARATION = re.compile(
    r"^(?:noncomputable +)?(theorem|lemma|def|abbrev) +(\w+)(?=\s|:|$)"
)


def source_signatures(interface_sources: tuple[Path, ...]) -> dict[str, str]:
    """Read the declarations exported by the single-namespace modules.

    Include ambient variables and local notation. A theorem ends at its
    proof assignment, whereas a definition includes its value so that edits
    to the numerical data also invalidate the corresponding digest.
    """
    signatures: dict[str, str] = {}
    for source in interface_sources:
        text = source.read_text(encoding="utf-8")
        prefix = source.stem
        if re.findall(r"(?m)^namespace\s+(\S+)", text) != [f"TavisRudd.Papers.Sym5FanoFamily.{prefix}"]:
            fail(f"unexpected namespace in {source.name}")
        text = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
        text = re.sub(r"(?m)--.*$", "", text)
        # Accept only the declaration syntax used here. An unsupported
        # modifier, attribute or new declaration kind must get an explicit
        # parsing rule before it can enter the audited interface.
        for line in text.splitlines():
            if re.search(r"\b(?:theorem|lemma|abbrev|def|axiom|instance|inductive|class|"
                         r"opaque|structure|example|alias|export|initialize|syntax|macro|"
                         r"elab|constant|mutual)\b|@\[", line):
                if not (PUBLIC_DECLARATION.match(line) or
                        re.match(r"^(?:private theorem \w+ |local instance : |"
                                 r"attribute \[local instance\] \w)", line)):
                    fail(f"unsupported declaration syntax in {source.name}: {line[:80]}")
        chunks = re.split(r"(?m)(?=^(?:variable|local|private|noncomputable|theorem|lemma|"
                          r"abbrev|def|end|open|namespace)\b)", text)
        context = []
        for chunk in chunks:
            if chunk.startswith(("variable ", "local ", "open ")):
                context.append(chunk)
                continue
            match = PUBLIC_DECLARATION.match(chunk)
            if not match:
                continue
            kind, short = match.groups()
            key = f"{prefix}.{short}"
            if key in signatures:
                fail(f"duplicate terminal {key}")
            if kind in ("theorem", "lemma"):
                parts = re.split(r":=(?= by\b|\s*\n)", chunk, maxsplit=1)
                head, sep = parts[0], len(parts) == 2
                if not sep:
                    fail(f"missing proof boundary for {key}")
            else:
                head = chunk
            signatures[key] = " ".join(" ".join([*context, head]).split())
    return signatures


def terminal_signatures(interface_sources: tuple[Path, ...]) -> dict[str, str]:
    """Bind each source header and definition to its elaborated reviewer type."""
    headers = source_signatures(interface_sources)
    types = expected_types()
    if set(types) != {NAMESPACE + "." + name for name in headers}:
        fail("elaborated type inventory differs from the source declarations")
    return {name: header + "\n" + types[NAMESPACE + "." + name]
            for name, header in headers.items()}


def reviewer_sources(manifest: dict[str, object]) -> tuple[Path, ...]:
    """Resolve the declared section-level reviewer modules inside this package."""
    modules = manifest.get("reviewer_modules")
    if modules != [NAMESPACE + "." + module for module in (
            "Cohomology.Restriction", "PaperFacing.Translations",
            "LinearAlgebra.Separation", "PaperFacing.Joint",
            "Arithmetic.IntegralImage", "PaperFacing.Lift",
            "GroupTheory.RelativeIndex", "Arithmetic.PowerQuotient",
            "Cohomology.Denominators", "PaperFacing.Division", "PaperFacing.Degree",
            "GroupTheory.IndexExample", "GroupTheory.Stabilizer",
            "Cohomology.ContinuousDivision", "PaperFacing.Realization", "PaperFacing.Sharp",
            "Arithmetic.Multiplier", "Cohomology.Combination", "Cohomology.Witness",
            "PaperFacing.ExactLattice", "Arithmetic.ElementaryDivisors",
            "PaperFacing.AdaptedBasis", "Cohomology.BasisTransport", "PaperFacing.Transport",
            "Cohomology.GlobalClasses", "Cohomology.KernelTest", "PaperFacing.Saturation",
            "LinearAlgebra.Plane", "Cohomology.PlaneClasses", "Cohomology.FieldRestriction",
            "PaperFacing.Overlattice", "Arithmetic.MinusPower", "Arithmetic.TateImage",
            "Arithmetic.FifthAction", "PaperFacing.TateLift", "LinearAlgebra.ProductDifference",
            "LinearAlgebra.FullChain", "LinearAlgebra.ChainAction", "Arithmetic.Quintic",
            "Arithmetic.QuinticAction", "PaperFacing.QuinticDegree",
            "LinearAlgebra.QuinticInertia", "LinearAlgebra.AffineInertia", "PaperFacing.FourInertia",
            "Arithmetic.FrickeCount", "Arithmetic.FrickeRatio", "Arithmetic.FrickeSign",
            "Arithmetic.FrickeBox", "PaperFacing.FrickeSample", "PaperFacing.CentralProportion")]:
        fail("wrong reviewer module list")
    result = tuple(ROOT / (module.replace(".", "/") + ".lean") for module in modules)
    for source in result:
        if not source.is_relative_to(SOURCE_ROOT) or not source.is_file():
            fail(f"reviewer module does not resolve inside the package: {source}")
    aggregator = manifest.get("reviewer_module")
    if aggregator != NAMESPACE + ".PaperInterface":
        fail("claim map declares no reviewer aggregator")
    aggregator_source = ROOT / (aggregator.replace(".", "/") + ".lean")
    if not aggregator_source.is_file():
        fail("reviewer aggregator does not resolve inside the package")
    aggregator_text = aggregator_source.read_text(encoding="utf-8")
    for module in modules:
        if f"import {module}" not in aggregator_text.splitlines():
            fail(f"reviewer aggregator does not import {module}")
    if set(aggregator_text.splitlines()) - {"", *(f"import {module}" for module in modules)}:
        fail("expected an import-only reviewer aggregate")
    return result


def terminal_digest(declarations: list[str], signatures: dict[str, str], namespace: str) -> str:
    """Digest of the statements of one row's terminals, in the recorded order."""
    payload = []
    for declaration in declarations:
        name = declaration[len(namespace) + 1:]
        if name not in signatures:
            fail(f"no signature found for terminal {declaration}")
        payload.append(signatures[name])
    return hashlib.sha256("\n".join(payload).encode("utf-8")).hexdigest()


def check_public_docstrings(source: Path, text: str) -> None:
    lines = text.splitlines()
    comment_depth = 0
    for index, line in enumerate(lines):
        if comment_depth:
            comment_depth += line.count("/-") - line.count("-/")
            continue
        if line.lstrip().startswith("--"):
            continue
        opening_comments = line.count("/-")
        closing_comments = line.count("-/")
        if opening_comments > closing_comments:
            comment_depth += opening_comments - closing_comments
            continue
        match = PUBLIC_DECLARATION.match(line)
        if match is None:
            continue
        previous = index - 1
        while previous >= 0 and (
            not lines[previous].strip()
            or lines[previous].lstrip().startswith("@[")
        ):
            previous -= 1
        if previous < 0 or not lines[previous].rstrip().endswith("-/"):
            fail(
                f"{source.relative_to(ROOT)}:{index + 1} public declaration "
                f"{match.group(2)} has no immediately preceding docstring"
            )
        opening = previous
        while opening >= 0 and "/-" not in lines[opening]:
            opening -= 1
        if opening < 0 or not lines[opening].lstrip().startswith("/--"):
            fail(
                f"{source.relative_to(ROOT)}:{index + 1} public declaration "
                f"{match.group(2)} has a non-doc comment"
            )


def axiom_list(payload: str, declaration: str) -> tuple[str, ...]:
    names = tuple(part.strip() for part in payload.split(","))
    if len(names) != len(set(names)) or set(names) - {"propext", "Classical.choice", "Quot.sound"}:
        fail(f"unapproved or repeated axiom in {declaration}: {names}")
    return names


def expected_axioms() -> dict[str, tuple[str, ...]]:
    result: dict[str, tuple[str, ...]] = {}
    for line_number, raw in enumerate(EXPECTED_AXIOMS.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            fail(f"expected_axioms.txt:{line_number} has no colon")
        declaration, payload = (part.strip() for part in line.split(":", 1))
        if declaration in result:
            fail(f"duplicate expected-axiom row for {declaration}")
        result[declaration] = () if payload == "none" else axiom_list(payload, declaration)
    return result


def checked_types(types: dict[str, str]) -> dict[str, str]:
    """Refuse omitted terms and unfinished continuations before comparison or refresh."""
    for name, text in types.items():
        if not text.strip() or "⋯" in text or text.rstrip().endswith(";"):
            fail(f"incomplete elaborated type for {name}")
    return types


def observed_types(path: Path, namespace: str) -> dict[str, str]:
    """Read wrapped #check output from either the build log or Lean stdout."""
    text = re.sub(r"(?m)^info: [^\n]*?AxiomAudit\.lean:\d+:\d+: ", "",
                  path.read_text(encoding="utf-8"))
    lines: dict[str, list[str]] = {}
    active = None
    prefix = re.compile(r"^@?(" + re.escape(namespace) + r"\.[\w.]+)\s*:\s*(.*)$")
    for line in text.splitlines():
        match = prefix.match(line)
        if match:
            active, first = match.groups()
            if active in lines:
                fail(f"repeated elaborated type for {active}")
            lines[active] = [first]
        elif active and line.startswith(" "):
            lines[active].append(line)
        else:
            active = None
    return checked_types({name: " ".join(" ".join(parts).split())
                          for name, parts in lines.items()})


def expected_types() -> dict[str, str]:
    def unique(pairs):
        values = dict(pairs)
        if len(values) != len(pairs):
            fail("duplicate entry in elaborated type inventory")
        return values

    types = json.loads(EXPECTED_TYPES.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(types, dict) or not all(
        isinstance(value, str) and value.strip() for value in types.values()
    ):
        fail("invalid elaborated type inventory")
    return checked_types(types)


def observed_axioms(path: Path) -> dict[str, tuple[str, ...]]:
    text = path.read_text(encoding="utf-8")
    if re.search(r"(?im)^(?:.*?:\s*)?(?:error|fatal error|panic):", text):
        fail("error diagnostic in audit output")
    result: dict[str, tuple[str, ...]] = {}
    pattern = re.compile(
        r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",
        re.DOTALL,
    )
    for match in pattern.finditer(text):
        declaration = match.group(1)
        payload = match.group(3)
        axioms = () if payload is None else axiom_list(payload, declaration)
        if declaration in result:
            fail(f"axiom log repeats {declaration}")
        result[declaration] = axioms
    return result


# The manuscript has detached proofs and no formal annotations. Select prose
# inside each named proof by unique boundaries, never by mutable line offsets.
PASSAGES = {
    "thm:cofinite": (r"\emph{The two classes.}", "Simplicity now gives all translations."),
    "thm:division-degree": (r"Write \(T=T_{u,\ell}\)", "contradicting the divisibility just proved."),
    "thm:cofinite/saturation": ("There are no residual invariants on the remaining fibres", "relation."),
    "thm:cofinite/inertia": (r"On the \(d=\ell^6\) affine points",
                              r"power is the identity even when \(\ell=7\)."),
    "thm:central-proportion": (r"\emph{A positive proportion.}",
                               r"Each carries a nonzero rational Selmer class at 29."),
}
INPUTS = {"thm:cofinite": ["lem:content"], "thm:division-degree": ["thm:cofinite"],
          "thm:cofinite/saturation": [], "thm:cofinite/inertia": ["lem:four-inertia"],
          "thm:central-proportion": ["thm:z-cofinite", "prop:root-number", "prop:zline-fricke"]}


def passage_key(row: dict) -> str:
    """The original two passages use their TeX labels as selectors."""
    return row.get("passage_key", row["manuscript_label"])


def check_selectors(rows: list[dict]) -> None:
    if [(passage_key(r), r["manuscript_label"]) for r in rows] != [
            (key, key.partition("/")[0]) for key in PASSAGES]:
        fail("expected each passage selector once, in order, with its manuscript label")


def unique_match(text: str, pattern: str, what: str) -> re.Match:
    matches = list(re.finditer(pattern, text, re.S))
    if len(matches) != 1:
        fail(f"expected one {what}, found {len(matches)}")
    return matches[0]


def passage(key: str) -> tuple[str, str, int, int, str]:
    """Return statement, proof passage, line numbers and preceding proof context."""
    label = key.partition("/")[0]
    raw = MANUSCRIPT.read_text(encoding="utf-8")
    text = re.sub(r"(?m)(?<!\\)%.*$", "", raw)
    stmt = unique_match(text, re.escape(r"\begin{theorem}\label{" + label + "}") +
                        r"(.*?)\\end\{theorem\}", f"theorem {label}")
    proof = unique_match(text, re.escape(r"\begin{proof}[Proof of Theorem~\ref{" + label + "}]") +
                         r"(.*?)\\end\{proof\}", f"proof of {label}")
    part = proof[1]
    start, end = PASSAGES[key]
    if part.count(start) != 1 or part.count(end) != 1 or part.index(start) >= part.index(end):
        fail(f"missing or ambiguous passage in {key}")
    at = part.index(start)
    return (stmt[1], part[at:part.index(end) + len(end)],
            text.count("\n", 0, stmt.start()) + 1, text.count("\n", 0, proof.start(1) + at) + 1,
            part[:at])


def digests(row: dict, signatures: dict[str, str]) -> dict[str, str]:
    def digest(text: str) -> str:
        return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()

    statement, proof, _, _, context = passage(passage_key(row))
    return {"statement_digest": digest(statement), "passage_digest": digest(proof),
            "context_digest": digest(context),
            "terminal_digest": terminal_digest(row["declarations"], signatures, NAMESPACE)}


def check_rows(manifest: dict, signatures: dict[str, str]) -> None:
    rows = manifest["claims"]
    check_selectors(rows)
    # Register the shared restriction step once. Keep the one-copy
    # translation theorem separate from the joint image, degree and exact lattice arguments.
    for row in rows:
        key = passage_key(row)
        if row["coverage"] != "fragment":
            fail(f"{key} covers only a proof fragment")
        if row.get("uses") != INPUTS[key]:
            fail(f"wrong proof dependencies for {key}")
        for field in ("objects", "hypotheses", "conclusion", "lean_conclusion", "proof_route", "cautions"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                fail(f"missing {field} for {key}")
        names = row.get("declarations", [])
        prefixes = (("Translations.",) if key == "thm:cofinite" else
                    ("GlobalClasses.", "KernelTest.", "Saturation.") if key == "thm:cofinite/saturation" else
                    ("QuinticInertia.", "AffineInertia.", "FourInertia.") if key == "thm:cofinite/inertia" else
                    ("FrickeCount.", "FrickeRatio.", "FrickeSign.", "FrickeBox.",
                     "FrickeSample.", "CentralProportion.") if key == "thm:central-proportion" else
                    ("Restriction.", "Separation.", "Joint.", "IntegralImage.", "Lift.",
                     "RelativeIndex.", "PowerQuotient.", "Denominators.", "Division.", "Degree.",
                     "IndexExample.", "Stabilizer.", "ContinuousDivision.", "Realization.", "Sharp.",
                     "Multiplier.", "Combination.", "Witness.", "ExactLattice.",
                     "ElementaryDivisors.", "AdaptedBasis.", "BasisTransport.", "Transport.",
                     "Plane.", "PlaneClasses.", "FieldRestriction.", "Overlattice.",
                     "MinusPower.", "TateImage.", "FifthAction.", "TateLift.",
                     "ProductDifference.", "FullChain.", "ChainAction.", "Quintic.",
                     "QuinticAction.", "QuinticDegree."))
        expected = {NAMESPACE + "." + n for n in signatures if n.startswith(prefixes)}
        if (not all(any(n.startswith(prefix) for n in signatures) for prefix in prefixes)
                or set(names) != expected or len(names) != len(expected)):
            fail(f"terminal assignment mismatch for {key}")
        for field, value in digests(row, signatures).items():
            if row.get(field) != value:
                fail(f"{field} changed for {key} — review the correspondence")
    text = re.sub(r"(?m)(?<!\\)%.*$", "", MANUSCRIPT.read_text(encoding="utf-8"))
    unique_match(text, re.escape(r"\begin{lemma}\label{lem:content}"), "lem:content")
    if r"\ref{lem:content}" not in passage("thm:cofinite")[1]:
        fail("missing content dependency")
    unique_match(text, re.escape(r"\begin{lemma}\label{lem:four-inertia}"), "lem:four-inertia")
    if r"\ref{lem:four-inertia}" not in passage("thm:cofinite/inertia")[4]:
        fail("missing inertia dependency")
    _, central, _, _, preceding = passage("thm:central-proportion")
    for label in INPUTS["thm:central-proportion"]:
        if r"\ref{" + label + "}" not in preceding + central:
            fail(f"missing central dependency {label}")
    if dependency_graph.emit(manifest) != GRAPH.read_text(encoding="utf-8"):
        fail("stale dependency graph")
    for path in (LEAN_README, VERIFICATION_README):
        if "Of 5 selected proof passages, 5 are fragments." not in " ".join(path.read_text().split()):
            fail(f"missing coverage snapshot in {path.relative_to(ROOT)}")



def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--source-only", action="store_true")
    mode.add_argument("--axiom-log", type=Path)
    args = parser.parse_args(argv)

    manifest = json.loads(CLAIMS.read_text(encoding="utf-8"))
    if manifest.get("schema") != "sym5-fano-family-lean-claims-v1":
        fail("unexpected claims schema")
    interface_sources = reviewer_sources(manifest)

    sources = sorted(SOURCE_ROOT.rglob("*.lean"))
    if not sources:
        fail("no Lean sources found")
    namespace = NAMESPACE
    for source in sources:
        text = source.read_text(encoding="utf-8")
        for label, pattern in FORBIDDEN.items():
            if pattern.search(text):
                fail(f"{source.relative_to(ROOT)} contains forbidden {label}")
        check_public_docstrings(source, text)

    signatures = terminal_signatures(interface_sources)
    terminals = {f"{namespace}.{name}" for name in signatures}
    if manifest.get("axiom_audit_module") != "TavisRudd.Papers.Sym5FanoFamily.Verification.AxiomAudit":
        fail("unexpected axiom audit module")
    if manifest.get("reviewer_module") != "TavisRudd.Papers.Sym5FanoFamily.PaperInterface":
        fail("unexpected interface module")
    if manifest.get("terminal_namespace") != namespace:
        fail("unexpected terminal namespace")
    extras = set(sources) - set(interface_sources) - {AXIOM_AUDIT, SOURCE_ROOT / "PaperInterface.lean"}
    if extras:
        fail(f"unregistered Lean modules: {sorted(extras)}")
    raw_audit = AXIOM_AUDIT.read_text(encoding="utf-8")
    audit_text = re.sub(r"/-!.*?-/", "", raw_audit, flags=re.DOTALL)
    audited = set(re.findall(r"(?m)^#print axioms\s+(\S+)\s*$", audit_text))
    if len(audited) != len(re.findall(r"(?m)^#print axioms\s+", audit_text)):
        fail("repeated axiom query")
    if audit_text.splitlines()[:1] != ["import TavisRudd.Papers.Sym5FanoFamily.PaperInterface"]:
        fail("axiom audit does not import the reviewer interface")
    queries = audit_text.splitlines()[1:]
    # The nested degree statement is otherwise printed with omitted terms.
    option = "set_option pp.deepTerms true"
    if option in queries:
        position = queries.index(option)
        if any(line.startswith("#check") for line in queries[:position]):
            fail("pp.deepTerms must precede all type queries")
        queries.pop(position)
    if any(line.strip() and not re.fullmatch(r"(?:#print axioms |#check @)[\w.]+", line) for line in queries):
        fail("unexpected command or terminal mismatch in axiom audit")
    typed = re.findall(r"(?m)^#check @([\w.]+)$", audit_text)
    if set(typed) != terminals or len(typed) != len(terminals):
        fail("type audit terminal mismatch")
    if audited != terminals:
        fail(
            "axiom audit terminal mismatch: "
            f"missing={sorted(terminals - audited)} extra={sorted(audited - terminals)}"
        )
    expected = expected_axioms()
    if set(expected) != terminals:
        fail(
            "expected-axiom terminal mismatch: "
            f"missing={sorted(terminals - set(expected))} extra={sorted(set(expected) - terminals)}"
        )
    if args.axiom_log is not None:
        observed = observed_axioms(args.axiom_log)
        if observed != expected:
            fail(
                "axiom output mismatch: "
                f"expected={expected} observed={observed}"
            )
        printed = observed_types(args.axiom_log, namespace)
        reference = expected_types()
        if printed != reference:
            changed = sorted(name for name in printed.keys() | reference.keys()
                             if printed.get(name) != reference.get(name))
            fail(f"elaborated type mismatch for {changed[:5]}")
    check_rows(manifest, signatures)
    mode = "axiom-log" if args.axiom_log is not None else "source-only"
    print(f"PASS mode={mode} terminals={len(terminals)} selected_passages=5 fragments=5")


if __name__ == "__main__":
    main()
