"""Streaming adapter for the finite-field line enumerator.

The executable receives the same symmetric tensor used by k1_lines, and emits
spanning pairs, which are normalized to the K1 reduced-row-echelon convention.
"""
import re
import struct
import subprocess
import sys
import tempfile

_VECTOR = re.compile(r"\[(\d+(?:,\d+){9})\]\n\Z")
_SUMMARY = re.compile(r"lines=(\d+) singular_flags=(\d+)\n\Z")


def rref(entry, p):
    rows = [list(entry[:5]), list(entry[5:])]
    pivot_row = 0
    for col in range(5):
        pivot = next((i for i in range(pivot_row, 2) if rows[i][col] % p), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        inverse = pow(rows[pivot_row][col] % p, -1, p)
        rows[pivot_row] = [x * inverse % p for x in rows[pivot_row]]
        other = 1 - pivot_row
        scale = rows[other][col]
        rows[other] = [(x - scale * y) % p for x, y in zip(rows[other], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == 2:
            return tuple(rows[0] + rows[1])
    raise ValueError("native enumerator emitted dependent spanning vectors")


def rational_lines(coeffs, p, binary):
    # Reuse exactly the tensor construction from the producer's K1 enumerator.
    from k1_lines import tensor

    if p <= 3:
        raise ValueError("native enumerator requires a prime greater than 3")
    t = tensor(coeffs, p)
    data = str(p) + "\n" + " ".join(str(int(x)) for x in t.flat) + "\n"
    process = subprocess.Popen([str(binary), "fast"], stdin=subprocess.PIPE,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, encoding="ascii")
    seen = set()
    try:
        process.stdin.write(data)
        process.stdin.close()
        while True:
            line = process.stdout.readline(512)
            if not line:
                break
            match = _VECTOR.fullmatch(line)
            if not match:
                raise ValueError("malformed native vector: " + repr(line))
            entry = tuple(map(int, match.group(1).split(",")))
            if any(x >= p for x in entry):
                raise ValueError("native vector has a coordinate outside the field")
            key = rref(entry, p)
            if key in seen:
                raise ValueError("native enumerator emitted a duplicate line")
            seen.add(key)
            yield key
        status = process.wait()
        diagnostic = process.stderr.read()
        summary = _SUMMARY.fullmatch(diagnostic)
        if status != 0 or summary is None:
            raise RuntimeError(f"native enumerator failed ({status}): {diagnostic!r}")
        count, singular = map(int, summary.groups())
        if count != len(seen):
            raise ValueError(f"native count {count} differs from {len(seen)} lines")
        # Singular flags count points where the linear constraint vanishes; the
        # native code exhaustively falls back to direct enumeration for them.
        print(f"native: lines={count} singular_flags={singular}", file=sys.stderr, flush=True)
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
        process.stdout.close()
        process.stderr.close()
