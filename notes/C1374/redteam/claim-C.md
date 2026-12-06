# Red team: claim C (reduction-isogeny theorem)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, all verdicts
kept). Scratch computation: /tmp/claude-1000/s/765354275704/scratchpad/c.py
(not committed; facts below to be re-derived in a committed bundle before any
paper use).

Verdict: holds with repairs, conditional on A and B. No broken step.

## Computed facts over F_23
- Trace-3 class: j in {12, 21, 15}, 11 (A,B) each, 33 total; 33 for trace -3;
  h(-83) = 3.
- Root models: R_9 j=12 (21 pts), R_1 j=21 (21), R_13 j=15 (27, the twist).
  Quotient models: E_9 j=15 (21), E_1 j=12, E_13 j=21. 3-isogeny cycle
  12 -> 21 -> 15 -> 12 covers the class.
- J_3(t) = 12 has F_23-roots t = 9 (simple) and t = 16 (root model trace -3).

## Sub-claims
1. Twist to a_23 = 3: holds (twist by -1 or 5 unramified at 23); necessary,
   since the trace -3 model has H^1(Q_23,T) = 0.
2. Isogeny class: holds, sharpen: Ebar -> R_9 can be taken of degree 1 or 3,
   F_23-rational. Degree prime to 7 automatically.
3. Lifting the kernel: holds. C ⊂ E[3] G_{Q_23}-stable; K = Q(C) of degree
   <= 4 with a place v, K_v = Q_23 exactly. K generally not Q, not Galois.
4. Obtaining t: holds with repair. Define t as the Hensel root ≡ 9 of
   (t+27)(t+3)^3 - j(E_1) t = 0. K' = K(t), K'_v = Q_23, t a v-unit; R_t a
   quadratic twist of E_1 over K', trivial at v. "Lift the order-3 subgroup"
   is ambiguous: the wrong subgroup gives t ≡ 16 (trace -3, nothing proved);
   the coarse coordinate of (E_1, C') is 729/t ≡ 12. Tower root E' = E_t over K'
   (j ≡ 15, trace 3); orientation 15 -> 12 -> 21 -> 15 matches residues 9, 1, 13.
5. Feeding into B: holds given B. Prop. level and lem:torsion-free are
   176c2-specific; C needs Serre over K' (c depends on E) and claim A, so
   n >= 2. The trivial summand (base class X_t) is not obtained (m = 1). Module
   structure only for G_{K_c}, no G_Q structure or explicit degrees. Fix the
   exponent of eta against tower.tex's order-3^{n+1} indexing.
6. Transfer by isogeny: holds rationally. Pi commutes with psi_* only in
   CH ⊗ Q; add a sentence, or push cycles to E^5 directly by psi of 3-power
   degree and run AJ in H^1(L, T_E).
7. "No rational 3-isogeny needed": holds.

## Hidden conditions and overstatements
- Non-CM is redundant over Q: a_23 = ±3 forces Q(√-83), class number 3.
- Natural generalisation: E over a number field F, place v with F_v = Q_23,
  good reduction, a_v = ±3, non-CM (needed there: CM by O_{-83} lands in class).
- Trace ±3 is not a free parameter: tied to the single detector value at
  residue 9, 7 | 21 and the 3-cycle returning to 9.
- Headline: infinite dimension of the Pi-summand through G_{K_c}-irreducibles
  of dimension 3^n, n ≡ -c mod 3, n >= 2; no "exact G_Q structure" language.
