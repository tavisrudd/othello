"""Portable finite, endpoint, period and derivative-certificate checks."""

from pathlib import Path
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def run(directory, script, *arguments, expected=None):
    output = subprocess.check_output(
        [sys.executable, "-B", script, *map(str, arguments)],
        cwd=HERE / directory,
        timeout=180,
    )
    if expected is not None:
        assert output == (HERE / directory / expected).read_bytes(), script
    return output


def native(directory, source, transcript, evolve_script, evolve_output, scratch):
    library = Path(os.environ["ERGODIS_RLIB"]).resolve()
    runner = Path(os.environ["EVOLVE_RUNNER"]).resolve()
    binary = scratch / (directory.replace("/", "-") + "-native")
    subprocess.run(
        [
            "rustc",
            "--edition=2024",
            "-O",
            "-C",
            "overflow-checks=on",
            source,
            "--extern",
            "ergodis=" + str(library),
            "-L",
            "dependency=" + str(library.parent),
            "-o",
            str(binary),
        ],
        cwd=HERE / directory,
        check=True,
        timeout=120,
    )
    actual = subprocess.check_output([str(binary)], timeout=120)
    assert actual == (HERE / directory / transcript).read_bytes()
    data = scratch / (directory.replace("/", "-") + ".txt")
    data.write_bytes(actual)
    run(
        directory,
        evolve_script,
        data,
        runner,
        scratch / (binary.name + "-evolve"),
        expected=evolve_output,
    )


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    assert mode in ["--check", "--native"]
    with tempfile.TemporaryDirectory(prefix=".replay-", dir=HERE) as temporary:
        scratch = Path(temporary)
        if mode == "--native":
            native(
                "finite",
                "probes.rs",
                "probes.txt",
                "probes-evolve.py",
                "probes-evolve.json",
                scratch,
            )
            native(
                "finite/good-primes",
                "native.rs",
                "native.txt",
                "evolve.py",
                "evolve.json",
                scratch,
            )
            native(
                "periods",
                "native.rs",
                "native.txt",
                "evolve.py",
                "evolve.json",
                scratch,
            )
        run("derivative", "check.py")
        for directory in ["routing", "diagonal", "exceptional", "multiplicative"]:
            run("finite/" + directory, "check.py")
        run("finite/good-primes", "check.py", expected="certificate.json")
        run("finite", "matrix.py", expected="matrix.json")
        corners = subprocess.check_output(
            [sys.executable, "-B", str(HERE.parent / "diagonal-nodes/check.py")],
            timeout=120,
        )
        source = scratch / "corners-source.json"
        source.write_bytes(corners)
        run(
            "finite/multiplicative", "corners-check.py", source, expected="corners.json"
        )
        run("real", "transport-run.py", "check")
        run("periods", "check.py", expected="check.txt")
        run(
            "periods",
            "invariants.py",
            HERE.parent / "arithmetic/tate-minors.py",
            expected="invariants.txt",
        )
        run("periods", "comparison.py", expected="comparison.json")
    print(
        "PASS: finite matrix, retained real endpoints, derivative certificate, periods and bounded rational search."
    )


if __name__ == "__main__":
    main()
