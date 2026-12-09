"""Check the statement map, import and evidence registries, ledes, disclosures and vocabulary.

Run with --update-map to rewrite claim-map.json after a reviewed change.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
STEM = "sym5_griffiths_all_depth"
FORBIDDEN = re.compile(r"\bC1\d{3}\b|reviewer|referee|red[ -]team|forecast|registered|"
                       r"fixed before|\bdraft\b|packet 0", re.I)
TEXT_SUFFIXES = {".tex", ".md", ".py", ".sh", ".json", ".txt", ".c", ".rs"}


def flat(text):
    return " ".join(text.split())


def checked(ok, problem):
    if not ok:
        raise ValueError(problem)


def read_json(name):
    return json.loads((ROOT / name).read_text())


def statements(text):
    result = {}
    for kind, body in re.findall(
            r"\\begin\{(theorem|proposition|lemma|corollary)\}(.*?)\\end\{\1\}", text, re.S):
        label = re.findall(r"\\label\{([^}]+)\}", body)[0]
        checked(label not in result, label)
        annotations = dict(re.findall(r"\\(uses|imports|coverage|evidence)\{([^}]+)\}", body))
        checked(annotations.get("coverage") == "absent", label + " coverage")
        content = re.sub(r"\\(?:uses|imports|coverage|evidence)\{[^}]*\}", "", body)
        result[label] = {
            "kind": kind, "coverage": annotations["coverage"], "declarations": [],
            **{key: annotations[key].split(",") if key in annotations else []
               for key in ("uses", "imports", "evidence")},
            "statement_sha256": sha256(flat(content).encode()).hexdigest()}
    return result


def lede(text):
    for old, new in [(r"\overline{\mathbf{Q}}", r"\Qbar"), (r"\overline{\mathbf Q}", r"\Qbar"),
                     (r"\mathbf{Q}", r"\Q"), (r"\mathbf Q", r"\Q"), (r"\mathbf{Z}", r"\Z"),
                     (r"\mathbf Z", r"\Z"), (r"\mathrm{Sym}", r"\Sym"),
                     (r"\operatorname{Sym}", r"\Sym"), (r"H^1_f", r"\Hf"),
                     ("–", "--"), ("—", "---"),
                     ("ℚ", r"\Q"), ("ℤ", r"\Z"), (r"\(", "$"), (r"\)", "$"),
                     ("$`", "$"), ("`$", "$"), ("**", ""), ("$", "")]:
        text = text.replace(old, new)
    return flat(text)


def main():
    paper = (ROOT / (STEM + ".tex")).read_text()
    labels = re.findall(r"\\label\{([^}]+)\}", paper)
    checked(len(labels) == len(set(labels)), "duplicate labels")
    claims = statements(paper)
    if sys.argv[1:] == ["--update-map"]:
        (ROOT / "claim-map.json").write_text(json.dumps(claims, indent=2, sort_keys=True) + "\n")
    checked(claims == read_json("claim-map.json"), "statement map differs")
    imports = read_json("imported-sources.json")
    evidence = read_json("evidence.json")
    for name, registry in [("uses", claims), ("imports", imports), ("evidence", evidence)]:
        used = {tag for entry in claims.values() for tag in entry[name]}
        checked(used <= set(registry), "unresolved " + name + ": " + str(sorted(used - set(registry))))
        if name != "uses":
            checked(used == set(registry), "unused " + name + ": " + str(sorted(set(registry) - used)))
    for key, record in imports.items():
        checked(re.search(r"\\bibitem\{" + re.escape(record["citation"]) + r"\}", paper),
                "bibliography: " + key)
        checked(record["pinpoint"] and record["used"] and record["conventions"], "import: " + key)
        for convention in record["conventions"]:
            checked(all(convention[k] for k in ("aspect", "requirement", "matched")),
                    "convention: " + key)
    for key, record in evidence.items():
        checked((ROOT / record["checksum_manifest"]).is_file() and record["commands"] and
                all(c.startswith("bash replay.sh") for c in record["commands"]),
                "evidence: " + key)
    readme = (ROOT / "README.md").read_text()
    opener = next(par for par in readme.split("\n\n") if par.startswith("**"))
    abstract = paper.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    checked(lede(abstract).startswith(lede(opener)), "abstract/README ledes differ")
    disclosure = paper.split(r"\section*{AI assistance disclosure}")[1].split(r"\begin{thebibliography}")[0]
    readme_disclosure = readme.split("## AI assistance")[1].split("\n## ")[0]
    checked(flat(disclosure) == flat(readme_disclosure), "AI disclosure")
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and (path.suffix in TEXT_SUFFIXES or path.name in ("Makefile", "SHA256SUMS")):
            text = path.read_text(errors="replace")
            for number, line in enumerate(text.splitlines(), 1):
                if path.name == "check-claims.py" and "FORBIDDEN" in line:
                    continue
                checked(not FORBIDDEN.search(line) or path.name == "check-claims.py",
                        "process vocabulary: " + str(path.relative_to(ROOT)) + ":" + str(number))
    print(f"Verified {len(claims)} mathematical statements, {len(imports)} imports, "
          f"{len(evidence)} evidence entries, matching ledes and disclosures, clean vocabulary.")


if __name__ == "__main__":
    main()
