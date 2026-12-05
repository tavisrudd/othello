"""Pinned extraction and bounded replay; scratch stays in this bundle."""

from pathlib import Path
import hashlib, json, os, re, subprocess, sys, tempfile

mode = sys.argv[1]
assert mode in ["--native", "--check", "--generate"]
pins = json.loads(Path("corners-pins.json").read_text())
with tempfile.TemporaryDirectory(prefix=".corners-", dir=Path.cwd()) as tmp:
    root = Path(tmp)
    source = root / "source"
    source.mkdir()
    for name, digest in pins["sources"].items():
        blob = subprocess.check_output(
            ["git", "cat-file", "blob", pins["revision"] + ":" + pins["prefix"] + name]
        )
        assert hashlib.sha256(blob).hexdigest() == digest
        (source / name).write_bytes(blob)
    assert (source / "marked-incidences.txt").read_bytes() == Path(
        "corners-incidences.txt"
    ).read_bytes()
    for path, digest in pins["math_sources"].items():
        content = subprocess.check_output(
            ["git", "cat-file", "blob", pins["revision"] + ":" + path]
        )
        assert hashlib.sha256(content).hexdigest() == digest
        if path.endswith("finite.tex"):
            text = content.decode().replace("\\,", "")
            table = text.split(r"k&U_k", 1)[1].split(r"\end{array}", 1)[0]
            rows = re.findall(r"^\s*([1-5])&([0-9]+)(?:\\\\)?\s*$", table, re.M)
            assert [(int(k), int(u)) for k, u in rows] == list(
                enumerate([6356992, 14319616, 13910016, 6455296, 1392640], 1)
            )
    if mode == "--native":
        lib = os.environ["ERGODIS_RLIB"]
        runner = os.environ["EVOLVE_RUNNER"]
        binary = root / "native"
        subprocess.run(
            [
                "rustc",
                "--edition=2024",
                "-O",
                "-C",
                "overflow-checks=on",
                "corners.rs",
                "--extern",
                "ergodis=" + lib,
                "-L",
                "dependency=" + str(Path(lib).parent),
                "-o",
                str(binary),
            ],
            check=True,
            timeout=120,
        )
        actual = subprocess.check_output([str(binary)], timeout=30)
        assert actual == Path("corners-native.txt").read_bytes()
        output = root / "native.txt"
        output.write_bytes(actual)
        evolved = subprocess.check_output(
            [
                "python3",
                "-B",
                "corners-evolve.py",
                str(output),
                runner,
                str(root / "evolve"),
            ],
            timeout=45,
        )
        assert evolved == Path("corners-evolve.json").read_bytes()
    data = subprocess.check_output(
        ["python3", "-B", str(source / "check.py")], timeout=120
    )
    inputfile = root / "source.json"
    inputfile.write_bytes(data)
    report = subprocess.check_output(
        ["python3", "-B", "corners-check.py", str(inputfile)], timeout=60
    )
    if mode == "--generate":
        Path("corners.json").write_bytes(report)
    else:
        assert report == Path("corners.json").read_bytes()
print(
    "PASS: 45 corner boxes, 15 labelled F29 lines, wrapping and supplied scalar arithmetic."
)
