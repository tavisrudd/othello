"""Verify the compact certificates with the Python standard library."""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True


def check_files():
    lengths = {}
    for row in (HERE / "BYTES").read_text().splitlines():
        size, name = row.split()
        lengths[name] = int(size)
    for row in (HERE / "SHA256SUMS").read_text().splitlines():
        digest, name = row.split()
        data = (HERE / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == digest, name
        if name != "BYTES":
            assert len(data) == lengths.pop(name), name
    assert not lengths


def check():
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_files()
    import geometry as geo
    import transport

    cert = json.loads((HERE / "certificate.json").read_text())
    rows = json.loads((HERE / "rows.json").read_text())
    p, ell = 257, 89
    assert (cert["p"], cert["ell"], cert["z"]) == (p, ell, 261)
    params = {"z": 261 % p, "w": 81 * pow(29, -1, p) % p}
    models = {name: tuple(ab) for name, ab in cert["models"].items()}
    for name, z in params.items():
        assert models[name + "_root"] == geo.root_coefficients(p, z)
        assert models[name + "_quotient"] == geo.quotient_coefficients(p, z)
    geo.check_transports(p, params, models)
    assert models["short"] == (-3024 % p, -26136 % p)
    a, b = models["z_quotient"]
    assert (a * pow(96, -4, p) % p, b * pow(96, -6, p) % p) == models["short"]
    traces = geo.elliptic_traces(p, models)
    assert traces == cert["traces"] and set(traces.values()) == {-9}
    assert cert["curve_order"] == rows["order"] == p + 1 - traces["short"] == 3 * ell
    assert cert["ord_ell_p"] == next(i for i in range(1, ell) if pow(p, i, ell) == 1) == 44
    assert (5*p*p + 6*p + 5) % ell == cert["cancellation"] == 0
    assert (p-1)**2 * pow(10, -1, ell) % ell == cert["contraction"] == 21
    assert cert["tensor"] == {"graph_over_measurement": ell-1, "root_multiplier": ell-8}
    counts = geo.class_counts(p, traces["z_root"])
    assert cert["expected_fixed"] == [counts[0], counts[3]]
    assert [m["s"] for m in cert["markings"]] == [2, -2]
    for m in cert["markings"]:
        s, t = m["s"], m["t"]
        assert s*s % p == params["z"] and (t*(s-1)-6) % p == 0
        assert m["m"] == (t*t + 3*t + 9) % p != 0
        assert m["k"] == 18*(s*s+3)*pow(s-1, -1, p) % p != 0
        assert m["discriminant"] % p and set(m["bad_cone_dimensions"].values()) == {0}
    for row, expected in zip(rows["rows"], cert["expected_fixed"] * 2):
        assert all(row[key] == value for key, value in expected.items())
        assert 0 < row["chord_checks"] == sum(row["closed_points"].values())
        assert all(0 <= x < ell for x in row["logs"])
    result = transport.transport()
    assert result["target"] == (191, 211) and result["order"] == ell
    assert json.dumps(result, sort_keys=True, indent=2) + "\n" == (HERE / "transport.json").read_text()
    print("Graph at 257 verified from the stored rows. Half trace (191, 211) has order 89.")


if __name__ == "__main__":
    check()
