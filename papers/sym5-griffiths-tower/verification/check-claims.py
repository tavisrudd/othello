"""Check the statement map, import and arithmetic references, and parallel ledes."""
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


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
        label, = re.findall(r"\\label\{([^}]+)\}", body)
        checked(label not in result, label)
        annotations = dict(re.findall(r"\\(uses|imports|coverage|evidence)\{([^}]+)\}", body))
        checked(annotations["coverage"] == "absent", label + " coverage")
        content = re.sub(r"\\(?:uses|imports|coverage|evidence)\{[^}]*\}", "", body)
        result[label] = {
            "kind": kind, "coverage": annotations["coverage"], "declarations": [],
            **{key: annotations[key].split(",") if key in annotations else []
               for key in ("uses", "imports", "evidence")},
            "statement_sha256": sha256(flat(content).encode()).hexdigest()}
    return result


def lede(text):
    for old, new in [(r"\mathbf Q", r"\Q"), (r"\mathbf C", r"\C"), (r"\mathbf F", r"\F"),
                     (r"\(", "$"), (r"\)", "$"), ("$`", "$"), ("`$", "$"),
                     ("**", "")]:
        text = text.replace(old, new)
    return flat(text)


def main():
    paper = (ROOT / "sym5_griffiths_tower.tex").read_text()
    sections = re.findall(r"\\input\{([^}]+)\}", paper)
    source = "\n".join([paper] + [(ROOT / (name+".tex")).read_text() for name in sections])
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    checked(len(labels) == len(set(labels)), "duplicate labels")
    claims = statements(source)
    checked(claims == read_json("claim-map.json"), "statement map differs")
    imports = read_json("imported-sources.json")
    evidence = read_json("evidence.json")
    for name, registry in [("uses", claims), ("imports", imports), ("evidence", evidence)]:
        used = {tag for entry in claims.values() for tag in entry[name]}
        checked(used <= set(registry), "unresolved " + name)
        if name != "uses":
            checked(used == set(registry), "unused " + name)
    bib = (ROOT / "refs.bib").read_text()
    for record in imports.values():
        checked(re.search(r"@\w+\{" + record["citation"] + ",", bib), "bibliography")
        checked(record["pinpoint"] and record["used"] and record["conventions"], "import")
        for convention in record["conventions"]:
            checked(all(convention[key] for key in ("aspect","requirement","matched")), "convention")
    for record in evidence.values():
        checked((ROOT / record["checksum_manifest"]).is_file() and
                record["commands"] in (["bash verification/replay.sh"],
                                       ["bash verification/replay.sh --detector"]),
                "arithmetic evidence")
    sizes = dict(re.findall(r"^\| [`]([^`]+)[`] \| ([0-9]+) \|$",
                            (HERE / "README.md").read_text(), re.M))
    manifest = (HERE / "arithmetic/SHA256SUMS").read_text().splitlines()
    checked(set(sizes) == {line.split("  ")[1] for line in manifest}, "arithmetic inventory")
    for filename, length in sizes.items():
        checked((HERE / "arithmetic" / filename).stat().st_size == int(length),
                "artifact size: " + filename)
    readme = (ROOT / "README.md").read_text()
    abstract = paper.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    opener = next(part for part in readme.split("\n\n") if part.startswith("**"))
    checked(lede(abstract).startswith(lede(opener)), "abstract/README ledes differ")
    for manifest in ("arithmetic/SHA256SUMS", "detector-23/SHA256SUMS"):
        digest = sha256((HERE / manifest).read_bytes()).hexdigest()
        printed = r"\allowbreak ".join(digest[i:i + 8] for i in range(0, 64, 8))
        checked(printed in paper, "manifest digest not printed: " + manifest)
    disclosure = paper.split(r"\section*{AI assistance disclosure}")[1].split(r"\bibliographystyle")[0]
    readme_disclosure = readme.split("## AI assistance")[1].split("## Citation")[0]
    checked(flat(disclosure) == flat(readme_disclosure), "AI disclosure")
    print(f"Verified {len(claims)} mathematical statements, {len(imports)} imports, "
          f"{len(evidence)} arithmetic entries, matching ledes and disclosures.")


if __name__ == "__main__":
    main()
