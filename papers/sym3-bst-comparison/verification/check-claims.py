"""Check statement/evidence links and the published interval deduction."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
Q = Fraction


PROCESS_WORDS = ("regist", "prospective", "fixed before", "provisional", "draft", "forecast", "frozen")

def require(ok, message):
    if not ok:
        raise ValueError(message)


def flat(value):
    return " ".join(value.split())


def load(name):
    return json.loads((HERE / name).read_text())


def statements(tex):
    for env, statement in re.findall(r"\\begin\{(theorem|proposition)\}(.*?)\\end\{\1\}", tex, re.S):
        label, = re.findall(r"\\label\{([^}]+)\}", statement)
        attrs = dict(re.findall(r"\\(coverage|imports|evidence|uses)\{([^}]+)\}", statement))
        body = re.sub(r"\\(?:coverage|imports|evidence|uses)\{[^}]+\}", "", statement)
        yield label, attrs, sha256(flat(body).encode()).hexdigest()


def check():
    tex = (ROOT / "sym3-bst-comparison.tex").read_text()
    readme = (ROOT / "README.md").read_text()
    bibliography = (ROOT / "refs.bib").read_text()
    claims = load("claim-map.json")
    evidence = load("evidence.json")
    sources = load("imported-sources.json")
    entries = list(statements(tex))
    require({label for label, _, _ in entries} == set(claims) and len(entries) == len(claims), "statement labels")
    for label, attrs, digest in entries:
        row = claims[label]
        require(row["statement_sha256"] == digest, f"re-examine statement {label}")
        require(attrs["coverage"] == row["coverage"] == "absent" and not row["declarations"], "formal coverage")
        for key, registry in (("imports", sources), ("evidence", evidence), ("uses", claims)):
            ids = attrs[key].split(",") if key in attrs else []
            require(ids == row[key] and set(ids) <= set(registry), f"{label} {key}")
    for source in sources.values():
        key = re.escape(source["citation"])
        require(re.search(r"@\w+\s*\{"+key+r",", bibliography), "missing bibliography entry "+key)
        require(source["pinpoint"] and source["used"] and source["conventions"], key+" import scope")
        for convention in source["conventions"]:
            require(all(convention.get(k) for k in ("aspect","requirement","matched")),key+" convention")
    for item in evidence.values():
        require((ROOT / item["checksum_manifest"]).is_file() and item["commands"], "missing evidence")
    for line in (HERE / "height-inputs.sha256").read_text().splitlines():
        digest, name = line.split(None, 1)
        require(sha256((ROOT / name).read_bytes()).hexdigest() == digest, "height supplement or upstream manifest changed")

    # Recompute the quotient from the manuscript's decimal bounds alone.
    # All divisions are monotone since R, Omega and both L'' endpoints are positive.
    llo, lhi = "4.54545660104938243", "4.54545660104967553"
    qlo, qhi = "1.5650040064102056", "1.5650040064103066"
    rc = "28850.69503841322385966038480655407716724"
    omega_lo = "50.33566216074022234078618286433780697784"
    omega_hi = "50.33566216074022234078618286433780697785"
    require(all(x in tex for x in (rc, omega_lo + r"<10^{-38}")), "period or regulator endpoints")
    require(all(x in s for x in (llo,lhi,qlo,qhi) for s in (tex,readme)), "derivative or quotient endpoints")
    rad = Q("2.9e-34")
    require(r"<2.9\times10^{-34}" in tex, "regulator radius")
    lower = Q(llo)/(2*(Q(rc)+rad)*Q(omega_hi))
    upper = Q(lhi)/(2*(Q(rc)-rad)*Q(omega_lo))
    qstar = Q(1,638976)
    low, high = Q(qlo)/10**6, Q(qhi)/10**6
    require(low <= lower <= qstar <= upper <= high, "published rational containment")
    require(high-low < Q(1,10**16), "candidate separation")
    # Any other n/d in the interval has 1/(638976 d) <= high - low.
    require(1/(638976*(high-low)) > 15*10**12 and high-low < Q("1.011e-19"), "denominator bound")
    require(all(r"1.5\times10^{13}" in x for x in (tex, readme)), "denominator bound statement")
    require(max(1-low/qstar,high/qstar-1) < Q("3.3e-14"), "certified relative error")
    native = (HERE / "data/lvalue/ergodis-check.out").read_text()
    require(f"L=[{llo}e0,{lhi}e0]" in native, "native enclosure")
    table = load("cusps/comparison.json")
    require(low <= Q(table["q_lower_dyadic"]) <= qstar <= Q(table["q_upper_dyadic"]) <= high, "full precision division")
    require(table["match"] == str(qstar), "unique bounded match")
    # cusps/portable.py checks that the printed period and regulator bounds contain
    # its independent rational enclosures.
    # Numerical PARI agreement, recomputed from the printed forty-digit value and bounds.
    pari = "4.545456601049529834269077181221457106880"
    pari_out = (HERE / "data/lvalue/lvalue.out").read_text()
    require(f"L''(2) = {pari}" in pari_out and pari in tex and pari in readme, "PARI digits")
    plo = Q(pari)/(2*(Q(rc)+rad)*Q(omega_hi))
    phi = Q(pari)/(2*(Q(rc)-rad)*Q(omega_lo))
    gap = max(qstar-plo, phi-qstar)
    require(gap < Q("2.3e-44") and gap/qstar < Q("1.5e-38"), "PARI agreement bound")
    require(r"\(2.3\times10^{-44}\)" in tex and "$2.3\\times10^{-44}$" in readme, "PARI agreement statement")
    # Square-class criterion with the Dummigan-Watkins exponent v_13(c_13) = -1:
    # 13q has no prime factor at least 5.
    rest = 13*qstar
    for prime in (2, 3):
        while rest.denominator % prime == 0:
            rest *= prime
        while rest.numerator % prime == 0:
            rest /= prime
    require(rest == 1, "square-class criterion")
    domain = (HERE / "cusps/candidates.org").read_bytes()
    require(sha256(domain).hexdigest() == "e6898bfa2b860a6b42d329e1de7992c48eebc8853d4940e6a88c5b829eb6653b", "candidate-domain record changed")
    body = flat(tex.split(r"\section*{AI assistance disclosure}",1)[0])
    front = flat(readme.split("## AI assistance",1)[0])
    for surface in (body, front):
        require("13q" in surface and "Dummigan" in surface and "2^{-16}" not in surface, "square-class criterion")
        require("1/638976" in surface and "thirteen significant digits" in surface and "Exact equality remains open" in surface, "abstract claims")
        for words in PROCESS_WORDS + ("failed",):
            require(words not in surface.lower(), "process narrative: " + words)
    exported = [ROOT / ".zenodo.json", ROOT / "claim-proof-novelty-ledger.md", ROOT / "height-calculation.md"]
    exported += [path for path in sorted(HERE.rglob("*")) if path.name != "check-claims.py"
                 and path.suffix in (".py", ".md", ".org", ".json", ".txt", ".sh", ".rs")]
    for path in exported:
        if not path.is_file():
            continue
        text = path.read_text().lower()
        for words in PROCESS_WORDS:
            require(words not in text, f"process narrative in {path.relative_to(ROOT)}: {words}")
    abstract = tex.split(r"\begin{abstract}",1)[1].split(r"\end{abstract}",1)[0]
    require(flat(abstract).startswith("We prove that, under stated hypotheses")
            and readme.split("**",2)[1].startswith("We prove that, under stated hypotheses")
            and "L(2)=0" in flat(abstract) and "Cremona 39a4" in flat(abstract) and "39a1" not in tex + readme, "opening")
    paper_disclosure = tex.split(r"\section*{AI assistance disclosure}",1)[1].split(r"\bibliographystyle",1)[0]
    readme_disclosure = readme.split("## AI assistance",1)[1].split("## Citation",1)[0]
    require(flat(paper_disclosure) == flat(readme_disclosure) and "assumes responsibility" in paper_disclosure, "AI disclosures")
    print("PASS: height and comparison claims, imports, square-class criterion, interval division and disclosures.")


if __name__ == "__main__":
    check()
