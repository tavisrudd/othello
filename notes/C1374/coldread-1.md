# C1374 cold referee read 1 (Fable, fresh context), 2026-12-06

Manuscript at 7cca1ee83. Recorded by the supervisor (condensed; all comments kept).
Reader read the full manuscript, verification package (replay passes, 0.2 s),
companion sym5-fano-selmer Sections 2–3 in full and cited parts of 4, 5, 7; did
not read notes/ or git history. Replayed companion programs detector_rows,
reciprocal_pair, twist_fixed_lines, frobenius-intersection with SageMath 10.9:
byte-identical to archived outputs. Recomputed all finite inputs independently.

Recommendation: major revision. "The new mathematics is correct as far as I can
check, and I checked every proof and recomputed every finite input."

## Significance
New: infinite dimensionality of the Sym^5 summand for a non-CM curve; exact
Galois-module structure (irreducible Ind of dimension 3^n); exact field of
definition of a Griffiths class (no known precedent for the last two); the
Frobenius-trace separation. Standard: Hodge argument, torsion-freeness, local
H^1, spreading out, Hauptmodul, Mackey/Clifford. Borrowed: tower + quadratic
characters idea of Shnidman–Sweeting (acknowledged). Limits: one curve, one
prime, depths ≡ 0 mod 3; nonvanishing imported from unrefereed computer-assisted
companion; title advertises the weaker statement.
Unverified (no network): S–S theorem numbers; Lilienfeldt vs
Bertolini–Darmon–Lilienfeldt–Prasanna attribution. Missing: Buhler–Schoen–Top;
reference for Griff over Qbar -> Griff over C; Mackey/Clifford.

## Correctness
All proofs checked line by line, no error (Lemmas 3.1–3.4, Prop 3.7, Lemma 3.8,
Prop 4.1 recomputed, Lemmas 4.2–4.5, 5.1, 5.2, Thm 1.1, Lemma 5.4, Cors 5.5–5.7).
Imports checked against exact companion text (list in report). Caveats:
companion Prop. 2.4 does not list "nonzero scalars"/"nonempty incidence open" as
hypotheses (added here, misattributed); companion checkout has no version tag.
Not refereed: companion Thm 3.2(3).

## Exposition
Dependency table exemplary. Abstract/README: "a Frobenius element at 23 that
fixes every path" should be "a power of a Frobenius element"; "detector theorem"
undefined in abstract. Title no longer describes main theorem; suggested
"Induced Galois representations in the symmetric-fifth Griffiths group of the
fifth power of an elliptic curve". Notation overloaded (η, τ, σ, U, D, M, L, F,
P, B, H; z vs t).

## Major comments
1. Dependence on the unrefereed companion (Table 1, eq. 2.14). Suggest a second
   tower at p = 653 where Λ_653(cl B) ≠ 0 for independent nonvanishing.
2. Retitle; one early paragraph on what was known for Griff^3(E^5) via E^3,
   that nothing was known for this curve, and what is new.
3. Remark 5.8 -> unconditional proposition: z_n in H^1_f(K_n, V_E ⊗ ε_n). For
   v ∤ 7, H^1(K_{n,v}, V ⊗ ε) = 0 (companion Prop 4.1(1) argument); for v | 7,
   restriction to F_{n,w} is a cycle class with smooth projective model, Nizioł
   gives H^1_f, which descends (corestriction). Restate as H^1_f(K_n,
   Sym^5 V_7(E^{Δ_n})(-2)) ≠ 0, z_n the AJ class of a K_n-rational cycle on the
   twist (E^{Δ_n})^5; L-function L(Sym^5 E^{Δ_n}/K_n, s). Current remark
   inconsistent with §3 opening.
4. Lemma 4.5: (a) ε_n(η) = 1 automatic (even power of an element of
   Gal(L_n/K_n)); (b) siblings 9 ± 6i (depth ≡ 2 mod 3) also have 493 points,
   trace 37, so Lemma 4.5 and Cor 5.7 hold for n ≡ 2 mod 3; siblings 1 ± 7i
   (depth ≡ 1) have 567 points, trace -37, no separation — state this;
   (c) "Why only depths divisible by three" overstates: at residue 1 local group
   nonzero and the method is silent; at 13 vanishing is the unramified twist.
   Say "the method reaches only…".
5. Explicit transport fields: twist factor δ(z) = 9(5z-729)/(z^2(z-5)) unused;
   Δ_n a product of explicit d_m(t_m, t_{m+1}); give g_w(X), K_1, Δ_1 at least;
   could make F_3 explicit and settle Cor 5.7 (is ∏_a ε_n^{τ^a} trivial on N_n?).
6. Lemma 2.2 (transport): proved only on geometric cohomology; fix (commute in
   CH ⊗ Z_(7) up to deg-ψ torsion) or note it is unnecessary since β_n has Π.
7. Lemma 5.2: cite Mackey/Clifford (Serre, Linear Representations §7.4, §8.1).

## Minor comments
1. §2.1: say the two extra hypotheses are added here.
2. Abstract/README: "power of a Frobenius element".
3. ψ_n: φ̂_w ∘ q̂_{n+1} factors through [3]; dual E'/C_{n+1} -> E'/C_w more natural.
4. "Each t_n is integral" -> P_n-integral.
5. Prop 4.1: (13+1+4)/9 is det(F-1)/9; name E' and its label in §1.
6. Lemma 3.4 is global but sits in "Local classes"; eta-quotient definition unused.
7. Thm 1.1(2): "rational Griffiths class"; line Q·β_n has stabilizer G_{K_n}.
8. Base change proof: arrange fibres of C_i geometrically connected.
9. §5.1: quote S–S's exact hypothesis.
10. Appendix A vs verification/README.md: align (README describes unused checks).
11. Lemma 3.8: Φ_s separable needs unit leading coefficient.
12. Pin companion by commit/hash as well as DOI.
13. Unify z and t; relieve notation clashes.
14. Cor 5.6: define U_{n,7}.

## Directions (ranked)
1. Unconditional Selmer statement (major 3) + root-number parity test of
   L(Sym^5 E^{Δ_n}/K_n, s); framing for Iwasawa audience.
2. Normal-function viewpoint: t -> X_t over a double cover of Y_0(3); β_n are
   values on a 3-power Hecke orbit; with Kerr–Tayou / Gao–Zhang aim at
   nonvanishing at all but finitely many points of bounded degree (all depths,
   every non-CM E over Qbar, 100% statements).
3. Explicit Δ_n (major 5).
4. Amplification lemma as a standalone tool for any ℓ-isogeny tree with open
   image; apply to Shnidman–Sweeting classes (p = 2) and Heegner-type cycles;
   short note "Galois-module structure of Hecke-orbit cycle classes".
5. More primes and both cycles: towers at 653 (B) and 97 (A); A gives the
   Fricke direction, whole 3-isogeny tree, full Hecke-orbit module.
6. Other isogeny degrees: T_ℓ-orbits on Y_0(3), modules of dimension ℓ^n.
7. Other odd symmetric powers: Sym^3 via item 4; Sym^7+ needs new cycles.
8. Framing: lead with exact Galois-module structure and field of definition;
   analogy to Heegner points in towers; incidence formulas to an appendix.
