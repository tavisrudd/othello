# C1411 — triage of the second cold referee read (2026-12-09)

Report: `notes/C1411/cold-referee-report-2.md` (fresh Fable agent). Recommendation: **minor
revision**. No error in any main statement. Spot-checked numerically: K, g, Hessian spectra, Q,
and the order-six minimum, saddle and κ.

Done now:
- Major 1: `thm:markov` now holds at every fixed δ ∈ (0, δ₀]. The proof adds a "Fixed δ" paragraph:
  the cylinders are nested and the mass between them vanishes, so by resolvent contraction the
  limsup is independent of δ, and hence zero. Finite-dimensional distributions follow by
  stationarity and a union bound. The statement, the autocorrelation remark and the ledger row are
  updated; the claim row was re-reviewed (its cautions are unaffected) and its digest refreshed.
- Major 3: the general-d Markov extension is now explicitly a remark without a written proof.
- Major 4 (a)/(c): the `sec:general` opening says order ten is the only known instance (with the
  order-26 pointer); after `eq:gapupper`, absence of higher minima is marked as exploratory-numerics
  only. (b): a third open problem on fixed-size perturbations (owner of the research question: C1408).
- Major 6, part: `thm:general` Step 2 shell argument (fixes the false uniformity on ambient balls);
  Step 4 Schur-complement reason for 1/w_e = O(s^{d−1}).

Deferred to C1412:
- Major 2: state `thm:cap` (and `thm:general` items 1–2) once, for a class of plateau sets covering
  balls and sheared cylinders; use the `lem:profile` construction as the upper bound; state that the
  cylinders are pairwise disjoint. This needs the `thm:cap` proof re-read.
- Major 3 (prove it): carry d through Lemmas A.8–A.11 and state a general-d Markov theorem.
- Major 5: literature (two-scale Poincaré for `lem:fibre`; real-log-canonical-threshold context for
  `thm:mass`; diffusion-to-Markov-chain and noisy-Kuramoto references; the exact Michel statement
  for the graph Laplacian).
- Major 6, rest: geodesic/embedded arcs and the constant case in `thm:graph` (statement is Lean-complete:
  check terminals first); x²y monomials and U_eff − U = O(|x|⁶) in §4; the explicit test function
  in `thm:cap`; test functions not vanishing at index 0 in `thm:markov`; convergence of the
  descending trajectory in Appendix B.
- Exposition: statement of main results in the introduction; remaining notation collisions
  (f, τ, κ, L, h, a/b, ρ); Sections 2–7 compressed relative to Appendix A.
- Referee minor comments (report §5).

## Closeout ej+tt pass (C1411)

- ej, done: the fixed-δ strengthening (C1407's mystery #3 and C1411 item 10) is now in the
  theorem, at no cost.
- tt question: what would a sharp reader ask? "Does the chain describe dynamics from a point start,
  not only the stationary process?" That is still open problem 1 (path-space, pointwise starts).
  Landim–Marcondes–Seo is the natural route; its diffusion version is unread. Owner: C1412 item 3.
- Not done: the referee's free eigenvalue strengthening (at least five eigenvalues near
  (12g/K)ε^{3/2}, from semigroup convergence). Owner: C1412 item 4.

Mystery ledger: (1) whether the order-six coupling is exceptional in Chen et al.'s sense (C1409);
(2) curved ground arcs (no owner); (3) the Imtiyas–Koralov equal-scale regime (C1412 item 3).
No other mystery remains for C1411.
