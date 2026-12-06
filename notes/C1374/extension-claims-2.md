# C1374 extension claims, round 2 (gpt-6-astra, 2026-12-06, after red-team round 1)

Unverified. To be red-teamed. Builds on extension-claims.md and
redteam/*.md. Notation as in papers/sym5-griffiths-tower/.

## G. Uniform 3-adic level for the headline family
G1. Effectivity: if ker(G_{c+1} -> G_c) has order 81 (G_m = image mod 3^m) then
    1+3^c M_2(Z_3) ⊂ image (cubing propagates layers); terminating algorithm
    for non-CM curves.
G2. Rouse–Sutherland–Zureick-Brown (ℓ-adic images over Q, Thm 1.1.6, Cor
    1.3.1, as cited by Astra; unverified): non-CM E/Q has 1+27M_2(Z_3) in the
    3-adic image unless in the unresolved nonsplit-Cartan-normalizer case at
    level 27. Frobenius at 23 (char poly X^2 ∓ 3X + 23, distinct roots mod 3,
    trace ±3 ≢ 0 mod 27) excludes it. So every E/Q with a_23 = ±3 has
    1+27M_2(Z_3) ⊂ ρ_3(G_Q).

## H. Direct Hensel lift (no preliminary isogeny)
The parameters 9, 1, 13 mod 23 have root-model j-invariants 12, 21, 15 — the
three j's of the trace ±3 isogeny class. Given E/Q with a_23 = ±3, Hensel-lift
the root ≡ 9, 1 or 13 (matching j(E) mod 23) of (t+27)(t+3)^3 - j(E) t = 0
(derivative nonzero at all three mod 23). t has degree <= 4 over Q, K = Q(t)
embeds in Q_23, R_t a quadratic twist of E over K. Apply the family theorem
(t ≡ 1, 13 reach residue 9 in 2 or 1 steps).

## I. Uniform field-degree bounds
Work on E itself; t marks an order-3 subgroup on E (via Fricke), K ⊂ Q(E[3]),
degree <= 4. A prefix of three forward edges has field K_* ⊂ Q(E[27]),
[K_*:Q] <= 108. Level-27 subgroup fixes the prefix and acts regularly on 3^n
continuations. For returning depths with n >= 2: absolutely irreducible
3^n-dimensional representation over K_*, [F_n:Q] <= 216·3^n, [F_n:K_*] = 2·3^n.

## J. Density
δ = 66/(23^2 (1 - 23^{-10})) ≈ 12.47637% (minimal short Weierstrass models by
naive height). Including twists by 23 of the good-reduction family:
δ' = 66(1 + 23^{-5})/(23^2(1 - 23^{-10})). Lower bounds only.

## K. Character-free bound improved
With ζ a primitive cube root of unity in Q_7 and h the terminal order-3
element, e_± = (1 + ζ^{∓1} h + ζ^{∓2} h^2)/3; localization pattern (a,0,0) over
the three siblings gives both projections nonzero; two primitive-conductor
constituents of dimension 3^{n-1} each; for n >= 3 the uniform torsion bound
gives >= 2·3^{n-1}. Reusable where regulators separate but characters do not.

## L. Detector verification levels (methodological)
Replay < independent implementation < independent derivation of the detector
identity. Negative controls: several known-vanishing cycles, linear relations,
changes of basis, marking and model. L-value checks are corroboration only.

## M. Generic independence of transport characters (proposed theorem)
R_t is a quadratic twist by (t - 5) of a simpler universal curve; at t = 5 the
untwisted curve is nonsingular with j_* = J_3(5) = 16384/5 (non-CM). Claim:
over the geometric generic division field of the modular isogeny tower, the
quadratic transport characters of distinct non-backtracking paths are F_2-
independent (specialize one terminal parameter to 5: ramified twist there,
quotient has good reduction; no other terminal quotient has j = j_*), so the
generic multiquadratic extension has maximal degree 2^{3^n}. Generic only;
arithmetic specializations not implied.

## N. Candidate certificates (Astra's finite-field search, unreplayed)
| p   | seed t | trace at seed | return period | sibling trace over F_{p^2} |
|-----|--------|---------------|---------------|----------------------------|
| 23  | 9      | 3             | 3             | 37                         |
| 53  | 15     | -9            | 5             | 25                         |
| 59  | 41     | -3            | 5             | 109                        |
| 89  | 34     | -15           | 5             | -47                        |
| 101 | 16     | -3            | 8             | 193                        |
| 107 | 14     | 3             | 9             | 205                        |
59: w = -729/11 ≡ 41 mod 59; path 41 -> 26 -> 4 -> 28 -> 22 -> 41; seed curve
63 points over F_59, sibling 3373 over F_{59^2}. Proposal: evaluate the
detector on B at 59. Claim: at 653 (companion's nonzero Λ_653(cl B)) the
returning path lacks the sibling sign contrast. Smoothness and detector
nonvanishing at the new primes outstanding. Hypothetical cumulative coverage
<= 107: ~41.9%.

## O. Chebotarev route to density one (headline candidate)
Let c = AJ_7(B) mod 7 in H^1(Q, T/7T). Claim: the 23 detector factors through
c, so loc_23 c ≠ 0. At a good unramified p, loc_p c ≠ 0 iff
c(Frob_p) ∉ (Frob_p - 1)(T/7T): a Chebotarev condition in the finite extension
cut out by g -> (c(g), ρ̄_T(g)). Adjoin: the algebraic predecessor u of w
(J_3(u) = J_1(w), non-backtracking, the one reducing to 13 at 23), its sibling
parameters, the square roots defining the sibling twist comparisons, E[3],
E[7], Q(ζ_12), Q(√w). Primes with Frob_p in the class of Frob_23 satisfy
p ≡ 11 mod 12, a_p ≡ 0 mod 3, a_p ≡ 3 mod 7; reduction ordinary; Frob has
eigenvalues 1, -1 on E[3]; each oriented rational 3-isogeny edge has unique
rational forward continuation and predecessor, so the forward map is a
permutation and every edge is periodic; the rational predecessor of w is the
reduction of u, and its siblings carry the twist distinction. Then for a
positive-density set P of primes: if E'/Q non-CM, good reduction at p in P,
and E' is in the right residue (j(E') ≡ j(E) mod p, Astra's phrasing), then
Pi_{Sym^5} Griff^3(E'^5_Qbar)_Q is infinite-dimensional (Hensel-lift w mod p,
specialize, amplify along the periodic tower). Sieve: δ_p = (p-1)/(p^2(1 -
p^{-10})) ~ 1/p per prime, Σ_{p in P} δ_p = ∞, finite unions by CRT give
1 - ∏(1 - δ_p) -> 1. Proposed theorem: density-one set of E/Q by naive height
(also by j-height, local density 1/(p+1)) has infinite-dimensional Sym^5
Griffiths summand.
