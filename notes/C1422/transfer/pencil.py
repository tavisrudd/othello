"""Shared definitions for the C1422 transfer tests: the Paley conference matrix of order six
and the cubics s, c on the sum-zero module (labels 0..4 = F_5, 5 = infinity)."""
import itertools
def chi5(a): return 0 if a % 5 == 0 else (1 if a % 5 in (1, 4) else -1)
S = [[0]*6 for _ in range(6)]
for i in range(5):
    S[i][5] = S[5][i] = 1
    for j in range(5):
        S[i][j] = chi5(i - j)
assert all(sum(S[i][k]*S[k][j] for k in range(6)) == (5 if i == j else 0) for i in range(6) for j in range(6))
TRIPLES = [(i, j, k, S[i][j]*S[j][k]*S[k][i]) for i, j, k in itertools.combinations(range(6), 3)]
def s_c(x):
    """x: sequence of six ring elements (sum zero is the caller's business). Returns (s, c)."""
    s = sum(xi**3 for xi in x)
    c = sum(sg * x[i]*x[j]*x[k] for i, j, k, sg in TRIPLES)
    return s, c
