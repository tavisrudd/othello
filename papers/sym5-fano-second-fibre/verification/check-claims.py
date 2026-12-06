"""Tie the manuscript's main theorem, its readme and its evidence to the same endpoints."""
from decimal import Decimal
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


PROCESS_WORDS = ("forecast", "reviewer", "frozen", "draft", "preferred", "decision rule",
                 "regist", "prospective", "fixed before")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def flat(text):
    return " ".join(text.split())


def load(name):
    return json.loads((HERE / name).read_text())


def main():
    tex = (ROOT / "sym5_fano_second_fibre.tex").read_text()
    readme = (ROOT / "README.md").read_text()
    theorem, = re.findall(r"\\begin{theorem}(.*?)\\end{theorem}", tex, re.S)
    label, = re.findall(r"\\label{([^}]+)}", theorem)
    claims = load("claim-map.json")
    require(set(claims) == {label}, "claim-map label")
    claim = claims[label]
    require(claim["coverage"] == "absent" and not claim["declarations"], "formal coverage")
    body = re.sub(r"\\(?:coverage|imports|evidence){[^}]+}", "", theorem)
    require(sha256(flat(body).encode()).hexdigest() == claim["statement_sha256"], "theorem changed")
    for key in ("coverage", "imports", "evidence"):
        identifiers, = re.findall(r"\\" + key + r"{([^}]+)}", theorem)
        expected = [claim[key]] if key == "coverage" else claim[key]
        require(identifiers.split(",") == expected, key)
    evidence = load("evidence.json")[claim["evidence"][0]]
    require((ROOT / evidence["checksum_manifest"]).is_file() and
            evidence["commands"] == ["bash verification/replay.sh"], "missing evidence")
    bibliography = (ROOT / "refs.bib").read_text()
    sources = load("imported-sources.json")
    require(set(sources) == set(claim["imports"]), "import registry")
    for key, source in sources.items():
        require(source["citation"] == key and "@misc{" + key + "," in bibliography
                and source["pinpoint"] and source["used"] and source["conventions"], "citation")
    direct = load("analytic/direct.json")["ordinary_derivatives"]["2"]["native_outward_full_decimal"]
    refined = load("analytic/refined.json")
    qrange = refined["stage_3"]["direct_q"]
    for endpoint in [format(Decimal(x), "f") for x in direct] + qrange:
        require(endpoint in theorem and endpoint in readme, "missing certified endpoint " + endpoint)
    tail = dict(word.split("=") for word in (HERE / "analytic/tail.txt").read_text().split())
    require((tail["cutoff"], tail["order"], tail["t0"]) == ("14600000000", "2", "1")
            and Q(tail["tail_upper"]) < Q("2.242e-5"), "native coefficient-tail record")
    qstar = Q(405, 29**3)
    for bounds, threshold in [(qrange, "1.13e-6"), (refined["results"][-1]["refined_q"], "8.1e-9")]:
        require(max(abs(Q(x) / qstar - 1) for x in bounds) < Q(threshold), "relative error")
    abstract = tex.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
    require(flat(abstract).startswith("We prove from certified enclosures") and
            readme.split("**", 2)[1].startswith("We prove from certified enclosures"), "opening")
    for surface in (flat(abstract), flat(readme)):
        for words in ("405/29", "1.13", "second fibre of the Fano family", "the normalized ratio of the second derivative",
                      "formula allows, with numerator and denominator at most", "lies in the certified interval",
                      "176", "central vanishing remain open"):
            require(words in surface, "abstract/README agreement: " + words)
    criterion = flat(tex.split(r"\section{The arithmetic criterion and the bounded search}", 1)[1]
                     .split(r"\section*{AI assistance disclosure}", 1)[0])
    for words in ("[19.929759128892,19.929759128893]", "[19.933777886906,19.933777886907]",
                  "contains the first and is disjoint from the second",
                  "cutoff \\(10^{10}\\)", "Exactly 31 candidates pass"):
        require(words in criterion, "criterion section: " + words)
    for surface in (flat(tex.split(r"\section*{AI assistance disclosure}", 1)[0]), flat(readme.split("## AI assistance", 1)[0])):
        for words in PROCESS_WORDS:
            require(words not in surface.lower(), "process narrative: " + words)
    for path in sorted(HERE.rglob("*")):
        if path.suffix in (".py", ".md", ".json", ".txt", ".sh") and path.name != "check-claims.py":
            text = path.read_text().lower()
            for words in PROCESS_WORDS:
                require(words not in text, f"process narrative in {path.relative_to(ROOT)}: {words}")
    disclosure = tex.split(r"\section*{AI assistance disclosure}", 1)[1].split(r"\bibliographystyle", 1)[0]
    readme_disclosure = readme.split("## AI assistance", 1)[1].split("## Citation", 1)[0]
    require(flat(disclosure) == flat(readme_disclosure), "AI disclosures differ")
    print("Comparison statement, evidence, two imports, endpoint bounds and disclosures verified.")


if __name__ == "__main__":
    main()
