"""Check statement pins, authored dependencies, bundle integrity and exact arithmetic."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STATEMENT = re.compile(r"\\begin\{(theorem|proposition|lemma|problem)\}(.*?)\\end\{\1\}", re.S)
ANNOTATION = re.compile(r"\\(coverage|lean|uses|evidence|imports|proves)\{([^{}]+)\}")


def statements():
    files = [ROOT / "sym5_fano_heights.tex", *sorted((ROOT / "sections").glob("*.tex"))]
    records = {}
    for path in files:
        for kind, body in STATEMENT.findall(path.read_text()):
            label = re.search(r"\\label\{([^}]+)\}", body)[1]
            assert label not in records, label
            metadata = {key: value.split(",") for key, value in ANNOTATION.findall(body)}
            plain = " ".join(ANNOTATION.sub("", body).split())
            records[label] = (kind, metadata, hashlib.sha256(plain.encode()).hexdigest())
    return records


def graph(records):
    lines = ['digraph dependencies {']
    for label, (_, meta, _) in sorted(records.items()):
        lines.append(f'  "{label}";')
        for field in ["uses", "imports", "evidence"]:
            for target in meta.get(field, []):
                lines.append(f'  "{label}" -> "{target}" [label="{field}"];')
    return "\n".join(lines + ["}", ""])


def main():
    for line in (HERE / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    records = statements()
    claims = json.loads((HERE / "claim-map.json").read_text())
    sources = json.loads((HERE / "imported-sources.json").read_text())
    evidence = json.loads((HERE / "evidence.json").read_text())
    assert records.keys() == claims.keys()
    bibliography = set(re.findall(r"@\w+\{([^,]+),", (ROOT / "refs.bib").read_text()))
    for source in sources.values():
        assert source["citation"] in bibliography and source["pinpoint"] and source["used"]
        assert source["conventions"] and all(all(c[k] for k in ("aspect","requirement","matched")) for c in source["conventions"])
    for item in evidence.values():
        assert item["role"] and item["commands"] and (ROOT / item["checksum_manifest"]).is_file()
    for label, (_, meta, digest) in records.items():
        row = claims[label]
        assert row["statement_sha256"] == digest and row["coverage"] == "absent", label
        assert meta["coverage"] == ["absent"] and not meta.get("lean") and not row["declarations"], label
        assert all(row[k] for k in ("objects","hypotheses","conclusion","cautions")), label
        for key, keys in [("uses", records), ("imports", sources), ("evidence", evidence)]:
            assert all(v in keys for v in meta.get(key, [])), (label, key)
    assert graph(records) == (HERE / "dependency-graph.dot").read_text()
    print(f"Verified {len(records)} pinned statements, import and evidence records, and file hashes", flush=True)
    for program, certificate in (("inertia.py", "inertia.txt"), ("torsion.py", "torsion.json")):
        output = subprocess.check_output([sys.executable, HERE / "local" / program])
        assert output == (HERE / "local" / certificate).read_bytes(), certificate
    print("Verified the local inertia and torsion certificates", flush=True)
    output = subprocess.check_output([sys.executable, HERE / "printed-heights.py"])
    assert output == (HERE / "printed-heights.txt").read_bytes(), "printed-heights.txt"
    print("Verified the determinant ball from the printed height entries", flush=True)
    for script in ("replay.py", "crossing-example.py"):
        subprocess.run([sys.executable, HERE / script], check=True)


if __name__ == "__main__":
    main()
