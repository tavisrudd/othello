# Red team round 2: claims G–K (uniform level, direct lift, degrees, density, character-free)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). Scratch replay: /tmp/claude-1000/s/765354275704/scratchpad/rt2/h.py
(python3, 23-element enumeration). No claim fails.

- G1 layer propagation: holds for c >= 1 (c = 1 fine at p = 3). Terminating
  by Serre, but not "effective" in the bounded sense without G2.
- G2 RSZB: holds with repair. Source arXiv:2106.11141v6 (Forum Math. Sigma
  2022), read through a fetch summarizer; verify quotations against the PDF.
  Thm 1.1.6: for ℓ = 3, either case 1 (Sutherland–Zywina tables; level <= 27
  by Lemma 3.1.2) or H <= N_ns(27); Table 1 has no 3-power entry. Cor 1.3.1 is
  only for curves with a rational 3-isogeny: do not cite it for the general
  statement. Add: H ∩ Γ(27) has index <= 2 in pro-3 Γ(27), hence equals it.
  N_ns(27) excluded by Frob_23 (split mod 3, so in N \ C, trace 0 mod 27;
  trace ±3; ≢ 0 mod 9 suffices). Proved: 1 + 27 M_2(Z_3) ⊂ ρ_3(G_Q) for every
  E/Q with good reduction at 23 and a_23 = ±3, resting on the computer-assisted
  RSZB / Sutherland–Zywina classifications.
- H direct Hensel lift: holds. Over F_23: t = 9, 1, 13 have J_3 = 12, 21, 15,
  P'(t) = 18, 7, 2, #R_t = 21, 21, 27, forward roots 1, 13, 9. Each J_3 = j
  has one other F_23-root (16, 3, 12) running the cycle backwards: the
  statement must name the residue. t has degree <= 4, K_v = Q_23, R_t a twist
  of E unramified at v; normalizing a_23 = +3 unnecessary.
- I degree bounds: holds, improves: t_m ∈ Q(C'_m), so K_* = Q(C'_3),
  [K_*:Q] <= 36, [F_n:Q] <= 72·3^n. u = 1 + 27 e_21 acts regularly. Fix η
  exponent: σ = u^{3^{n-1}} fixes E[3^{n+2}], η = Fr^{2·3^{n+2}}. Returning
  depths 3+n: t ≡ 9: n = 3, 6, ...; t ≡ 1: n = 2, 5, ...; t ≡ 13: n = 4, 7, ...
  (n >= 2). No G_Q structure, no trivial summand; depends on RSZB.
- J density: holds; δ = 66·23^8/(23^10 - 1) ≈ 0.12476371; δ' ≈ 0.12476372 is
  exactly the density of {j 23-integral, j mod 23 in {12, 15, 21}}; 1/8 by
  j-height.
- K character-free bound: algebra holds for n >= 3 (μ_3 ⊂ Q_7,
  ord_{3^n}(7) = 3^{n-1}), total 2·3^{n-1} = φ(3^n). Needs the sibling local
  vanishing, which the revised manuscript dropped (restore: trace 37 gives
  eigenvalues {3,5,6} twice on T/7T). Reuse claim overstated: sibling H^1 = 0
  implies the sign contrast, so via this route the character method always
  applies and is stronger; K has independent value only with a direct sibling
  detector computation in a nonzero group.

| Item | Verdict                                                                |
|------|------------------------------------------------------------------------|
| G1   | holds; "terminating", not "effective"                                  |
| G2   | holds with repair: Thm 1.1.6 + Lemma 3.1.2; add the -I index-2 step    |
| H    | holds; name the residue 9, 1 or 13                                     |
| I    | holds; [K_*:Q] <= 36, [F_n:Q] <= 72·3^n; n by residue; fix η exponent  |
| J    | holds; δ' = density of j mod 23 in {12, 15, 21}                        |
| K    | algebra holds n >= 3; restore sibling vanishing; strike reuse claim    |
