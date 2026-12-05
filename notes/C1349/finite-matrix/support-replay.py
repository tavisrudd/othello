"""Small pinned-source replay; all temporary files stay in the owned directory."""

from pathlib import Path
import hashlib, json, os, subprocess, sys, tempfile

mode = sys.argv[1]
assert mode in ["--native", "--check"]
pins = json.loads(Path("support-pins.json").read_text())
for path, digest in pins["sources"].items():
    content = subprocess.check_output(
        ["git", "cat-file", "blob", pins["revision"] + ":" + path]
    )
    assert hashlib.sha256(content).hexdigest() == digest
assert (
    hashlib.sha256(Path("../height-routing/native-env.sh").read_bytes()).hexdigest()
    == pins["validator_sha256"]
)
with tempfile.TemporaryDirectory(prefix=".support-", dir=Path.cwd()) as tmp:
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
                "support-native.rs",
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
        output = subprocess.check_output([str(binary)], timeout=60)
        assert output == Path("support-native.txt").read_bytes()
        native = root / "native.txt"
        native.write_bytes(output)
        output = subprocess.check_output(
            [
                "python3",
                "-B",
                "support-evolve.py",
                str(native),
                runner,
                str(root / "evolve"),
            ],
            timeout=45,
        )
        assert output == Path("support-evolve.json").read_bytes()
    output = subprocess.check_output(["python3", "-B", "support-check.py"], timeout=120)
    assert output == Path("support.json").read_bytes()
print(
    "PASS: coefficient identities, exact quadratic norms and four homogeneous Jacobian ranks at five."
)
