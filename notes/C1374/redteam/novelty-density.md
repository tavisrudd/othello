# Red team: novelty, density, overclaiming (claims A–F, hostile-referee read)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed). Evidence
levels: Shnidman–Sweeting read from cached arXiv:2612.00336 (Thm C, §13, Rem
13.6); Ellenberg–Logan–Srinivasan from a web-search summary; all other
attributions from memory, to be source-checked before manuscript use.

## 1. Novelty
- Not pre-empted (found): infinite-dimensional Sym^5 summand for a positive
  proportion of all E/Q.
- Pre-empted by S–S (Thm C = 13.2): first fixed non-CM elliptic power over Qbar
  with infinite-dimensional Griffiths group (E^3, Ceresa/Sym^3 piece), the
  2-isogeny tower with quadratic-twist eigenspaces, 100% within their family
  (full rational 2-torsion, density zero among all E/Q). S–S §13 remark: similar
  argument over number fields, plausibly most E/Q for Sym^3 (remark, not
  theorem). So restrict any novelty sentence to r = 5; claim F's "every odd r" is
  essentially done at r = 3.
- Generic results (Griffiths, Clemens, Voisin, Ceresa, Nori, Bardelli,
  Colombo–Pirola, Fakhruddin), single classes (Bloch, Harris, Zelinsky,
  Eskandari–Murty, Kerr–Li–Qiu–Yang, Laga–Shnidman), CM/Heegner line (Schoen,
  Besser, BDP, BDLP, Lilienfeldt), triple products/Ceresa (Gross–Schoen etc.):
  no pre-emption of the Sym^5 statement. Nori's isogeny/eigenspace device is the
  method's ancestor.
- Missing ancestors a referee will name: Buhler–Schoen–Top 1997 (Crelle 492;
  1-cycles on E^3 vs L(Sym^3 E,s)); Schoen 1995 (cycle class over finite fields);
  Ellenberg–Logan–Srinivasan arXiv:2412.02015 (Frobenius pairing certifies Ceresa
  classes, same idea as the detector).
- Amplification lemma is Clifford/Mackey (Serre, Linear Representations §8.2);
  cite as such. Exact Ind ε_n and field F_n are clean packaging.
- Gate: MathSciNet and forward citations still open per the audit.

## 2. Density
- 66/529 replayed (three j-values 12, 15, 21 mod 23, 22 pairs each).
- Provable: among minimal (A,B) ordered by max(4|A|^3, 27B^2), proportion with
  good reduction at 23 and a_23 = ±3 is 66·23^8/(23^10 - 1) ≈ 0.124764. Write
  "12.48%", not "1/8". Refs to verify: Brumer 1992 Lemma 4.3, Cremona–Sadek.
- Exactly 1/8 by j-height: condition is "j reduces to one of 3 of the 24 points
  of P^1(F_23)" (Qbar-invariant).
- Non-CM automatic over Q (Q(√-83), h = 3).
- Conductor/discriminant orderings not provable.

## 3. Overclaiming and dependency
- Everything rests on one finite-field value: cl(X̄_9) ≠ 0 in
  H^1(F_23, Sym^5 T_7(R_9)(-2)), a group ≅ (Z/7)^2 (corrected 2026-12-06: two-dimensional, see notes/C1375/redteam-astra-what-forces.md); the detector reads one coordinate.
  Imported from the unrefereed companion via a calibrated computer-assisted
  detector, not replayed here. A nonzero residue mod 7 is not self-certifying.
- Wording: name the input ("certificate at 23"), say "computer-assisted" in the
  abstract sentence for the density result.
- Controls: replay the 23 computation here with a second implementation;
  detector on a known-trivial cycle; linearity/transport checks; L-value
  prediction for t ≡ 9 in Q: Bloch–Kato predicts L(Sym^5 R_t, 3) = 0 (order >= 2
  where root number +1). Check root numbers and numerical vanishing for several t.
- Density one not reachable by this mechanism: regulator prime 7 needs
  a ≡ 3 mod 7 at 23; the Frobenius-squared trick needs p ≡ 2 mod 3, 3 | a_p, so
  12.5% is the maximum at 23. Each (p, ±a) class needs its own nonzero class and
  sibling sign (coin flip heuristically). Finitely many certificates give
  1 - ∏(1 - δ_i) < 1; "density >= 1 - ε" is a computational programme.
  Keep F a remark; no "density one" in abstract or introduction.

## 4. Weakest links
1. The single certificate at 23 (non-self-certifying mod-7 residue, imported,
   computer-assisted, stakes raised to 1/8 of curves with no second input).
   Remedy before C becomes headline: independent computation of cl(X̄_9) or a
   second certified (p, a), plus the L-value control.
2. Sign luck: the sibling separation (37 vs -37) is a per-prime computed fact
   with no structural proof; say so.

## Recommended actions
1. Independent replay of the 23 certificate in this package; trivial-cycle and
   L-value controls.
2. Write C with the explicit quartic lift; drop non-CM; density as
   66·23^8/(23^10 - 1) by (A,B) height and 1/8 by j-height.
3. Add Buhler–Schoen–Top, Schoen 1995, Ellenberg–Logan–Srinivasan; cite
   Clifford/Mackey.
4. Novelty sentence only for Sym^5, gated on MathSciNet/forward-citation closure.
5. "Density one" as a remark stating the mod-7, mod-3 and sibling-sign limits.
