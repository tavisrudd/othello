"""Check the statement map, import and evidence registries, and parallel ledes.

Run with --update-map to rewrite claim-map.json after a reviewed change.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STEM = "sym5_griffiths_density"


def flat(text):
    return " ".join(text.split())


def checked(ok, problem):
    if not ok:
        raise ValueError(problem)


def read_json(name):
    return json.loads((HERE / name).read_text())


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
    for old, new in [(r"\overline{\mathbf Q}", r"\overline\Q"), (r"\operatorname{Griff}", r"\Griff"),
                     (r"\mathrm{Griff}", r"\Griff"), (r"_{\mathbf Q}", r"_\Q"),
                     (r"\mathbf Q", r"\Q"), (r"\mathbf C", r"\C"), (r"\mathbf F", r"\F"),
                     (r"\overline{\mathbb Q}", r"\overline\Q"), ("ℚ", r"\Q"), ("ℂ", r"\C"),
                     ("⁵", "^5"), (r"\(", "$"), (r"\)", "$"), ("$`", "$"), ("`$", "$"), ("**", ""),
                     ("$", "")]:
        text = text.replace(old, new)
    return flat(text)


def main():
    paper = (ROOT / (STEM + ".tex")).read_text()
    sections = re.findall(r"\\input\{([^}]+)\}", paper)
    source = "\n".join([paper] + [(ROOT / (name + ".tex")).read_text() for name in sections])
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    checked(len(labels) == len(set(labels)), "duplicate labels")
    claims = statements(source)
    if sys.argv[1:] == ["--update-map"]:
        (HERE / "claim-map.json").write_text(json.dumps(claims, indent=2, sort_keys=True) + "\n")
    checked(claims == read_json("claim-map.json"), "statement map differs")
    imports = read_json("imported-sources.json")
    evidence = read_json("evidence.json")
    for name, registry in [("uses", claims), ("imports", imports), ("evidence", evidence)]:
        used = {tag for entry in claims.values() for tag in entry[name]}
        checked(used <= set(registry), "unresolved " + name + ": " + str(sorted(used - set(registry))))
        if name != "uses":
            checked(used == set(registry), "unused " + name + ": " + str(sorted(set(registry) - used)))
    bib = (ROOT / "refs.bib").read_text()
    for key, record in imports.items():
        checked(re.search(r"@\w+\{" + record["citation"] + ",", bib), "bibliography: " + key)
        checked(record["pinpoint"] and record["used"] and record["conventions"], "import: " + key)
        for convention in record["conventions"]:
            checked(all(convention[k] for k in ("aspect", "requirement", "matched")), "convention: " + key)
    for key, record in evidence.items():
        checked((ROOT / record["checksum_manifest"]).is_file() and record["commands"] and
                all(c.startswith("bash verification/replay.sh") for c in record["commands"]),
                "evidence: " + key)
    sizes = dict(re.findall(r"^\| [`]([^`]+)[`] \| ([0-9]+) \|$",
                            (HERE / "README.md").read_text(), re.M))
    inventory = set()
    for directory, prefix in [("arithmetic", ""), ("fixed-lines-23", "fixed-lines-23/"),
                              ("cross-check-23", "cross-check-23/"), ("detector-23", "detector-23/"),
                              ("conjugate-47", "conjugate-47/"), ("conjugate-53", "conjugate-53/"),
                              ("value-table", "value-table/"), ("propagation-47", "propagation-47/")]:
        manifest = (HERE / directory / "SHA256SUMS").read_text().splitlines()
        inventory |= {prefix + line.split("  ")[1] for line in manifest}
    checked(set(sizes) == inventory, "artifact inventory")
    for filename, length in sizes.items():
        path = HERE / filename if "/" in filename else HERE / "arithmetic" / filename
        checked(path.stat().st_size == int(length), "artifact size: " + filename)
    readme = (ROOT / "README.md").read_text()
    opener = next(par for par in readme.split("\n\n") if par.startswith("**"))
    abstract = paper.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    checked(lede(abstract).startswith(lede(opener)), "abstract/README ledes differ")
    disclosure = paper.split(r"\section*{AI assistance disclosure}")[1].split(r"\bibliographystyle")[0]
    readme_disclosure = readme.split("## AI assistance")[1].split("\n## ")[0]
    checked(flat(disclosure) == flat(readme_disclosure), "AI disclosure")
    print(f"Verified {len(claims)} mathematical statements, {len(imports)} imports, "
          f"{len(evidence)} evidence entries, matching ledes and disclosures.")


if __name__ == "__main__":
    main()
