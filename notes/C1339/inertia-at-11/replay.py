#!/usr/bin/env python3
"""Compile the native rank driver and replay all deterministic checks."""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DEFAULT_LIB = Path(
    "/home/tavis/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
)
DEFAULT_HADAMARD = Path(
    "/home/tavis/.cache/ergodis/target/ergodis-private/debug/hadamard"
)


def run(command):
    return subprocess.run(command, text=True, check=True, capture_output=True).stdout


def verify(name, output):
    expected = (HERE / name).read_text()
    if output != expected:
        raise SystemExit(f"{name}: output differs")
    print(f"{name}: identical")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--native-lib", type=Path, default=DEFAULT_LIB)
    parser.add_argument("--hadamard", type=Path, default=DEFAULT_HADAMARD)
    args = parser.parse_args()
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    run(["sha256sum", "-c", str(HERE / "SHA256SUMS")])
    with tempfile.TemporaryDirectory(prefix="inertia-replay-") as directory:
        binary = str(Path(directory) / "native")
        library = args.native_lib.resolve()
        subprocess.run(
            [
                "rustc",
                "--edition=2024",
                "-C",
                "panic=abort",
                "-L",
                f"dependency={library.parent}",
                "--extern",
                f"ergodis={library}",
                str(HERE / "native.rs"),
                "-o",
                binary,
            ],
            check=True,
        )
        verify(
            "native-output.txt", run(["python3", str(HERE / "native_check.py"), binary])
        )
        verify(
            "evolve-output.json",
            run(["python3", str(HERE / "evolve.py"), str(args.hadamard)]),
        )
        verify("output.txt", run(["python3", str(HERE / "check.py")]))
    print("checksums: OK")


if __name__ == "__main__":
    main()
