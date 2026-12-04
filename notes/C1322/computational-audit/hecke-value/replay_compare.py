"""Compare the archive prime stream with the audit's own code stream, and rebuild the
archive's trace table from the audit's orbit table (gen_codes.gp) so that the archive
moment collector can be replayed and its hash compared.

Usage: python3 -I replay_compare.py traces ORBIT_TABLE OUT_TRACES
       python3 -I replay_compare.py compare AUDIT_CODES SHARD_DIR
"""
import hashlib
import sys
from pathlib import Path

# xi^e in the basis (1, xi) of Z[xi], xi = exp(pi i/3), xi^2 = xi - 1
XI = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]


def traces(table_path, out_path):
    rows = []
    for line in Path(table_path).read_text().split("\n"):
        if not line.strip():
            continue
        v = list(map(int, line.split()))
        code, n, orb = v[0], v[1], [(v[2 + 2 * i], v[3 + 2 * i]) for i in range(v[1])]
        out = []
        for k in range(1, 45):
            a = b = 0
            for f, e in orb:
                if k % f == 0:
                    x, y = XI[(e * (k // f)) % 6]
                    a += f * x
                    b += f * y
            out += [a, b]
        rows.append((code, " ".join(map(str, out))))
    assert [c for c, _ in rows] == list(range(87))
    Path(out_path).write_text("\n".join(r for _, r in rows) + "\n")


def compare(codes_path, shard_dir):
    mine = Path(codes_path).read_bytes().replace(b"\n", b"")
    h = hashlib.sha256()
    archive = bytearray()
    for i in range(80):
        data = (Path(shard_dir) / f"{i:02}.bin").read_bytes()
        h.update(data)
        archive += data[4::5]
    print("prime_stream_sha256", h.hexdigest())
    theirs = bytes(c + 33 for c in archive)
    print("primes: audit", len(mine), "archive", len(theirs))
    diff = [i for i in range(min(len(mine), len(theirs))) if mine[i] != theirs[i]] if mine != theirs else []
    print("code mismatches:", len(diff), "first:", diff[:5])


if __name__ == "__main__":
    if sys.argv[1] == "traces":
        traces(sys.argv[2], sys.argv[3])
    else:
        compare(sys.argv[2], sys.argv[3])
