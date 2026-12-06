# C1375 cold referee read 2 (Fable, fresh context), 2026-12-06

sym5-griffiths-density at 8e48c6835 (before the retitle and abstract rewrite).
Recorded by the supervisor (condensed; all comments kept). Fast replay 15.5 s
and detector-check 6m17s pass; independent recomputation of traces, cycle,
siblings, J_1 values, Legendre symbol at 23, CM residues, 653 data, and the
mod-19 irreducibility; hand checks of Lefschetz numbers and identities; imports
checked against sym5-fano-selmer §2, Def 3.1, Thm 3.2, Lemmas 3.3–3.5, Remark
3.6, Prop 3.9, Prop 5.3 and sym5-griffiths-tower Lemmas 3.2, 3.4, 3.8, Prop 3.7.
Shnidman–Sweeting and ELS quotations verified on the web.

Recommendation: accept after minor revision. No gap affecting any theorem.
Appendix B independence of the detector theorem holds as logical dependence.

## Residual imports of Appendix B (reader)
1 Selmer §2 essential: display (1) W⊗U, Prop 2.4(1)–(2) (ℓ-adic, char 0; used in
Betti/Z_7 form, unremarked), §2.3 formulas for ρ_s, Φ_s. 2 Tower Prop 3.7 and the
argument of Lemma 3.8 (no detector; its smoothness import replaced by
smoothness.py). 3 Appendix B re-derives Steps 1–6 of the companion's proof with
the same objects; a conceptual error in the shared skeleton would be shared;
independent: normalization (Lemma B.4) and no graph functional. 4 Enumeration of
fixed lines has one implementation here; replication is agreement with the
companion's published rows (other code, not run by reader); strong internal
checks.

## Major
1 Selmer §2 load-bearing and unrefereed: reproduce needed statements with proofs
  (display (1), Prop 2.4, §2.3 recipe) as an appendix (~4 pp), or condition
  acceptance; state the exact version checked.
2 Replace "uses neither the detector theorem nor the computed values" by the
  precise list of imports (items 1–4); say the linear algebra and fixed-line
  identity are re-derived from the companion's proof, not a different method.
3 Lemma 3.12 (return at general p): write the proof for a good residue, or a
  checklist that Def 3.11 supplies each unit (incl. Q_0 smooth from μ ≠ 0).
4 Second implementation of the enumeration, or a recorded replay of the
  companion's package, reproducible from this repository.
5 653: tabulate ς around both 20-cycles (sibling.py); say whether any residue
  satisfies condition (5); reword §7 ("fails at the steps into 468 and 642").

## Minor
1 certificates.tex l.62 "𝒵(w̄) ⊂ D": D undefined (𝒯_p?). 2 certificates.tex
l.127 "[F′:K′] = 2" -> [K̃′:K′]. 3 Selmer "(2.1)" is its equation (1): Table 1
(main l.266), appendix l.50, l.245. 4 Lefschetz order mismatch App A vs Prop B.8(3).
5 Lemma B.3(3) uses B.4: reorder. 6 Lemma 3.9: R_{s̄} nonsingular because s̄ ∉ F_p
(e.g. a^2-2p = -1 at p = 41, a = 9). 7 Thm 4.2 "Nonvanishing": split the
character-distinctness statement. 8 Thm 1.1 second sentence: "every elliptic
curve over a number field (or Qbar)". 9 Move Def 3.11; define incidence open over
F_p. 10 Prop 3.7: only p >= 5 used; E_ỹ nonsingular at lifted roots. 11 Lemma
5.3(1): constants (X/4)^{1/12}, (X/27)^{1/12} or ≪. 12 Remark 3.6: depth-zero
Kohel reading as inference; -83, -2603 fundamental. 13 Proof B.1(2): Selmer Lemma
2.1 swaps V_s, V_{-s} — suggests γ_3^2 = γ_{-3}^2; remark either way. 14 Remark
6.2: not used; would give [Q_b:Q] and most of an explicit density. 15 Remark 2.7:
relate x̄^2ȳ^3, x̄^5 to indices i = 2, 5 of Selmer Remark 3.6. 16 Lemma 2.1:
isogeny commutation with Π only on classes. 17 Collino via Beauville: cite the
precise Beauville §3 statement. 18 README "all p <= 199" -> 11 <= p <= 199; title
"over Q" (done). 19 Intro l.159–162: one clause on the tower paper's route.
20 Limits: number-field extension at degree-one places over Chebotarev primes,
or why not claimed.

## Significance (reader)
New: certificate formalism and Thm 4.2 (generalizes the tower paper: any lift,
any number field with a degree-one place, no mod-7 image hypothesis); torsion
bound device; sibling-sign closed form; Chebotarev transport of all five
conditions; re-proof of local nonvanishing at 23 with normalization up to a
nonzero square. Headline at true strength, mildly understated (number-field
corollary within reach).
