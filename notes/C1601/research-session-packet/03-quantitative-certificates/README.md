# Quantitative leakage certificates from low-order correlations

This manuscript develops three quantitative extensions of the preceding structural classification. It has complete proof arguments and an internal AI red-team record. It has not received external peer review or formal proof certification, and no exhaustive novelty claim is made.

## Main result

For a code detecting all errors on up to four sites, let rho=P/K. Center local Hermitians H_j under their one-site marginals and set H=sum H_j and Q=sum tr(rho_j H_j²). Define

- lambda = inf tr(rho H²)/Q;
- beta = sup tr(rho H⁴)/Q².

When one-site marginals have full rank and lambda>0, every continuous product path implementing a nontrivial exact logical gate has a common instant at which **every encoded input** leaks by at least 9 lambda²/(4 pi⁴ beta).

The required data involve only four-site reductions. Covariance eigenvalues and quartic sum-of-squares identities can certify the bound without path optimization. Small leakage therefore requires an unbounded beta/lambda² ratio, or failure of the nondegeneracy hypotheses. The converse is not proved.

## Concrete consequences

- Repeated concatenation of a fixed pure qubit stabilizer code of length b and distance delta>=3 has leakage at least 9/(4 pi⁴ b), uniformly in concatenation depth. Its distance is at least delta^r. The five-qubit family has exact distance 3^r and a barrier exceeding 0.0046.
- An explicit sum-of-squares identity certifies that family bound without an SDP solver.
- For two-uniform qubit codes, bounded incidence of nonzero four-site correlations gives a constant barrier, without a bound on higher check weights.
- Arbitrary product reference marginals retain the original exponential limited-independence barrier. Maximal mixing is unnecessary.
- Biased local filters applied on r sites of a minimum-weight logical Pauli produce non-stabilizer codes of exact distance d-r. When d-r>=5, their exponential barrier persists. This claim uses 1<=r<=d-2.
- For paths diagonal in one fixed product basis, a weighted-projector winding certificate lower-bounds average and worst-input leakage. A four-qubit example saturates the average bound. This does not give simultaneous all-input leakage.

## Files and reproduction

`certificates.pdf` is the manuscript, and `certificates.tex` its source. `REVIEW.md` records objections and qualifications. `verification-results.txt` contains the test output.

With Python 3 and NumPy:

```
python verify.py
```

With a standard TeX Live installation:

```
make pdf
```

`prior-classification/` contains the preceding structural manuscript and its complete accompanying package, including the earlier leakage-cost construction.

The checks include 1,024 Pauli compressions, 200 pointwise inequalities and SOS identities, 100 concatenated-block moment bounds, three biased-filter examples, and 100 winding boundary checks. The five-qubit numerical fixture has distance three but has the scalar even moments needed for the pointwise lemma. It is not presented as a direct distance-five instance. The growing-distance concatenation result is established analytically using its stabilizer structure.

The code does not solve arbitrary quartic SOS problems, implement general semialgebraic connectivity, or certify continuous optima by finite sampling. All paths here have unrestricted control action, and no intermediate recovery is allowed.
