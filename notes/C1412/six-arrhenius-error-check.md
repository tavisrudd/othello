# C1412: error term in Proposition prop:six-arrhenius (referee check)

Date: 2026-12-10. Scope: does the relative error `O(eps)` in
`papers/conference-noise-metastability/body.tex`, Proposition `prop:six-arrhenius` (Section 9) and
its proof in Appendix B ("Proof of Proposition"), follow from Michel? Read-only check; nothing in
the paper was edited.

Source: L. Michel, "About small eigenvalues of the Witten Laplacian", arXiv:1702.01837
(Pure Appl. Anal. 1 (2019) 149-206). Read from the lit cache, key `arXiv:1702.01837`,
sha256 `c14308c41fe7f0583ba791735716152f2b587377b9d2132f3ef9d1427371d3cb` (58 pp.). Page numbers
below are arXiv-PDF pages. One overline lost by pdftotext (Definition 2.5) was checked against the
arXiv TeX source (`witten41.tex`, e-print dated 2018-11-19).

## 1. Source statements

- **Setting** (Section 2, p. 6): "Let X be either R^d or a compact manifold of dimension d
  without boundary and let phi : X -> R be a smooth Morse function." Operator (2.1):
  `Delta_phi = -h^2 Delta + |grad phi|^2 - h Delta phi`. No further hypothesis for compact X; the
  Generic Assumption of Helffer-Klein-Nier is explicitly *not* assumed ("without any assumption on
  the relative position of minimal and saddle values", p. 7). Small spectrum: exactly `n_0`
  eigenvalues in `[0, eps_0 h]` (p. 6).
- **Classical expansion** (p. 7): `a(h) ~ sum h^n a_n` means
  `||a(h) - sum_{n<=N} h^n a_n|| <= C_N h^{N+1}` for all N. Integer powers only.
- **Definition 2.5** (p. 11): `m R m'` iff `sigma(m)=sigma(m')=sigma` and there is a chain
  `omega_1..omega_K` in `Omega_sigma` with `m in omega_1`, `m' in omega_K`,
  `closure(omega_k) ∩ closure(omega_{k+1}) != ∅` (overlines confirmed in TeX source, line 584).
- **Theorem 2.8** (p. 13): "There exist c > 0 and some symmetric positive definite matrices
  M_alpha ... such that counted with multiplicity, one has
  `sigma(Delta_phi) = U_alpha sigma(M_alpha)(1+O(e^{-c/h}))` with
  `sigma(M_alpha) = U_j h e^{-2h^{-1} S_{nu_j}} sigma(M^{alpha,j})` for some symmetric positive
  definite matrices M^{alpha,j} having a classical expansion with invertible leading term given in
  Theorem 5.8." Comment immediately after (p. 13): "since M^{alpha,j} has a classical expansion
  with invertible leading term M_0^{alpha,j}, then its eigenvalues zeta_r^{alpha,j} ... have a
  classical expansion `zeta_r^{alpha,j}(h) ~ sum_k h^k zeta_{r,k}^{alpha,j}` with
  `zeta_{r,0}^{alpha,j}` eigenvalue of M_0^{alpha,j}." Asserted without proof and without any
  simplicity hypothesis.
- **Lemma 3.6 / Definition 3.7** (pp. 21-23): `theta_0^alpha` (proportional to `1/gamma_0`,
  i.e. to `1/h_phi`) plus an orthonormal family `theta_j^alpha` with classical expansions, leading
  terms orthogonal to `theta_0^{alpha,0}`; `T^alpha` is the `(q_alpha+1) x q_alpha` matrix of these.
- **(4.7)** (p. 32): `h_phi(m) = (sum_{m' in H^_alpha(m)} |det Hess phi(m')|^{-1/2})^{-1/2}`,
  `= |det Hess phi(m)|^{1/4}` when the set is `{m}`; `h_phi(s) = |det Hess phi(s)|^{1/4}`;
  `lambda^_1(s)` the negative eigenvalue of `Hess phi(s)`.
- **Lemma 4.4** (p. 33): `l~_{s,m} ~ h^{1/2} sum_k h^k l~^{k}_{s,m}` with the leading terms (4.11),
  (4.12) `= ± pi^{-1/2}|lambda^_1(s)|^{1/2} h_phi(m_i(s))/h_phi(s)`.
- **Theorem 5.8** (pp. 43-44): `M_alpha = L^{alpha,*}L^alpha`; counted with multiplicity
  `sigma(M_alpha) = U_j h e^{-2S_{nu_j}/h} sigma(M^{alpha,j})(1+O(e^{-c/h}))`, M^{alpha,j}
  classical with leading term `J R_{j-1}(Z^alpha)`. In the proof, `M^alpha = h e^{-2S/h} M^^alpha`
  with `M^^{alpha,'} = (h^{-1} L^{alpha,*} L^alpha)`-type matrix "symmetric positive" with classical
  expansion (Proposition 5.2) and leading term `T^{alpha,0} Upsilon^{alpha,*} Upsilon^alpha T^{alpha,0}`.
  For p(alpha)=1 the grading is trivial (`Omega_alpha = e^{-S/h} I` is scalar), so
  `M^{alpha,1} = T^* (h^{-1} L~^* L~) T` exactly.
- **Theorem 7.1** (p. 46), p(alpha)=1, all points type II: "the matrix L^alpha has exactly
  q_alpha singular values counted with multiplicity, rho_{alpha,mu}(h), mu=1..q_alpha. They have the
  following form `rho_{alpha,mu}(h) = h^{1/2} zeta_{alpha,mu}(h) e^{-S_{nu_1}/h}` where
  `zeta_{alpha,mu} ~ sum_{r>=0} h^r zeta_{alpha,mu,r}` is a classical symbol such that the
  zeta_{alpha,mu,0} are the non zero singular values of the matrix Upsilon^alpha" with Upsilon as
  in (4.11)-(4.12).
- **Theorem 1.1** (p. 4) is the special case with Hessian eigenvalues ±1: `lambda_k = h b_k(h)
  e^{-2S/h}`, `b_k(h) ~ sum_j h^j b_{k,j}`, `b_{k,0}` the nonzero graph-Laplacian eigenvalues. This
  is literally the present situation up to the constant Hessian weight.

## 2. Answers to the three questions

### Q1. Expansion of the singular values; multiplicities

- Powers: integer powers of h. The only half-integer power is the explicit prefactor `h^{1/2}`
  in `rho` (from Lemma 4.4), and it is factored out of `zeta`. `rho^2 = h zeta^2 e^{-2S/h}`.
- Multiple eigenvalues. Michel asserts eigenvalue-wise classical expansions (comment after
  Theorem 2.8; Theorem 7.1 "counted with multiplicity") without a simplicity hypothesis and
  without proof. The assertion is correct for symmetric matrices, which is the case here
  (M^{alpha,1} is symmetric positive definite). Argument for the ordered eigenvalues
  `z_1(h) <= ... <= z_q(h)` of a real symmetric `M(h) ~ sum h^n M_n`:
  1. Weyl's inequality: `|z_k(A) - z_k(B)| <= ||A - B||` for symmetric A, B, ordered eigenvalues.
  2. Truncations `M_N(h) = sum_{n<=N} h^n M_n` are real-analytic symmetric; by Rellich their
     eigenvalues are finitely many analytic branches, any two of which either coincide or differ
     by a nonzero analytic function, hence do not cross on some `(0, h_N)`. So each ordered
     eigenvalue `z_k(M_N)` is analytic on `(0, h_N)` and extends analytically to 0.
  3. `|z_k(M_N) - z_k(M_{N'})| = O(h^{N+1})` (Weyl) makes the Taylor coefficients consistent;
     `|z_k(M) - z_k(M_N)| <= C_N h^{N+1}` (Weyl) transfers the expansion to `z_k(M)`, and on
     `[h_N, 1]` the bound is trivial. Hence each ordered eigenvalue is a classical symbol, cluster
     or not. Positivity of the leading eigenvalue then makes `zeta_k = sqrt(z_k)` classical too.
- For the claimed error, step 1 alone suffices: `M^{alpha,1}(h) = M_0 + O(h)` gives
  `|z_k(h) - z_k(0)| = O(h)` for every k in sorted order, so `z_k(h) = z_k(0)(1+O(h))` since
  `z_k(0) = kappa mu_k >= kappa(3-sqrt5) > 0`. No splitting information inside the clusters
  (multiplicities 3, 5, 4, 4, 3 of 3-sqrt5, 2, 3, 5, 3+sqrt5 in some order) is needed or claimed.
- Theorem 2.8's multiset matching `sigma(Delta_phi) = sigma(M)(1+O(e^{-c/h}))` transfers to sorted
  order with the same bound (a bijection with relative error delta implies the sorted lists agree
  within relative error delta; Michel's Section 6 proves it via Fan inequalities, i.e. sorted).

### Q2. The error is O(h), i.e. O(eps)

Derivation (independent of the paper's text, then compared):
- Conjugation: with `d_phi = e^{-phi/h} h d e^{phi/h}`,
  `e^{phi/h} Delta_phi e^{-phi/h} u = h^2 d^* d u + 2h grad phi . grad u = h(-h Delta + 2 grad phi . grad) u`.
  With `phi = E/2`, `h = eps`: `= eps(-eps Delta + grad E . grad) u = eps(-L_{eps,0}) u`, where
  `L_{eps,0} = eps Delta - grad E . grad` (paper line 433). `v -> e^{-phi/h} v` is unitary
  `L^2(e^{-E/eps}) -> L^2`. So `spec(-L) = eps^{-1} spec(Delta_phi)`; 20 eigenvalues of
  `Delta_phi` in `[0, eps_0 h]` become 20 eigenvalues of `-L` in `[0, eps_0]`. Correct.
- Hessians: `Hess phi = H/2` in dimension d = 5, so `lambda^_1(s) = lambda_-(H_s)/2` and
  `h_phi(m)^2/h_phi(s)^2 = sqrt(det H_m/|det H_s|)` (the `2^{-5}` cancels). Then
  `|lambda^_1|/pi * h_phi(m)^2/h_phi(s)^2 = |lambda_-(H_s)|/(2 pi) sqrt(det H_m/|det H_s|) = kappa`,
  so `Upsilon = sqrt(kappa) B^T` and `Upsilon^* Upsilon = kappa Delta_G`.
- `T^{alpha,0}`: its columns are an orthonormal basis of `theta_0^{alpha,0}`-perp, and
  `theta_0^{alpha,0}` is proportional to `1/h_phi` = constants here, which span `ker Upsilon`
  (G connected). So `T^* Upsilon^* Upsilon T` (19 x 19) has spectrum exactly
  `{kappa mu_k : k = 1..19}`; this is the content of Theorem 7.1's leading term and it checks out.
- Heights: `S = sigma_2 - phi(m) = Delta E/2`. Hence
  `lambda_k(Delta_phi) = rho_k^2 (1+O(e^{-c/h})) = h zeta_k(h)^2 e^{-Delta E/h}(1+O(e^{-c/h}))`,
  `zeta_k^2 = kappa mu_k (1+O(h))`, and dividing by `h = eps`:
  `lambda_k(-L_{eps,0}) = kappa mu_k e^{-Delta E/eps}(1+O(eps))`, k = 1..19, sorted.

The error is `O(eps)`, not `O(eps^{1/2})` and not merely `o(1)`. It cannot be improved to
`O(e^{-c/eps})` in general (the `O(h)` correction to `zeta` comes from the `h`-expansion of
`L~`, not from tunnelling).

### Q3. Hypotheses

- Michel needs only: X compact manifold without boundary (or R^d with (2.2)), phi smooth Morse.
  Here X = T^6/S^1 (flat 5-torus, paper line 433, and `L_{eps,0}` is defined on the quotient, so
  no non-invariant Fourier modes enter the low spectrum), phi = E/2 trigonometric hence smooth.
  Morse-ness of E on the whole quotient (all critical points, including those above the saddle
  level) must come from Theorem `thm:six-census`; the proof asserts it ("phi is Morse on the
  compact manifold T^6/S^1"). I did not re-audit the census.
- No generic assumption is required; Michel's theorem is designed for exactly this degenerate
  case (Section 1.2, Theorem 1.1, Figure 1.1).
- Labelling: 30 saddles at one level, each joining two distinct minima (dodecahedron has no
  loops), so all are separating (Def. 2.1, p. 7); Sigma-bar = {+inf, sigma_2}; root `m_{1,1}`; the 19
  others are `m_{2,j}` with `m^ = m_{1,1}`, `phi(m^) = phi(m)`, so type II (Def. 2.3, p. 11).
  Definition 2.5 uses closures (verified in TeX), and closures of adjacent wells meet at the
  saddle; G connected, so the 19 form one class alpha with p(alpha) = 1 (2.16). `E^(alpha)` is the
  root's well in `{phi < sigma_2}`, so `H^_alpha(m) = {m}` for every m including the root
  ((3.12), p. 21). All as in the paper.

## 3. Comparison with notes/C1412/michel-upsilon.md (read after the above)

The earlier note reaches the same formula and the same `O(eps)` (its items at lines 107, 122-123,
239-241). It does not address the multiplicity question; Section 2 Q1 above closes that: Michel's
eigenvalue-wise expansion claim is unproved in his paper but true for symmetric matrices, and the
`O(eps)` statement needs only Weyl's inequality. No disagreement.

## 4. Verdict

**O(eps) is correct** as stated, eigenvalue by eigenvalue in increasing order, including inside
the degenerate clusters. No weakening needed. Hypotheses of Michel are met, conditional only on
the Morse property supplied by `thm:six-census`.

Minimal optional wording fix (precision, not correctness). In the Appendix B paragraph "From
singular values to eigenvalues", after "this expansion is the source of the relative error O(h)
below", add:

> (both lists are taken in increasing order; since `M^{alpha,1}(h)` is symmetric with
> `M^{alpha,1}(h) = M^{alpha,1}_0 + O(h)`, Weyl's inequality gives the relative error `O(h)`
> for each eigenvalue, also inside the multiplicity clusters of `Delta_G`)

This pre-empts a referee who reads Michel's unproved remark after Theorem 2.8 as requiring simple
eigenvalues. The statement's "lambda_1 = lambda_2 = lambda_3 to leading order" is consistent with
this (Michel gives no splitting information beyond `O(h)` relative).
