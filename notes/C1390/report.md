# C1390 report: targets and upgrades for the arithmetic-amplification method

Date 2026-12-07. Fresh Fable sub-agent (claude-c1390); recorded by the
supervisor from its final message. Rankings are assessments, nothing here is
proved. No source read at full text (read depth listed below).
Small check committed: notes/C1390/bst-local-group-check.gp/.out (a2477ab55).

## 0. Findings that bind C1389 stage 0

1. Cadoret, Contemp. Math. 767 (cache `10.1090/conm/767/15406`), Cor. (4.4.2):
   for a smooth projective family over a curve over a finitely generated field
   of characteristic 0, specialization on the l-adic Abel-Jacobi graded piece
   (Q_l coefficients, modulo Lie-invariants) is injective for all but finitely
   many closed points of degree <= d, for every d. Inference (unchecked: her
   hypotheses (SS) and (I) of §3, Lemma 4.3): with Shnidman-Sweeting 2-adic
   nonvanishing and their Lemma 5.4, the C1389 candidate theorem follows at
   l = 2, with no mod-l torsor, no 2-adic -> Betti -> mod-l bridge (C1388 red
   team D1) and no gonality. The C1388 red team listed Cadoret as not cached;
   it is cached. SS 2612.00332 does not cite Cadoret.
2. Buhler-Schoen-Top 1997 (cache `10.1515/crll.1997.492.93`, image scan)
   treats the same S4 quartic family (Schoen, Asian J. Math. 2000, uses
   x^4+y^4+z^4+a(x^2y^2+y^2z^2+z^2x^2), a = t-2). Schoen quotes BST Table 9.2
   nonzero odd-l local classes (a,l,p) = (5,5,13), (1,7,29), (2/7,11,41),
   (5/2,13,43), (47,17,73). If the normalization matches, b_l != 0 at
   l = 5, 7, 11, 13, 17 (settles C1388 D7); unchecked. Check run: l divides
   #E_a(F_p) in all five triples.
3. Schoen 2000 is the function-field case of the full chain: Thm (1.2),
   CH^2(E^3)/l infinite over the algebraic closure of Q(a) for
   l in {5,7,11,13,17} (BST class, Bloch-Esnault, modular correspondences
   after Nori); Thm (0.1) for transcendental j.

Consequence: a nonvanishing-only cofinite paper is a short corollary. What
the method adds beyond Cadoret: amplification at algebraic points, explicit
l, mod-l statements.

## A. Targets (ranked)

| # | Target                                                                          | Mechanism / torsor                                                                                              | Certificate                                                | Amplification                                             | Novelty                                                                 | Blocking risk                                                                           |
|---|---------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|-----------------------------------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| 1 | dim Gr_1(E^3_Qbar)⊗Q = ∞ for all but finitely many j ∈ Q                         | S4-quartic Ceresa pulled back to E_t^3 (rational j -> Legendre t of degree <= 6); Sym^3E_t[l](-1) ⋊ SL_2(F_l)   | Chebotarev from the affine image; b_l from BST or Betti     | SS 2-isogeny towers + Nori twist lemma, crater return     | Known: 100% of Legendre t (SS); transcendental j mod l (Schoen). Cofinite in j not found | 2-power-level genus 0/1 avoiders; degree-6 gonality needs large l or Cadoret; SS may extend first |
| 2 | CH^2(E^3_Qbar)/l infinite for all but finitely many rational j ordinary at l, l in 5..17 | Row 1 + Bloch-Esnault + integral amplification                                                                  | BST Table 9.2, reverify                                    | Same, mod-l independence                                  | Over Qbar only Fermat cubic (Schoen 2002, Scavia 2307.05729); very general: Totaro, Diaz, Rosenschon-Srinivas | Bloch-Esnault hypotheses at l; l <= 17 vs gonality/image thresholds                     |
| 3 | Gr_1 of E1^2×E2 or E1×E2×E3 from D4 / V4 (Ciani) quartics                       | Ceresa component in Sym^2N1⊗N2 or N1⊗N2⊗N3; rank 6/8, SL_2×SL_2 or SL_2^3                                       | Untwisted shadows 4-torsion (ELS); BST-type or twisted      | Isogeny tower on one factor                               | Not searched                                                            | No explicit gonality (Cadoret only); base dim > 1 gives thin sets; generic nonvanishing unverified |
| 4 | Fano-surface cycles on other symmetric cubic-threefold pencils                  | Pieces of ∧^5H^3 other than Sym^5                                                                               | Fixed-line pipeline transfers                              | Only if J isogenous to a product of elliptic curves       | Fano normal function maximal rank generically (Fassina, Gao-Zhang)      | No candidate pencil identified                                                          |
| 5 | Explicit uniform cofinite nonvanishing for Hodge-generic families               | Torsor with explicit l; ∧^3 primitive, Sp_6, r = 14 < s = 21                                                    | ELS algorithm                                              | None                                                      | Nonvanishing itself is Cadoret (4.4.2)                                  | Only constants new; low value                                                           |

