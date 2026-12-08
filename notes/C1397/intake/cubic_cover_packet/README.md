# Research packet 08 — Cubic-field elliptic covers

This packet reduces the surviving simultaneous square equations to two explicit genus-one covers over Q(cuberoot(2)), with elliptic targets of rank at most 2 and 3, respectively. The first target satisfies the necessary rank inequality for elliptic Chabauty over the cubic field. No complete rational-point enumeration is asserted.

Read `manuscript.pdf` and `AUDIT.md`. The latter records a dyadic boundary correction made during red-teaming.

## Reproduce

Python 3.10+; the first two checks need only the standard library. The third uses SymPy for independent symbolic arithmetic.

```
sha256sum -c SHA256SUMS
python rank_bounds.py
python dyadic.py
python cover_descent.py
pdflatex manuscript.tex
pdflatex manuscript.tex
```

The JSON and log files in `results/` record the conservative candidate enumeration and exact identities. The code does not invoke Sage, Magma, PARI, BSD, GRH, or the Alpöge announcement. The companion red-team audit contains a cross-packet dependency assessment, bibliography/source depth log and replays of the earlier packets.
