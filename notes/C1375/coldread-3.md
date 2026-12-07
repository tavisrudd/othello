# C1375 cold referee read 3 (Fable, fresh context), 2026-12-06

sym5-griffiths-density at 8fac54ce2 (39 pp). Recorded by the supervisor
(condensed; all comments kept). Replays pass (fast 32 s; detector 6m23s).
Reader's independent checks (scratch /tmp/claude-1000/s/765354275704/scratchpad/ref/:
la.py F_7 linear algebra; sm.sing Singular smoothness at ±3; velu.py Vélu for
φ_t, J_3, J_1) agree. Imports checked against tower (77a0596 and 0cab4b1) and
Selmer v0.6.0; classical pinpoints checked via the literature cache by a
delegated reader.

Recommendation: minor revision. No gap in any proof; Appendices B and C hold.

## Major
1 Self-containedness statement exact: add φ_t and the j-invariants to checked
  identities (Vélu); tower Prop 3.7 depends on Lemma B.7, tower Lemma 3.4 on φ_t;
  replace "the arguments are those of [26, §2]" by what differs (Lemmas B.3,
  B.5); pin the tower paper by released version (bib cites 77a0596, public head
  0cab4b1 = v0.4.0; Lemma 3.8 statement changed).
2 Lemma B.3/B.5 citations: prove equivariance directly (Gauss map canonical; a
  projectivity fixing every line fixes the cubic) instead of Roulleau Prop 12
  (proof skipped there); cite Clemens–Griffiths for the principal polarization
  of J(V) separately from Thm 11.19; Prop 13.1 transported through 11.19; why
  𝓔 is A_5-invariant.
3 Lemma 3.12: reproduce or import (tower Lemma 3.8's proof) the openness of the
  relative incidence locus and that the symmetric recipe sum is a morphism.
4 Computational trust: C.9(2),(4) and smoothness single implementation (reader
  confirmed independently) — add a second or say so; correct the sentence after
  Prop C.9 (solvability survives g -> g^{-1}, hg -> gh, scalar 2 -> 4 (N = 6),
  zeroed h_3 row (N_3 = 1); breaks only for h_5, h_2 changes); add negative
  controls the check detects.
5 Sources: Collino, Silverman App. A, Mumford at the source or precise statements.

## Minor
1 Prop 3.8: p >= 7 (J_1(5) undefined at p = 5). 2 "half of the other residues"
-> "ten of the twenty residues of each cycle". 3 θ^3+3θ^2-27θ-54 = (θ+6)(θ^2-3θ-9)
vanishes exactly at t = 0, 5 and δ_0 = -α: implied by w̄(w̄-5) ≠ 0. 4 Lemma 6.3:
add closed locus L_w = 0. 5 Proof Thm 1.1: reduction to a curve over Q via Thm
4.2's last assertion. 6 Lemma C.4/Rem C.5: integer lifts s = ±3 used. 7 Beauville
Prop 2 is the integral index-2 statement; rational isomorphism deduced. 8 BST
Thm 4.8 uses two primes, concludes over Q. 9 Rem 3.7: Sutherland Thm 7 assumes an
ordinary component avoiding j = 0, 1728. 10 §1 "key idea" grammar. 11 Lemma
5.2(1) axis pairs. 12 x clash (Thm 4.2/Lemma 3.2 vs App C). 13 Rem C.11, 2.9 keep
out of Table 1. 14 enumerate.py imports random: deterministic? 15 move z -> 2z
paragraph next to Lemma B.2.
Exposition: README mixes Unicode ℚ with bold Q — pick one; "Ergodis" in
verification README and enumerate.py docstring is unexplained jargon;
claim-ledger.md contains drafting directives (private; excluded from export —
confirm). Rename field B in Lemma 3.2 and ȳ of Cor C.2.
