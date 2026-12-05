"""Replay the Green enclosures and finite recognition test for 176c2."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
CERTIFICATES = ROOT / "certificates"


def verify_integrity():
    sizes = {}
    for line in (ROOT / "FILE-SIZES").read_text().splitlines():
        count, relative = line.split("  ", 1)
        sizes[relative] = int(count)
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, relative = line.split("  ", 1)
        data = (ROOT / relative).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"SHA-256 mismatch for {relative}")
        if relative != "FILE-SIZES" and len(data) != sizes.pop(relative):
            raise ValueError(f"Byte count mismatch for {relative}")
    if sizes:
        raise ValueError(f"Missing hashes for {', '.join(sizes)}")


def run(*args, **options):
    env = {**os.environ, "LC_ALL": "C", "PYTHONDONTWRITEBYTECODE": "1"}
    env.pop("PYTHONOPTIMIZE", None)
    env.update(options.pop("extra_env", {}))
    return subprocess.run(
        args, cwd=ROOT, env=env, check=True, stdout=subprocess.PIPE, **options
    ).stdout


def verify(certificate, output):
    if output != (CERTIFICATES / certificate).read_bytes():
        raise ValueError(f"Fresh output differs from certificates/{certificate}")
    print(f"verified {certificate}", flush=True)


def check(certificate, *args):
    output = run(sys.executable, *args)
    verify(certificate, output)
    return output.decode()


def replay_pari():
    from resource import RLIMIT_AS, setrlimit

    def limit_address_space():
        limit = 3_920_000 * 1024
        setrlimit(RLIMIT_AS, (limit, limit))

    transcripts = []
    rounded = []
    for bits in ("128", "176"):
        transcript = run(
            os.environ.get("GP", "gp"), "-f", "-q", "-s", "352M", "-D",
            "parisizemax=3G", "leading-term.gp", stdin=subprocess.DEVNULL,
            timeout=300, preexec_fn=limit_address_space, extra_env={"SYMP5_BITS": bits},
        )
        if not transcript.endswith(b"ok\n"):
            raise ValueError(f"PARI/GP did not finish at {bits} bits")
        transcripts.append(transcript)
        rounded.append(
            [line for line in transcript.splitlines() if line.startswith(b"precision_check=")]
        )
    if len(rounded[0]) != 1 or rounded[0] != rounded[1]:
        raise ValueError("PARI/GP working precisions disagree at the recorded precision")
    verify("pari.txt", b"".join(transcripts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fast", action="store_true", help="use the stored complex Green balls")
    parser.add_argument("--pari", action="store_true", help="also reproduce the independent PARI comparison")
    args = parser.parse_args()
    verify_integrity()
    if not args.fast:
        check("source-fit.txt", "source_fit.py")
        check("reciprocal.txt", "reciprocal.py")
        check("mixed.txt", "mixed.py")
        check("diagonal.txt", "diagonal.py", "--order", "260")
    check("rigid-cup.json", "rigid_cup.py", "--precision", "90")
    check("intersection-degree.txt", "intersection_degree.py")
    check("cusp-bound.txt", "cusp_bound.py")
    check("separation.txt", "separate.py")
    check("period.txt", "analytic_period.py")
    if args.pari:
        replay_pari()
    print(check("target.txt", "target.py"), end="")


if __name__ == "__main__":
    main()
