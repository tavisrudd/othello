# C1379 report: conjugate-marking certificates in sym5-griffiths-density

Worker: Claude sub-agent (claude-c1379), 2026-12-06; recorded by the supervisor
(sub-agents may not write report files). Commit f480dbe56.

## Changes to the paper
1. Good residue (`def:good-residue`): conditions on both roots ±s̄ of X²−w̄ in
   F_{p²}; "s̄² ≠ −3" became "w̄+3 ≠ 0"; markings rational or conjugate;
   X̄_w̄ = ½ tr Z̄_s̄ (½ π_* Z̄_s̄ for conjugate markings).
2. New `lem:integral-model`: scheme-theoretic steps of the old return-lemma
   proof over any DVR with residue characteristic 0 or ≥ 5.
3. Return lemma (`lem:return`): statement unchanged; proof over Z_p or Z_{p²};
   conjugate case by restriction to Q_{p²} and injectivity of restriction
   (`lem:local-h1`), the C1378 audit §3.2 argument; no corestriction.
4. New `lem:fano-triangle`: f_ij + f_jl + f_li = O even when #R(F_p) is even;
   proved at the generic member Q(s) (R_t(Q(s))[2] = 0 since #R_9(F_23) = 21
   is odd), then specialized.
5. Appendix C ("Local classes at good residues"): any p ≢ 1 mod 7 with
   7 | #R(F_p); base-point repair (p ≡ −1 mod 7 allowed); trace formula
   Θ([X̄_w̄]) = ½ Θ_{k₂}([Z̄_s̄]); `lem:cert-swap`
   f^(s)_ab∘γ = −f^(−s)_{γ⁻¹a,γ⁻¹b} for γ ∉ A₅ (one sign for the odd coset,
   fixed at 23 via det(εA) = −ε and −1 a non-square mod 7);
   `lem:cert-fixed-odd`; `prop:cert-computation-47`, `thm:cert47`:
   Θ([X̄₄₀]) = 5γ² ≠ 0.
6. §5: `prop:certificate-47` ((47,40) certificate; cycle 40→33→43→29→31→23,
   period 6, predecessor 23, siblings 8±2i with 2152 points);
   `rem:square-class` (a square-residue certificate never reaches
   j − 1728 ∈ −3Q^{×2}).
7. Abstract, README second paragraph, intro, dependencies, limits, open
   problems (two new), evidence appendix, claim ledger (C1, C2, C5 updated;
   C11–C13 added), claim map. Bold README lede unchanged.

## Extended explicit theorem (`thm:explicit`)
E without CM over a number field F, v a place with j(E) v-integral, and either
F_v = Q₂₃ with j(E) mod v ∈ {12, 15, 21}, or F_v = Q₄₇ with
j(E) mod v ∈ {12, 15, 19, 24, 27, 41}. Then Π Griff³(E⁵) is
infinite-dimensional over Q̄ and C. Over Q: good reduction at 47 gives
a₄₇ = ±6, density δ₄₇ = 276·47⁸/(47¹⁰−1) = 0.12494…; among rational j each
prime has density 1/8 and the union 15/64; every j = 1728 − 3v² with v integral
at 47 and v ≡ ±2, ±12, ±14, ±15, ±17, ±22 mod 47 qualifies. Nothing claimed for
the rest of the family (open problem).

## Proved / imported / computed
- Proved in paper: items 2–6 above and the j = 1728 − 3v² part.
- Imported: as before; sym5-griffiths-tower Prop 3.7 now also applied over
  Z_{47²} (henselian DVR, finite residue field — within its hypotheses).
- Computed: bundle `verification/conjugate-47/` (evidence `arith47`,
  `certificate47`), two programs per finite statement: PARI `conjcert.gp` +
  `la.py` vs NumPy `conj.py` + `la_odd.py` (points agree; χ-values and N
  agree up to the unit 6 = −1); `arith47.py` vs PARI `conditions.gp`;
  Singular vs SymPy smoothness.
- Consistency checks only: swap relation at 32,657 fixed lines; Lefschetz
  counts (2545 for the 4-cycle class, wrong sign would give 1969); the other
  root −s̄ gives the same points and N.
- Tools: Ergodis cannot express finite-field elliptic arithmetic, line
  geometry or standard bases (as found in C1378); C1377/C1378 programs reused.
  PARI/GP added to the paper's `detector` dev shell (same pinned nixpkgs).

## Gates
| Command                 | Result                                                              |
|-------------------------|---------------------------------------------------------------------|
| `make manuscript`       | clean, 47 pages                                                     |
| `make release-check`    | pass (worker; supervisor rerun exit 0, PDF SHA-256 face23bf…d356)  |
| `make detector-check`   | pass (worker, ~8 min)                                               |
| process-word grep       | clean except the required "drafting" in the AI disclosure          |
| SHA256SUMS, arith47     | supervisor: manifest OK; `arith47.py --check` verified              |

## Mystery ledger (ej + tt)
- Settled: sign and constant of the swap relation; triangle relation for even
  #R(F_p); p ≢ −1 mod 7 not needed.
- Open, not relied on: smoothness of V_s from the scalar conditions (kept as
  an explicit hypothesis).
- Open, not in paper: N = 0 at (47,29); r₂ = κ·r₄ relation from the audit.
- Open, stated in paper: whether every non-CM j = 1728 − 3v² is reached by
  some certificate; whether Chebotarev runs from cl(X_t) with t ≡ 40 mod 47.
- Not done: certificate (53,2) would cover the whole 53-cycle ((53,35) is on
  the same cycle); cheap but changes the explicit theorem again — Tavis's call.

## Next
Fresh Fable cold read of the revised paper; then response round if needed;
export (v0.5.0) after Tavis's go-ahead.
