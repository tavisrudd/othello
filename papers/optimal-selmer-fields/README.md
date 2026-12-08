# Packet 04 — Optimal fields for signed-permutation Selmer representations

The main theorem is a general, exact group-theoretic optimization. See `manuscript.pdf`; `manuscript.tex` is the editable source and `AUDIT.md` states its limits.

For the full cubic signed layer at depth n, the smallest extension degree realizing r invariant dimensions is

- m_n(0) = 1;
- m_n(1) = 2 * 3^n;
- m_n(r) = 2^(r+1) * 3^(n+s-1+max(0,2s-n-1-eps)), for 2 <= r <= 3^n,
  where s = ceil(log_3 r) and eps = 1 if r <= 2 * 3^(s-1), otherwise 0.

The field is a compositum of explicitly selected signed path coordinate fields. The theorem minimizes over ALL finite extensions, including fields outside the original splitting field, not merely those obtained by a coordinate selection. For a fully separated transitive layer, any Galois extension realizing even one nonzero invariant must contain the full layer splitting field.

The source geometric nonvanishing hypotheses turn this into conditional lower bounds on the actual Selmer group. The theorem does NOT minimize the degree needed for a given rank in the entire Selmer group.

## Reproduce

Run from this directory with Python 3.10 or newer:

```sh
sha256sum -c SHA256SUMS
python3 verify_optimal.py
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

The verification program uses only standard Python. It compares exact permutation-enumeration minima for all 120 nonzero rank values across n=1..4, exhausts all subsets at n=1,2, and all 98 subgroups of the full signed group at n=1. It also checks the independent capacity minimization at 300 transition-size cases through n=10. The exact table in `results/minima_through_n6.csv` includes every nonzero r up to n=6, with no floating-point logarithms. `results/certificate.json` and `results/verify.log` record the checks.

## Sources

The concrete example uses the path group, full sign kernel and conditional geometric realization developed in https://github.com/tavisrudd/sym5-griffiths-tower, https://github.com/tavisrudd/sym5-fano-selmer, and research packets 01–03. The theorem and its proof are independent of those inputs. Prior packets are not duplicated in this archive. The live source repositories are not pinned to a commit. No literature-priority claim is made.
