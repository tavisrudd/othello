# C1393 preliminary note: Fable referee report (2026-12-07)

Recorded by the supervisor (condensed from the sub-agent's final message;
every defect and verdict kept). Target: notes/C1393/prelim/c1393-prelim.tex
and notes/C1393/bundle/. Replay OK; note compiles (6 pp).

## Verdict
No blocking defect. Not stampable as is; stampable after fixes M1-M3 and
minors. After the fixes, a fresh cold read of Steps 2-5 is warranted (too
compressed to certify line by line).

## Assessment
Architecture sound. Prop 2.5 (admissible Frobenius => periodic residue)
correct (step map S_p -> S_p well defined; injective by canonical eigenlines).
Lemma 2.1 (Landen), 2.3 (Hensel), Cor 2.7, Prop 2.8, Cor 1.3 correct; Lemma
2.6 verified by explicit halving but printed proof too terse. Step 1:
Schoen Prop 3.1 cited accurately; Ξ_47 -> x_49 sound up to nonzero rationals
and isogeny (Hodge-Tate argument for translates; Σ_*Δ_e = 3(C_e - [-1]_*C_e)
rationally); Cadoret Cor 4.4.2 used correctly (V^Lie = 0). Step 2 correct in
substance: Sah + Nakayama; intersection with the 2-division field lies in
K0(μ_17^∞) (not linearly disjoint, and need not be); rescued by choosing d in
diag(1,d) to match the 2-adic element on the intersection; the local class on
the eigenvalue-one line is nonzero for every d. Not written out. Step 3
correct for a single prime. Step 4 correct. Step 5 norm identity verified;
Remark 3.1 correct. T2 degree bookkeeping correct (points of B over t0 have
degree <= 6·deg(B/T)); Cadoret applies to a span of R classes; logic sound
conditional on M1 at t = 49.

## Positioning (section 2 of the report)
1. Say sharply: SS Thm 13.2 / Rem 13.6 concern rational Legendre t (2-adic
   image exactly Γ(2)); j with a rational Legendre parameter are thin in the
   j-line, so "100% of t" says nothing about 100% of j.
2. Unstated by-product: Step 1 gives x_t non-torsion for all but finitely
   many t of bounded degree (bounded-degree case of Conj 7.1 of 2612.00332;
   upgrades their Thm B / Cor C to all but finitely many, rank >= 1).
3. Unstated explicit example: at t = 49 nothing ineffective is used (Schoen
   base class; (W) at p' = 19), so j = 13027640977/21609 has
   infinite-dimensional Griffiths group modulo imports and M1; 49 is a
   square so SS hypothesis (b) fails there: looks new.
4. Cor 1.4 certifies no named j (Φ ineffective); say so.
5. Position against Schoen's transcendental-j Thm 0.1.
6. Missing citations (referee's recollection, unchecked): Totaro (Annals
   2016), Rosenschon-Srinivas, Gao-Zhang, Kerr-Tayou/Hain, Ellenberg-Logan-
   Srinivasan (closest methodological precursor), Bloch and BST on
   Griff(E^3) and L(Sym^3).
7. Proofs give degree <= d for t0, not only rational j: add a remark.

## Defects
Major
- M1. Steps 3/5 and the T2 base point: at a non-quadratic step √t_n ∈ K_n is
  one global choice; its reductions at the non-vanishing prime p0 and the
  (W) prime p' are fixed up to a common sign, and the two cycles may demand
  opposite signs. Live at t = 49 (K_1 = Q; at p' = 19 the cycle forces
  √49 ≡ +7). Equivalently the two Frobenius eigenlines must lie in one orbit
  of the 2-adic image on lines ≡ P1. Suggested repair: choose p0 after p',
  adding to the Step 2 Chebotarev condition that the P1-eigenline of
  Frobenius agrees with the p'-eigenline mod 2^{k+1} (admissible elements
  exist in Γ(2^k); compatible with the 17-adic conditions). Affects T1, T2.
- M2. Title and Boundaries: thinness of Ω (the (W)-failure set) not proved;
  the Boundaries claim follows from Prop 2.8 + Lemma 2.3, not Cor 1.3 (which
  needs −1 ∉ W0). Prove it (incl. non-generic 2-adic images) or retitle.
- M3. Imports: "[Lemma 4.1, SS-families]" wrong in three places (should be
  Lemma 5.1); Lemmas 3.4/5.4 cited for a Griff(E^3) statement they do not
  make (it follows from the note's own Hodge-Tate argument); twist d = 4 − t
  never stated; E_t undefined; Schoen's E_a conflated with E'_t (it is
  2-isogenous to a twist).
Minor
- m1 abstract omits −1 ∉ W0; "we prove" vs conditional status; lead with T2,
  then T1, then the explicit j(49).
- m2 Def 2.2 admits scalars; openness claim in Prop 2.8 false as stated
  (require distinct eigenvalues).
- m3 Step 2: write out the choice of d, the cyclotomic-intersection
  compatibility, the local-class sentence (unparseable now); e+1 suffices.
- m4 Step 3: at non-quadratic steps the sign of √t_n, not the prime, is
  chosen.
- m5 T2: Φ_R omits CM j and boundary points; field of definition and
  geometric connectedness of B; undefined, clashing "T".
- m6 Cor 1.4: state it certifies no named j; state the Hensel / degree-one
  prime step linking the mod-p search to (W).
- m7 State j(E'_49) example and the rank >= 1 by-product; bounded-degree
  remark.
- m8 Literature additions (above).
- m9 Lemma 2.6 proof too terse; Prop 2.8 unused non-CM hypothesis; x_t field
  notation; ι_e, Σ, Δ_e undefined.
- m10 Labels print as theorem names (\begin{theorem}[thm:main]); p' used for
  both the prime of K0 and the rational prime.
- m11 Imports list should mark what was not independently verified (Nori
  Prop 1; BST Thm 4.8 as read by Schoen).

## Imports checked by the referee
Cadoret Cor 4.4.2 and §4.2-4.4: matches. Schoen Thm 0.1, (1.1)-(1.5), Prop
3.1(i)-(v): matches. BST Table 9.2 row a = 47, N_E = 3·5^2·7, (p,l) = (73,17)
read from the page-128 image; BST Thm 4.8, §§3-5 not checked. SS 2612.00336
Thm 13.2, Lemmas 13.3-13.5, Rem 13.6, Thm C: matches. SS 2612.00332 Lemmas
3.4, 5.1, 5.3, 5.4: checked; Lemma 4.1 mis-cited. Nori 1989 Prop 1: not
cached, not checked. Sah, Serre, mod-17 finiteness, AJ/specialisation
compatibility: standard, unchecked.
