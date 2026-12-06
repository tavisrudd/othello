# Red team: claims A (uniform torsion bound) and E (character-free amplification)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, all verdicts kept).

## A
- H^0(L,V) = 0 for every number field L: holds (V pure of weight -1).
- H^1(L,T)_tors ≅ H^0(L,V/T) and dim_{F_7} H^1(L,T)[7] <= 6: holds exactly;
  H^1(L,T)[7] ≅ (T/7T)^{G_L}, equivariant for L Galois.
- Integral amplification: holds. Repairs: L must be Galois over Q containing
  L_n; say "eigenspaces" (lines only after rational independence). One k works
  for all conjugates; ±1 characters stay distinct mod 7; no semisimplicity
  needed. Only > 6 distinct conjugate characters are needed.
- Restriction to larger Galois fields is injective on integral classes; status
  is field-independent.
- What it removes: torsion-free at the beta_n step (independence.tex ~l.101).
  NOT removed: AJ(B) ≠ 0 over Q (m = 1). Repair: H^0(Q,T/7T) = 0 from Frob_3
  alone: char poly X^2+X+3 on E[7], roots α, α^7 in F_49 of order 48; on T/7T
  eigenvalues α^{35-6i}/9, i = 0..5, none equal 1 (checked numerically). This
  replaces lem:residual-image and lem:torsion-free in one line. Edits needed if
  the lemmas go: thm:tower \uses, "global cohomology is torsion-free" (main tex
  ~l.145), table row ~l.204, opening of independence.tex.
- Nonsolvable-tower extension: only the torsion step is field-independent; a
  new isogeny prime p >= 5 needs a new cycle family, crater/sibling computation
  and Serre at p. Real payoff is in claims B, C (base field K with possibly
  nonsolvable closure, uncontrolled 7-image of R_t).

## E
- e_n x ≠ 0 iff h x ≠ x (h = tau^{p^{n-1}}), integrally for ell ≠ p: holds.
- Phi_{p^n}(tau) e_n = 0: holds as an identity.
- Bound f_n = ord_{p^n}(ell) over Q_ell: holds with repair (write out the
  torsion exclusion via A). For ell = 7, p = 3: f_n = 3^{n-1}, so first useful at
  n = 3 and gives only >= 3^{n-1}, weaker than the character method's 3^n.
- Over Q: Q[tau] e_n beta is a simple Q(zeta_{p^n})-module, dimension exactly
  phi(p^n), once e_n beta ≠ 0.
- Conditional: h x ≠ x must come from somewhere; here it comes from the
  character separation E claims to drop, or from the retired sibling H^1
  vanishing. Not a hypothesis reduction relative to the main theorem.
- Separation from earlier classes: holds (h has order 3, ±1 characters kill it).

| Sub-claim                                 | Verdict                                          |
|-------------------------------------------|--------------------------------------------------|
| A: H^0(L,V) = 0                           | holds                                            |
| A: torsion ≅ H^0(L,V/T); [7]-dim <= 6     | holds                                            |
| A: integral amplification                 | holds; L Galois over Q, "eigenspaces"            |
| A: drop residual-image/torsion-free       | holds with repair: B via Frob_3, H^0(Q,T/7T) = 0 |
| A: nonsolvable extension                  | torsion step only                                |
| E: e_n, Phi identity, integrality         | holds for ell ≠ p                                |
| E: bound f_n                              | holds with repair (torsion exclusion)            |
| E: bound phi(p^n) over Q                  | holds; exactly phi(p^n)                          |
| E: as replacement for characters          | conditional; strictly weaker bound               |
