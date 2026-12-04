"""Isolate the distinguished odd characteristic on the two marked w sheets."""
import ctypes as ct
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stage4e-pilot"))

import numpy as np
import sympy as sp

from lattice import T, build


def unpack(integer):
    return [int(bit) for bit in f"{integer:05b}"]


def period_data(graph):
    basis = build(graph=graph, three_line="b")
    tau = sp.symbols("tau")
    periods = basis[:5, :] + tau * basis[5:, :]
    omega = (periods[:, :5].inv() * periods[:, 5:]).applyfunc(sp.cancel)
    constant, linear = omega.subs(tau, 0), omega.diff(tau)
    assert linear.diff(tau) == sp.zeros(5)
    denominator = int(sp.ilcm(*(v.q for matrix in (constant, linear) for v in matrix)))
    constant, linear = denominator * constant, denominator * linear
    assert all(sp.Rational(float(v)) == v for matrix in (constant, linear) for v in matrix)
    constant = np.ascontiguousarray(np.asarray(constant, dtype=float))
    linear = np.ascontiguousarray(np.asarray(linear, dtype=float))
    return constant, linear, denominator


def find_candidates(lib, period):
    constant, linear, denominator = period
    answer = (ct.c_int * 1024)()
    pointer = ct.POINTER(ct.c_double)
    lib.candidates.argtypes = [pointer, pointer, ct.c_ulong, ct.POINTER(ct.c_int)]
    result = lib.candidates(constant.ctypes.data_as(pointer), linear.ctypes.data_as(pointer), denominator, answer)
    assert result == 1, list(answer)[:result]
    ab = answer[0]
    return {"packed_ab": ab, "a": unpack(ab >> 5), "b": unpack(ab % 32)}


def batch_theta(lib, period, ab, points):
    constant, linear, denominator = period
    points = np.ascontiguousarray(points, dtype=np.complex128).reshape(-1, 5)
    bounds = np.empty((len(points), 2))
    pointer = ct.POINTER(ct.c_double)
    lib.batch_theta.argtypes = [pointer, pointer, ct.c_ulong, pointer, ct.c_long, ct.c_ulong, pointer]
    lib.batch_theta.restype = None
    lib.batch_theta(
        constant.ctypes.data_as(pointer), linear.ctypes.data_as(pointer), denominator,
        points.ctypes.data_as(pointer), len(points), ab, bounds.ctypes.data_as(pointer),
    )
    return bounds


def sheet_result(lib, graph):
    period = period_data(graph)
    result = find_candidates(lib, period)
    samples = np.zeros((2, 5), dtype=complex)
    samples[1] = np.array([4, 9, 14, 17, 25]) / 32
    bounds = batch_theta(lib, period, result["packed_ab"], samples)
    assert bounds[0, 0] <= 0 <= bounds[0, 1] and bounds[1, 0] > 0
    result["batch_control_passed"] = True
    return result


if __name__ == "__main__":
    library = ct.CDLL(sys.argv[1])
    result = {
        "T": sheet_result(library, T),
        "T_squared": sheet_result(library, (T*T).applyfunc(lambda v: v % 2)),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
