"""Cold referee check for the last section: the paper's own scalar method at n = 9, 11.

Run:  uv run --no-project --with sympy python -I cold_general.py
Uses cold_derive.py (same folder) as a library.  Checks, for odd n = 5..11:
 (a) the eliminated operator of order n-2 is skew-adjoint, with second coefficient (r/2)A';
 (b) K_k^2 A'(t_k) / binom(n,k) is, up to one constant, the alternating sign (-1)^(k-1).
With Lemma 3.2 these give Q(f) on successive intervals proportional to 1-(-1)^j binom(n-1,j).
"""
import contextlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import cold_derive as C
from sympy import binomial, cancel, diff, expand, factor, simplify, sqrt

for n in (5, 7, 9, 11):
    _, e = C.scalar_equation(n)
    c = C.coeffs(e, n-2)
    assert all(expand(a+b) == 0 for a, b in zip(c, C.adjoint(c)))
    assert cancel(c[-2]/(C.R(n-2, 2)*diff(c[-1], C.g))) == 1
    A = c[-1]/c[-1].coeff(C.g, n-1)
    vals = []
    for k in range(1, (n-1)//2+1):
        t = (n-2*k)/sqrt(k*(n-k))
        assert simplify(A.subs(C.g, t)) == 0
        vals.append(simplify(C.K2(n, k)*diff(A, C.g).subs(C.g, t)/binomial(n, k)))
    ratios = [simplify(v/vals[0]) for v in vals]
    assert ratios == [(-1)**k for k in range(len(vals))]
    print(n, 'skew-adjoint; leading coefficient', factor(c[-1]), '; K_k^2 A\'(t_k)/binom ratios', ratios)
