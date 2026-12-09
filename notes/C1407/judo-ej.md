# C1407 — priority-judo moves and extra juice on the Astra revision packet

**Date:** 2026-12-09. Read-only analysis; no manuscript edit. Move definitions from
`notes/2026-08-02-priority-judo-survey.md`: (J1) prove or recognize a broader statement of which
the predecessor is a specialization; (J2) compose their theorem as the engine of ours; (J3) answer
the first question their object was never asked. All source citations below are still
packet-reported and unverified (C1407 step 2).

## Judo table

| Predecessor | Move | Statement to aim for | Strength |
|---|---|---|---|
| Moessner–Chalker 1998 Eq. (4.3) | J1 + J3 | Their harmonic divergence criterion is the convergence test of a real-log-canonical-threshold (RLCT) comparison between strata: vertex λ = f/2+d/4 against arc λ = (N−1)/2, gap (d−2)/4, tie at d=2 with multiplicity 2 (the log). The C1404 stratified RLCT selection rule is the vehicle. J3: they answer which states are selected; thm:time/thm:markov answer how long the system stays and with which rates — a question (4.3) never asks. | High, mostly free |
| Holmes-Cerfon–Gortler–Brenner 2013 Eqs. (28)–(30) | J1 (conditional) | Both the sticky-sphere network and thm:general(2) are instances of one rule: capacity of a Gibbs family concentrating on a 1-D stratified set → reciprocal integral of the tube weight. Ours derives the weight w_e = (2π)^{(N−1)/2}/√det H_⊥ from a fixed smooth potential instead of a stickiness parameter. Only claim this after normalizations are compared. | Medium |
| Post–Simmer 2021 / Kuwae–Shioya 2003 | J2 | Turn the subsumption risk around: if their weighted graph-like-space convergence applies, restate thm:markov as "their engine + our verified quartic-junction hypotheses (mass, local Poincaré, capacity)". Then the new content is precisely the hypothesis verification at a non-Morse–Bott junction, which is what their examples never cover. | High if it applies; it also settles packet task T6 |
| Hsu 2025/26 narrow tubes | J3 + dictionary | Dictionary: a smooth quartic junction behaves like an anisotropic vertex region of widths ε^{1/2} (f fast directions) × ε^{1/4} (d soft directions) joined to tubes of radius ε^{1/2}. Hsu's domains are prescribed isotropic balls in R²/R³; the emergent anisotropic vertex is a question his setting does not ask. Unequal junction dimensions d_i give unequal vertex exponents, i.e. a Hsu-type timescale hierarchy (see ej 3). | Medium |
| Watanabe 2013 / Arnold–Varchenko–Gusein-Zade (Laplace asymptotics) | Concession, not judo | thm:general(1) (vertex mass ε^{f/2+d/4}) is very likely a direct instance of classical singular Laplace asymptotics. Concede it; novelty lives in (2), the local Poincaré inequality and the Markov limit. | — |
| Mehta et al. 2015; Chen–Korchevskaia–Lindberg | J3 (weak) | The conference coupling is one of their atypical couplings; the exact census (252 / 192 / 132) answers a count they did not do. Low leverage. | Low |

## Extra juice (ej)

1. **Free, done:** the packet's Moessner–Chalker substitution D=1, S=0, M=d−1 gives the integrand
   exponent 1−d. That matches the paper's proof integral ∫ r^{d−2−d/2} dr and its d=2 marginal remark,
   so the attribution needs no change to any theorem.
2. **Free, done:** hand-checked the four-spin d=2 benchmark in `intake/FOLLOWUPS.md`.
   ∫₀^π sin α/π dα = 2/π gives g = π/2. The soft-square integral is ~ √(2πε)·log(1/ε)
   (cutoff |s| ≳ √ε). Both agree with the packet, so the benchmark is a sound regression target.
3. **Queue candidate (cheap–medium):** drop the common-d hypothesis from thm:general. Vertex
   masses ε^{f_i/2+d_i/4} then order the vertices into scales, which predicts a multi-timescale
   chain in which low-d vertices escape first. This is the smooth-potential counterpart of Hsu's
   Thm 1.2 regime structure, and it turns the closest recent competitor into a dictionary.
4. **Dynamic analogue of the Moessner–Chalker criterion:** the exit time is mass/capacity, so
   ε^{f/2+d/4−(N+1)/2} = ε^{−(d+2)/4} (using f+d=N; this gives ε^{−3/2} at d=4). That is a
   kinetic exponent with no harmonic-counting counterpart. Worth a one-line remark beside the
   Moessner–Chalker attribution; check it against thm:time's normalization first.
5. **Discovery-track candidate:** the packet's kinetic-vs-equilibrium Fisher-information witness
   (a perturbation that is invisible to the stationary law but has positive two-time information).
   This links to the Ergodis statistical-sufficiency programme; log it, don't allocate yet.
6. **Risk to watch:** if Post–Simmer applies directly, thm:markov's novelty shrinks to the
   hypothesis verification. The J2 framing handles this gracefully, but the abstract must not
   say anything stronger beforehand.

## Mystery ledger

- Why does the geodesic-arc / flat-torus hypothesis appear? It is needed so that
  U_eff vanishes on whole lines. Curved ground arcs (as in Holmes-Cerfon's strata) would need a
  curvature correction to w_e. Unresolved; no owner. Only matters if J1 for Holmes-Cerfon is pursued.

## Closeout ej+tt pass (2026-12-09, after the v0.9.0 export)

- **Settled.** The judo move for Post–Simmer (J2, "their engine") resolved to the Kuwae–Shioya
  analogy: their theorem supplies the language, but not the lower-bound half, which needs
  `thm:poincare`. The Moessner–Chalker move (J1/J3) is in the paper as an explicit correspondence.
  The Marvel–Strogatz–Kleinberg link gave a free exact fact: conference ⇔ every edge has equally
  many balanced and unbalanced triangles. It is in the paper.
- **tt question: what would a sharp reader ask next?** Whether the Markov limit holds at each fixed
  δ, without the δ→0 limit. The T6 agent's observation that tube mass is negligible suggests yes.
  Owner: C1411 item 10.
- **Cheap, unowned and not done:** compare the order-six complex count with the generic
  adjacency-polytope count of Chen–Korchevskaia–Lindberg for K₆. That would say whether the order-six
  coupling is itself exceptional. Suggested owner: C1409 (universality).

### Mystery ledger (updated)

1. Curved ground arcs and the geodesic hypothesis: still open, no owner. It matters only if the
   Holmes-Cerfon J1 generalization is pursued.
2. Equal-mass vertex chain vs Hsu: covered only through Hsu's Remark 4.6 and Imtiyas–Koralov
   Thm 4.4, which nobody has read. Open literature gap; owner C1411 item 5.
3. Fixed-δ collapse of the double limit: open; owner C1411 item 10.
4. Whether the order-six coupling is exceptional in Chen et al.'s sense: open; suggested owner C1409.
No other genuine mystery remains for C1407.
