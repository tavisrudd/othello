"""C1446: search for the smallest linear recurrence (order r, polynomial degree D) satisfied by
mu_k = E[f5^(2k)], with 12 surplus equations per test. Uses python-flint (LGPL) exact rref.
Replay: uv run --with python-flint python guess_recurrence.py > guess_recurrence.out
"""
import importlib.util, sys
from flint import fmpq_mat, fmpq

spec = importlib.util.spec_from_file_location("mr", "moment_recurrence.py")
sys.argv = ["x", "60"]
mr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mr)  # also prints its own 60-moment verification
ms = mr.ms


def nullity(r, D, extra=12):
    nun = (r + 1) * (D + 1)
    K = nun + extra
    if K + r > len(ms):
        return None
    M = fmpq_mat(K, nun)
    for k in range(K):
        for i in range(r + 1):
            for d in range(D + 1):
                M[k, i * (D + 1) + d] = fmpq(ms[k + i].numerator, ms[k + i].denominator) * k**d
    _, rank = M.rref()
    return nun - rank


for r in (1, 2):
    for D in range(0, 9):
        n = nullity(r, D)
        if n is not None:
            print("order %d degree %d: kernel dimension %d" % (r, D, n))
