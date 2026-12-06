# Red team: sym5-griffiths-density Appendix "The certificate at 23"

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). certificate.py replayed byte-identical; side checks in
/tmp/claude-1000/s/765354275704/scratchpad/cert/mine.py (not committed).

Overall: could not break it. Logically independent of companion Thm 3.2,
Lemma 3.3 (calibration), Lemma 3.7, Prop 3.9. The main body is not yet rewired
to use it.

1. Setup (twists, Π, Hochschild–Serre, Θ): holds with repair. Θ pairs with
   x̄^3ȳ^2 only: reads one of the two fixed coordinates of H^1(F_23, T/7) ≅ F_7^2
   (say so). "F^*x = x by uniqueness of lifts" wrong reason (lift not unique);
   correct: O^*F^*x = O^*x = 0, or F absolute Frobenius acts as 1 on
   H^*(-, F_7). Lemma cert-value: 3!2!D, 2·12/120 = 1/5; base-point correction
   vanishes. Sign conventions cannot cause cancellation.
2. Degree lemma: holds; proved here. deg ν = 4, deg ψ = 4 (Bertini char 0,
   five transversals). c_s c'_s = ±16, c_s ∈ ±{1,2,4,8,16}; γ_s^2 ∈ {1,2,4} just
   says γ_s is a 7-adic unit (nonzero squares mod 7); only 7 ∤ c_s load-bearing.
   Repair: allow negative c_s. a+b ≢ 0 for a, b ∈ {1,2,4}; marking swap gives
   c_3 = ±c_{-3} anyway. Consistent with companion γ = 2 (c_s = 4).
3. N_s = 5: holds. Replay byte-identical; ℓ solved directly: D(ℓ) = 5 on the
   solution line at both markings; 200 single-entry perturbations all
   inconsistent (discriminating); Lefschetz numbers recomputed by hand;
   triangle route valid on all of S_s (#R(F_23) = 21 odd); no r -> -r
   ambiguity (r single-valued off ℓ_0 by identity I1; node on ℓ_0) — closes the
   earlier open item. Wording: "twisted cubic" -> twisted form of the cubic
   threefold.
4. Hidden use of Thm 3.2: none.
5. Citations: Collino load-bearing (flag as essential; place it where H^1 mod 7
   is used); Beauville index two not load-bearing (Gram determinant 4 on ∧^2 of
   unimodular rank-10 symplectic lattice, or rank-45 I_0 mod 7) — demote to
   remark; SGA 4½ Cycle 2.3.8(ii) load-bearing but standard (any reference for
   cycle class vs transversal intersection); BLR §1.2 Prop 8 locator right;
   Bertini fine by name.
6. Replay reproduced exactly.

## Rewiring still needed in the main body
1 cor:loc23 cited nowhere outside the appendix. 2 cycles.tex §2.3 derives
eq:loc23 from imported eq:C23 via eq:detector (Thm 3.2(1), Step 7).
3 prop:certificate-23 still "Assume the certificate at 23", \imports{cert23},
\evidence{detector23}. 4 "Dependencies and trust boundary" paragraph still says
everything depends on the companion via certificate and calibration (contradicts
table row). 5 Table lists "Detector Λ_23 and its factorization" as an input.

After rewiring the paper depends on: companion §2 only (pencil, (2.1), Lemma
2.2, Def 2.3, Prop 2.4, Def 2.5, Prop 2.6, Def 2.7, Def 2.10, Prop 2.11); the
arguments of companion Prop 4.1(1), Prop 5.3; tower paper Prop 3.7, Lemma 3.8;
classical inputs (Altman–Kleiman, BLR, Clemens–Griffiths 11.19/13.1, Collino,
cycle class vs transversal pullback, Bertini); computer-checked
Prop cert-computation (one enumerator/evaluator code base, cross-checked
against the companion's).
