"""Replay the finite geometry and optional interpreter checks."""

from pathlib import Path
import hashlib, json, os, subprocess, sys, tempfile

mode = sys.argv[1]
assert mode in ["--native", "--check", "--imports"]
pins = json.loads(Path("route-pins.json").read_text())
for path, digest in pins["paper_sources"].items():
    data = subprocess.check_output(
        ["git", "cat-file", "blob", pins["revision"] + ":" + path]
    )
    assert hashlib.sha256(data).hexdigest() == digest
assert (
    hashlib.sha256(Path("../height-routing/native-env.sh").read_bytes()).hexdigest()
    == pins["validator_sha256"]
)
with tempfile.TemporaryDirectory(prefix=".route-", dir=Path.cwd()) as tmp:
    root = Path(tmp)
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
                "route-native.rs",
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
        output = subprocess.check_output([str(binary)], timeout=30)
        assert output == Path("route-native.txt").read_bytes()
        native = root / "native.txt"
        native.write_bytes(output)
        output = subprocess.check_output(
            [
                "python3",
                "-B",
                "route-evolve.py",
                str(native),
                runner,
                str(root / "evolve"),
            ],
            timeout=45,
        )
        assert output == Path("route-evolve.json").read_bytes()
    if mode == "--imports":
        output = json.loads(
            subprocess.check_output(
                [os.environ["GREEN_PYTHON"], "-B", "route-probe.py"], timeout=30
            )
        )
        assert output == json.loads(Path("route-interpreter.json").read_text())
    output = subprocess.check_output(["python3", "-B", "route-check.py"], timeout=30)
    assert output == Path("route.json").read_bytes()
print(
    "PASS: contour clearance, reciprocal endpoints, chain rules and cup factor."
)
