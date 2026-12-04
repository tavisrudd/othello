"""Check K1 completeness counts with the native Ergodis character census."""

import argparse
import json
import subprocess
from pathlib import Path

ARCHIVE = (
    Path(__file__).resolve().parents[3]
    / "papers" / "sym5-fano-selmer" / "verification" / "marked-sums-k1"
)
CLASSES = (
    (0, 1, 3, 2, 5, 4),
    (0, 2, 4, 1, 5, 3),
    (0, 4, 5, 2, 3, 1),
    (1, 2, 0, 5, 3, 4),
)
MARKINGS = {
    23: {"z": 9, "w": 3},
    97: {"z": 38, "w": 39},
    653: {"z": 51, "w": 231},
}


def elliptic_traces(rpc, p, curves):
    """Return the Frobenius trace for each named short Weierstrass equation."""
    if p <= 3:
        raise ValueError("short Weierstrass traces require p > 3")
    queries = []
    for name, (a4, a6) in curves.items():
        if (4 * a4**3 + 27 * a6**2) % p == 0:
            raise ValueError(f"{name}: singular curve over F_{p}")
        queries.append({"name": name, "coefficients": [a6 % p, a4 % p, 0, 1]})
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "character_sum.census",
        "params": {"modulus": p, "queries": queries},
    }
    completed = subprocess.run(
        [str(rpc)], input=json.dumps(request) + "\n",
        capture_output=True, text=True, check=True,
    )
    reply = json.loads(completed.stdout)
    if (reply.get("jsonrpc"), reply.get("id")) != ("2.0", 1) or "error" in reply:
        raise RuntimeError(f"character census failed: {reply}")
    result = reply["result"]
    answers = result["queries"]
    if result["modulus"] != p or [answer["name"] for answer in answers] != list(curves):
        raise RuntimeError(f"unexpected character census response: {reply}")
    traces = {}
    for answer in answers:
        positive, negative, zero = (answer[key] for key in ("positive", "negative", "zero"))
        if (min(positive, negative, zero) < 0
                or positive + negative + zero != p
                or answer["sum"] != positive - negative):
            raise RuntimeError(f"inconsistent character census: {answer}")
        # Each x contributes 1 + chi(x^3 + a4*x + a6), with one point at infinity.
        traces[answer["name"]] = -answer["sum"]
    return traces


def class_counts(p, trace):
    counts = []
    for permutation in CLASSES:
        chi = sum(permutation[i] == i for i in range(6)) - 1
        chi2 = sum(permutation[permutation[i]] == i for i in range(6)) - 1
        exterior_trace, remainder = divmod(
            trace**2 * chi**2 - (trace**2 - 2*p) * chi2, 2
        )
        if remainder:
            raise ArithmeticError("nonintegral exterior-square trace")
        count = 1 + p**2 - (1 + p) * trace * chi + exterior_trace
        counts.append({"permutation": list(permutation), "count": count})
    return counts


def root_coefficients(p, z):
    d = z - 5
    a4 = -27 * d**2 * (z + 3) * (z + 27)
    a6 = 54 * d**3 * (z + 27) * (z**2 + 18*z - 27)
    return a4 % p, a6 % p


def check_archive(rpc, archive):
    results = []
    for p, markings in MARKINGS.items():
        parameters = {"z": -11 % p, "w": (729 * pow(-11, -1, p)) % p}
        curves = {source: root_coefficients(p, z) for source, z in parameters.items()}
        traces = elliptic_traces(rpc, p, curves)
        for source, marking in markings.items():
            if marking**2 % p != parameters[source]:
                raise ValueError(f"invalid {source} marking {marking} at {p}")
            trace = traces[source]
            expected = class_counts(p, trace)
            for s in (marking, -marking):
                path = archive / f"{p}-{source}-{s}.json"
                recorded = json.loads(path.read_text(encoding="utf-8"))
                metadata = {
                    "p": p, "source": source, "s": s, "parameter": parameters[source],
                    "root_a4_a6": list(curves[source]), "order": p + 1 - trace,
                }
                if any(recorded[key] != value for key, value in metadata.items()):
                    raise ValueError(f"{path}: marking or root curve mismatch")
                actual = [{"permutation": row["permutation"], "count": row["count"]}
                          for row in recorded["classes"]]
                if actual != expected:
                    raise ValueError(f"{path}: expected {expected}, found {actual}")
                results.append({"p": p, "source": source, "s": s, "trace": trace,
                                "classes": expected})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rpc", required=True, type=Path, help="ergodis-rpc executable")
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check-archive", help="check all twelve archived markings")
    check.add_argument("--archive", type=Path, default=ARCHIVE)
    curve = commands.add_parser("curve", help="compute the class counts for one curve")
    for field in ("p", "a4", "a6"):
        curve.add_argument(field, type=int)
    args = parser.parse_args()
    rpc = args.rpc.resolve(strict=True)
    if args.command == "check-archive":
        result = check_archive(rpc, args.archive)
    else:
        trace = elliptic_traces(rpc, args.p, {"curve": (args.a4, args.a6)})["curve"]
        result = {"p": args.p, "trace": trace, "classes": class_counts(args.p, trace)}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
