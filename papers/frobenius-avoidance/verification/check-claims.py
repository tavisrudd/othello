"""Check the text of the statements, the dependency graph and the reading aids."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DISCLOSURE = "2594f485972d7c4eebae757c2c5579b6384923082a45b76d0cff6f9f58150191"
ENV = r"theorem|proposition|lemma|corollary"
ANNOTATION = r"\\(uses|imports|coverage|evidence)\{([^}]+)\}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def flat(s):
    return " ".join(s.split())


def digest(s):
    return sha256(flat(s).encode()).hexdigest()


def lede(s):
    return flat(s.replace(r"\(", "$").replace(r"\)", "$").replace("**", ""))


def statements(text):
    result = {}
    for kind, body in re.findall(r"\\begin\{(" + ENV + r")\}(.*?)\\end\{\1\}", text, re.S):
        label = re.match(r"\s*\\label\{([^}]+)\}", body).group(1)
        tags = re.findall(ANNOTATION, body)
        annotations = dict(tags)
        require(len(tags) == len(annotations), "repeated annotation at " + label)
        require(annotations.get("coverage") == "absent", label + " coverage")
        require(label not in result, "repeated label " + label)
        result[label] = {
            "kind": kind, "coverage": "absent", "declarations": [],
            **{k: annotations[k].split(",") if k in annotations else []
               for k in ("uses", "imports", "evidence")},
            "statement_sha256": digest(re.sub(ANNOTATION, "", body))}
    require(len(result) == len(re.findall(r"\\begin\{(?:" + ENV + r")\}", text)),
            "unparsed statement")
    return result


def graph(claims):
    lines = ["digraph statements {", "  rankdir=LR;"]
    for label, row in sorted(claims.items()):
        lines.append(f'  "{label}" [shape=box];')
        for other in row["uses"]:
            lines.append(f'  "{label}" -> "{other}" [style=dashed];')
        for source in row["imports"]:
            lines.append(f'  "{label}" -> "{source}" [style=dotted];')
    return "\n".join(lines + ["}", ""])


def validate(claims, source):
    imports = json.loads((HERE / "imported-sources.json").read_text())
    evidence = json.loads((HERE / "evidence.json").read_text())
    require(evidence == {}, "no computations in the proof")
    for name, registry in (("uses", claims), ("imports", imports), ("evidence", evidence)):
        used = {tag for row in claims.values() for tag in row[name]}
        require(used <= set(registry), f"unresolved {name}: {used - set(registry)}")
        if name != "uses":
            require(used == set(registry), f"unused {name}: {set(registry) - used}")
    proved = re.findall(r"\\proves\{([^}]+)\}", source)
    require(proved == ["thm:criterion"] and set(proved) <= set(claims),
            "detached proof target")
    bib = (ROOT / "refs.bib").read_text()
    for key, row in imports.items():
        require(re.search(r"@\w+\{" + re.escape(row["citation"]) + ",", bib), key)
        require(row["pinpoint"] and row["used"] and row["conventions"], key)
        for item in row["conventions"]:
            require(all(item[k] for k in ("aspect", "requirement", "matched")), key)
    for label in claims:
        todo = list(claims[label]["uses"])
        seen = set()
        while todo:
            cur = todo.pop()
            require(cur != label, "circular dependency at " + label)
            if cur not in seen:
                todo.extend(claims[cur]["uses"])
                seen.add(cur)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true",
                        help="record the statement digests and graph after checking the mathematics")
    args = parser.parse_args()
    paper = (ROOT / "frobenius_avoidance.tex").read_text()
    parts = [(ROOT / (name + ".tex")).read_text()
             for name in re.findall(r"\\input\{([^}]+)\}", paper)]
    source = "\n".join([paper] + parts)
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    require(len(labels) == len(set(labels)), "duplicate label")
    claims = statements(source)
    validate(claims, source)
    readme = (ROOT / "README.md").read_text()
    title = flat(paper.split(r"\title{")[1].split("}")[0].replace(r"\\", " "))
    metadata = json.loads((ROOT / ".zenodo.json").read_text())
    require(readme.startswith("# " + title + "\n") and metadata["title"] == title, "title")
    opener = next(par for par in readme.split("\n\n") if par.startswith("**"))
    abstract = paper.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    require(lede(abstract) == lede(opener), "abstract and README differ")
    disclosure = paper.split(r"\section*{AI assistance disclosure}")[1].split(r"\bibliographystyle")[0]
    other = readme.split("## AI assistance")[1].split("## Citation")[0]
    require(digest(disclosure) == digest(other) == DISCLOSURE, "AI disclosure")
    forbidden = r"reviewer|referee|red[ -]team|forecast|registered|fixed before|\bdraft\b"
    require(not re.search(forbidden, source + readme, re.I), "process vocabulary")
    outputs = {"claim-map.json": json.dumps(claims, indent=2, sort_keys=True) + "\n",
               "dependency-graph.dot": graph(claims)}
    for name, content in outputs.items():
        path = HERE / name
        if args.record:
            path.write_text(content)
        require(path.read_text() == content, name + " differs")
    print(f"{len(claims)} statements, dependencies, imports, title, abstract and disclosures agree.")


if __name__ == "__main__":
    main()
