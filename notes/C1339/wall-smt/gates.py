#!/usr/bin/env python3
"""Replay the integer wall gates through the resident Ergodis SMT-LIB2 frontend.

Usage: gates.py FRONTEND D_VALUES --summary SUMMARY
D_VALUES is a text file of strictly increasing positive d values. Output lines
are "d r pos neg time", with gate values 1 for SAT and 0 for UNSAT. A summary
contains stable SHA-256 digests of the scripts, lowered inputs, and evidence.
"""

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess


def require(condition, message):
    if not condition:
        raise ValueError(message)


def smt_integer(value):
    return str(value) if value >= 0 else f"(- {-value})"


def canonical_json(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def hash_record(digest, value):
    digest.update(canonical_json(value).encode("ascii"))
    digest.update(b"\n")


@dataclass(frozen=True)
class Gate:
    probe: int
    lower: int
    upper: int
    x: int = 0

    def smt(self):
        return (
            "(push 1) "
            f"(assert (= x {smt_integer(self.x)})) "
            f"(assert (= (+ x y) {smt_integer(self.x + self.probe)})) "
            f"(assert (<= {smt_integer(self.lower)} y)) "
            f"(assert (<= y {smt_integer(self.upper)})) "
            "(check-sat) (pop 1)"
        )

    def rows(self):
        return {
            (1, 0, self.x),
            (-1, 0, -self.x),
            (1, 1, self.x + self.probe),
            (-1, -1, -self.x - self.probe),
            (0, -1, -self.lower),
            (0, 1, self.upper),
        }


def farkas_nodes(proof):
    kind = proof["node"]
    if kind == "farkas":
        yield proof
    elif kind == "cdcl_theory":
        for lemma in proof["lemmas"]:
            yield from farkas_nodes(lemma["proof"])
    elif kind == "case_split":
        for branch in proof["branches"]:
            yield from farkas_nodes(branch)


def verify_farkas(gate, proof):
    """Verify a direct contradiction using only the six original input rows."""
    require(proof["congruences"] == [], "unexpected congruence deduction")
    allowed = gate.rows()
    weighted_x = weighted_y = weighted_bound = Fraction()
    for row in proof["terms"]:
        terms = dict(row["terms"])
        require(len(terms) == len(row["terms"]) and terms.keys() <= {1, 2},
                "unexpected Farkas term")
        x, y, bound = terms.get(1, 0), terms.get(2, 0), row["bound"]
        require((x, y, bound) in allowed, "Farkas row is absent from the SMT input")
        weight = Fraction(int(row["num"]), int(row["den"]))
        require(weight > 0, "nonpositive Farkas weight")
        weighted_x += weight * x
        weighted_y += weight * y
        weighted_bound += weight * bound
    require(weighted_x == weighted_y == 0 and weighted_bound < 0,
            "weighted Farkas sum does not contradict the input")


def check_result(gate, check):
    status = check["status"]
    require(check["verified"] is True and status in {"sat", "unsat"},
            f"frontend did not certify a decision ({status})")
    certificate = check["certificate"]
    vc, result = certificate["vc"], certificate["result"]
    require(vc["terms"] == [
        {"kind": "zero"},
        {"kind": "var", "name": "x"},
        {"kind": "var", "name": "y"},
    ], "unexpected lowered variables")
    if status == "sat":
        model = check["model"]
        require(result["status"] == "invalid" and set(model) == {"x", "y"},
                "missing SAT assignment")
        x, y = model["x"], model["y"]
        require(type(x) is int and type(y) is int
                and result["model"]["values"] == [0, x, y],
                "inconsistent certificate model")
        require(x == gate.x and x + y == gate.x + gate.probe
                and gate.lower <= y <= gate.upper,
                "SAT assignment violates an input assertion")
        evidence = {"model": result["model"]}
    else:
        require(result["status"] == "valid" and check["model"] is None,
                "missing UNSAT proof")
        nodes = list(farkas_nodes(result["proof"]))
        require(nodes and len(nodes) == check["farkas_count"],
                "UNSAT proof lacks a Farkas contradiction")
        for node in nodes:
            verify_farkas(gate, node)
        evidence = {"proof": result["proof"]}
    return status, vc, evidence


def replay(frontend, d_values):
    request_digest, certificate_digest = sha256(), sha256()
    counts = {label: Counter() for label in ("pos", "neg", "time")}
    controls = [
        ("adverse_bound", Gate(4, 5, 7), "unsat"),
        ("shifted_origin_sat", Gate(-7, -7, -5, x=11), "sat"),
        ("shifted_origin_unsat", Gate(-8, -7, -5, x=11), "unsat"),
    ]
    with subprocess.Popen(
        [str(frontend), "--certificates"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
    ) as process:
        def ask(identifier, gates):
            script = "(set-logic QF_LIA) (declare-const x Int) (declare-const y Int) "
            script += " ".join(gate.smt() for gate in gates)
            request = {"id": identifier, "smt": script}
            hash_record(request_digest, request)
            process.stdin.write(canonical_json(request) + "\n")
            process.stdin.flush()
            response_line = process.stdout.readline()
            require(response_line, f"frontend exited before response {identifier}")
            response = json.loads(response_line)
            checks = response["checks"]
            require(response["id"] == identifier and len(gates) == len(checks),
                    f"frontend response mismatch for {identifier}")
            statuses = []
            for index, (gate, check) in enumerate(zip(gates, checks)):
                try:
                    status, vc, evidence = check_result(gate, check)
                except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
                    raise ValueError(f"{identifier}, check {index}: {error}") from error
                hash_record(certificate_digest, {
                    "id": identifier, "index": index, "status": status,
                    "vc": vc, **evidence,
                })
                statuses.append(status)
            return statuses

        control_results = {}
        for label, gate, expected in controls:
            [status] = ask(f"control/{label}", [gate])
            require(status == expected, f"control {label}: expected {expected}, got {status}")
            control_results[label] = status

        row_count = 0
        for d in d_values:
            for r in range(3 * d):
                gates = [Gate(r, 0, d - 1), Gate(r, 1, d), Gate(min(r, 3 * d - r), 0, d - 1)]
                statuses = ask(f"{d}/{r}", gates)
                for label, status in zip(counts, statuses):
                    counts[label][status] += 1
                print(d, r, *(int(status == "sat") for status in statuses))
                row_count += 1
        process.stdin.close()
        require(process.wait() == 0, "frontend terminated with an error")

    return {
        "schema": "wall-smt-gates-v1",
        "d_values": d_values,
        "rows": row_count,
        "counts": {label: dict(counter) for label, counter in counts.items()},
        "controls": control_results,
        "requests_sha256": request_digest.hexdigest(),
        "certificates_sha256": certificate_digest.hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frontend", type=Path)
    parser.add_argument("d_values", type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    args = parser.parse_args()
    d_values = [int(line) for line in args.d_values.read_text().splitlines()]
    require(d_values and d_values[0] > 0
            and all(a < b for a, b in zip(d_values, d_values[1:])),
            "d values must be strictly increasing positive integers")
    summary = replay(args.frontend.resolve(), d_values)
    args.summary.write_text(canonical_json(summary) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