Blocked: other odd Sym^k (no cycle family; sym5-griffiths-density open
problem 5); Picard and bielliptic Picard (torsion, Laga-Shnidman); Heegner
cycles (CM fibres, Lilienfeldt). Row-1 reduction (mine, unproved): the
tower-stable certificate is not a computation: the local class at a
degree-one good prime depends only on the residue, residues along the crater
are periodic, the Galois-image criterion supplies the Frobenius element.

## B. Upgrades to the released sym5 papers (ranked)

| # | Upgrade                                                                            | Mechanism / first step                                                                                                          | Cost                               | Novelty                                         | Blocking risk                                                                            |
|---|------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|------------------------------------|-------------------------------------------------|------------------------------------------------------------------------------------------|
| 1 | Explicit coefficient prime in sym5-griffiths-exceptional Thm 1.1 (open problem 1)  | One nonzero local class mod l ≡ 3 mod 4, l >= 23 (23 or 31); search (p, residue) with l dividing N of rem:coefficient-primes, then one fixed-line computation over F_l | Minutes search; then (47,40)-scale | Own open problem                                | Appendix assumes p ≢ 1 mod l; (23,9), (47,40) unusable (eligible l: 7,11,61; 7,13,37,4597) |
| 2 | Test the eight level-3 avoider curves against Rouse-Sutherland-Zureick-Brown 3-adic images (open problem 2) | Project avoiders to level 9 or 27, compare with occurring images; GAP on committed generators                                 | Hours                              | "Not examined here" in the paper                | Obstruction may sit in sibling-sign coordinates                                          |
| 3 | Selmer / Beilinson-Bloch corollary with root-number check (density open problem 3) | Nonzero Bloch-Kato class for Sym^5 over Q(w); identify Artin twist, compute root number                                         | Days, PARI                         | Sym^3 analogue observed by SS                   | Root number +1 is a mystery to record                                                    |
| 4 | Number fields and bounded degree (open problem 4)                                  | Gonality ~ l^{3/2}; rerun level-3 search without complex conjugation constraint                                                 | Days                               | Open in the paper                               | Ninth avoider genus 0: infinite family                                                   |
| 5 | Remove the computer-assisted input at 23; compute the bad-prime set                | Normal-function singularity at cusp t = 0 (SS semistable criterion style)                                                       | Weeks, new geometry                | Open problem 1, second route                    | Class could vanish there                                                                 |

Already queued: C1380 (certificate (53,2)), C1385 (independent Sage recomputation).

## Literature (read depth)

- Cadoret, Contemp. Math. 767: partial (abstract, §1.1-1.4, §4.1.1, start
  §4.2, §4.4 Cor 4.4.1-4.4.2, Cor 5.2.1, 5.2.2, 5.2.4.1).
- Schoen, Asian J. Math. 4 (2000) 987-996: partial (§0, §1 to (1.4), table
  text, proof items (iii)-(iv)).
- Buhler-Schoen-Top, Crelle 492 (1997): secondary only.
- SS 2612.00336v1: partial (abstract, §1 opening, §13 complete); SS
  2612.00332v1: partial (Thm A, Cor C, §6.1-6.2 opening, one line of §7).
- ELS 2412.02015: partial (two BST passages). Totaro 1502.02071: intro.
  Keast-Kerr 1503.08355: abstract/intro. Fassina 2611.12276, Lilienfeldt
  2107.06731, Schreieder 2011.15047, Schoen MRL 7 (2000): abstract/first page.
  Scavia 2307.05729, Diaz 1707.00220: abstract (web, not cached).
  Rosenschon-Srinivas, Schoen 2002: secondary via Totaro.
- Not consulted: Rouse-Sutherland-Zureick-Brown, Rouse-Zureick-Brown,
  Bloch-Esnault.
- Six standard web searches; forward citations, zbMATH, MathSciNet NOT
  COVERED. Every novelty entry is provisional.

## Recommendation

Next card: "E^3: infinite-dimensional Griffiths group, and infinite Chow group
mod l, for all but finitely many rational j" (targets 1-2), with C1389 folded
in as its first chapter or reduced to a short note. First steps: BST at full
text (OCR or re-fetch) and verify Table 9.2 / Thm 4.8 against C1389's
normalization; check Cadoret (SS), (I) for the S4 family; three-service
forward-citation check on both SS preprints; small exact search of the
2-power-level and sign group for crater-return/sign avoiders (decides cofinite
vs cofinite outside explicit genus-0 families). In parallel, upgrades 1 and 2
are cheap and independent.
