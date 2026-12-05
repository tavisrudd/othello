"""Recover the actual full-trace Betti cocycle in the gauge with zero infinity value."""
import contextlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stage-b-periods"))
from periods import BRANCH_LEADING, SCALE, diagnostics, sym_five, system, trace_loop
from flint import acb, arb, ctx
import mpmath as mp

ctx.dps = 110
ctx.cap = 230
mp.mp.dps = 100
with open(os.devnull, "w") as sink, contextlib.redirect_stdout(sink):
    loops = [trace_loop(pole, radius, ctx.cap) for pole, radius in (
        (acb(5), 2), (acb(27), 4), (acb(arb(729)/5), 10))]
    coeffs, _ = diagnostics(*system(loops))
scale = BRANCH_LEADING * 27**5 / (64 * arb(SCALE)**5 * (2*arb.pi()*acb(0, 1))**3)
sym = [sym_five(mat) for mat, _ in loops]
primitive = [[scale*sum(c*row[j] for c, row in zip(coeffs, ints))
              for j in range(6)] for _, ints in loops]


def act(matrix, values):
    return [sum(a*x for a, x in zip(row, values)) for row in matrix]


def joined(first, second):
    return [a+b for a, b in zip(first, second)]


# Walking loops in the order of their stems acts on all subsequent integrals.
for j in range(6):
    unit = [int(k == j) for k in range(6)]
    assert act(sym[0], act(sym[1], act(sym[2], unit))) == [-v for v in unit]
word = joined(primitive[0], act(sym[0], joined(primitive[1], act(sym[1], primitive[2]))))
shift = [v/2 for v in word]
denom = 15360
for mon, val in zip(sym, primitive):
    row = [c+x-y for c, x, y in zip(val, act(mon, shift), shift)]
    assert all(x.imag.contains(0) for x in row)
    nums = [(denom*x.real).unique_fmpz() for x in row]
    assert all(n is not None for n in nums), [x.str(8) for x in row]
    from fractions import Fraction
    print([str(Fraction(int(n), denom)) for n in nums])
