# C1374 cold referee read 3 (Fable, fresh context), 2026-12-06

Manuscript at 8d61ae97a (retitled). Recorded by the supervisor (condensed; all
major and minor comments kept). No error found; every proof checked line by
line; package replayed; companion K1 at 23 (all four markings) and seven other
companion programs replayed byte-identical (Sage 10.9); curve data, model
identities, incidence polynomial, smoothness at ±3, transport to (0,6) and the
sibling counts re-derived independently; Nizioł Thm 3.2 hypotheses verified
from an author copy.

Recommendation: major revision, acceptance contingent on the companion's §3
being refereed. Required: M1(a), M3, M4, M5; strongly recommended: M2, title
and abstract.

## Major
M1 Companion dependence: (a) keep the theorem conditional and put the
   conditional structure into the abstract (README lede has "The main theorem
   states this nonvanishing as its one hypothesis"; abstract does not);
   (b) record free corroboration: both raw rows satisfy r1+3r2+3r3+3r4 ≡ 0, and
   the detector vanishes on A at 23; (c) say whether a second, logically
   independent certificate is feasible.
M2 The package does not replay the computation the theorem depends on: ship a
   pinned replay of K1 at 23 + detector_rows (or equivalent) so replay.sh
   covers the hypothesis; anchor SHA256SUMS externally (digest in paper or
   Zenodo record).
M3 Lemma 3.8 generic/special-fibre bridge: (i) recipe sums ρ_s over an unordered
   pair of points of D_s (étale double cover of 𝒰): say why it descends;
   (ii) ρ_s given on chart L_z = 1; incidence open does not exclude Q_0 points
   with L_z = 0 or r = 0: shrink 𝒰 or note D_s smooth proper over Z_23 so ρ_s
   extends; (iii) justify openness of "meets exactly one residual line".
   Alternative: two-dimensional regular base (23-adic disc of markings around
   ±3) + Weil extension theorem (BLR §4.4).
M4 Redundant hypotheses in Def 2.1: a_s^2 + 3a_s + 9 = 9(s^2+3)/(s-1)^2 (same as
   s^2 ≠ -3); disc Φ_s = c·(s-1)^8 (s^2+27)^2 (s^2-5)^4/(s^2+3)^6 and
   Φ_s(0) = (4/9) s (s-1)^2 (s^2-5)/(s^2+3)^3 (reader's computation), so
   "Φ_s separable, nonzero constant term" follows from t(t+27)(t-5) ≠ 0,
   s ≠ 1, s^2 ≠ -3 — removes the imported computer assertion for D_s; cubic
   smoothness and incidence open remain the only computer-assisted parts.
M5 Depths not ≡ 0 mod 3: β_n defined only for multiples of 3; admissibility
   proved only at residue 9; Questions and post-theorem remark speak of β_n for
   n ≢ 0: prove admissibility or phrase conditionally.

## Minor (file:line)
1 tex:31,62 Cremona + LMFDB labels for E and E'. 2 tex:161–163, independence
253–257: S–S non-applicability must consider Qbar-isogenous curves (twists of
176c1/c2; only 3-isogeny, preserves 2-division field). 3 tex:126–135: A and B
independent (companion Prop 5.3), so Q^2 ⊕ ⊕U_{3j} embeds (free strengthening).
4 tex:181–183 "curve at the root of the tower" -> E'. 5 tex:220–246 shorten
Dependencies. 6 tex:300–302 L local vs number field. 7 tex:331–337 move
paragraph. 8 tex:339–397 add Besser, Burungale, B. Harris, mod-ℓ results
(Schoen 2002, Rosenschon–Srinivas, Totaro); BST numbers 76, 11 unverified.
9 tex:463–465 "by hand" -> "by a short independent computation". 10
imported-geometry:25,64 one symbol for a_s = θ; dictionary with companion's
(t, s, z). 11 imported-geometry:97–112 state added conditions before the
citation. 12 imported-geometry:256–258 eligibility makes R(F_p)[7] cyclic of
order 7. 13 local-classes:82–85 Lemma 3.4 fully proved here: drop import tag or
add family paper to Table 1. 14 local-classes:183–186 residue 1: "no model" not
"no smooth special fibre". 15 local-classes:195–197 "geometrically connected"
unused. 16 tower:24–26 abscissae in F_13. 17 tower:59–61 modern LMFDB label.
18 tower:63–74 conjugates: Galois invariance / isogenous to non-CM E. 19
tower:141–143 admissibility only n ≡ 0 mod 3. 20 two matrices named u. 21
tower:336–339 Fr semisimple mod 3. 22 independence:38–45 closer to Clifford.
23 independence:167–191 N clash. 24 independence:232–242 Beilinson–Bloch
remark. 25 independence:413–426 L-function normalization (s <-> 6-s). 26 refs:
Stacks, NekovarNiziol uncited. 27 README: Sage version and companion K1 commands.
28 verification: stray __pycache__; make check with -B.

## Title
Reader: "Symmetric-Fifth Griffiths Group of an Elliptic Curve" is loose; suggests
"...in the Symmetric-Fifth Part of the Griffiths Group of the Fifth Power of an
Elliptic Curve". (Title approved by Tavis 2026-12-06; flag only.)
