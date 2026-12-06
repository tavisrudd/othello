# Response to the referee report on *An Infinite-Dimensional Griffiths Group on the Fifth Power of an Elliptic Curve*

Report: `notes/C1371/referee-sym5-griffiths-tower.md`. Paper: `papers/sym5-griffiths-tower/`.
Gate: `make manuscript` then `make release-check`, exit 0 (12 statements, 9 imports, 2 evidence entries).

## Major comments

1. **Specialist review of the imported foundation.** The review itself is an editorial step outside
   this round and is not done here. What the paper now supplies for it: a dependency table after
   Theorem 1.1 (`tab:dependencies`) that names the essential input, the nonzero detector value
   `eq:B-detector-input`, and splits it into the detector theorem (proved in the Fano/Selmer paper)
   and the computer enumeration of fixed lines (exact computation in that paper); Section 2 now
   states the normalization (`G_R`, `T_1 = 15 G_R`, logarithm) and the final arithmetic
   `4 * 2 = 1 mod 7` explicitly, so the step from the two raw rows to `(0,6)` is checkable by hand;
   Appendix A (`app:evidence`) names the companion programs (`twist_fixed_lines`,
   `rational_pair_97`, control K1, `detector_rows`, from its Section 7 and Table 9) and says they are
   not replayed here. One import is removed outright: the mod-7 image of 176c2 is now proved in the
   paper (`lem:residual-image`, from #E(F_3) = 5 and multiplicative reduction at 11 with
   v_11(Delta) = 3), so it no longer depends on the companion. Proofs of the detector theorem and the
   fixed-line enumeration were not duplicated; the referee says duplication is not required.
2. **Explicit dependency boundary.** Done as one compact table near the main theorem (proved here,
   imported with source pinpoint, computer-certified), plus a two-sentence orientation at the start of
   Section 2 saying which outputs the later sections use. Checker names, commands and replay detail
   are only in Appendix A. The cited versions are now pinned (see the minor comment on references).
3. **Field-degree claim.** The "Accordingly" sentence is replaced. The text now says that the
   Beilinson-Bloch conjectures forbid an infinite independent family over a single number field, that
   this alone does not force unbounded minimal degrees, that the constructed field of `beta_N`
   contains a subfield of degree `3^N`, and that minimal fields of definition are not determined. The
   theorem's upper bound is unchanged.
4. **README verification scope.** The "Arithmetic verification" paragraph is replaced by a table that
   separates exact computation in this package, hand-checkable arithmetic in the manuscript,
   computer enumeration in the cited paper, proofs in the cited paper, source-consistency checks
   (`make check`) and PDF reconstruction (`make release-check`), and states that the replay neither
   re-enumerates the raw rows nor proves the detector identity.

## Minor comments

- **Z_(7) at first use.** Defined before Theorem 1.1, with the reason it matters (integral classes).
- **Signed projector (8).** One sentence after the projector explains the Koszul sign that turns the
  sign character into Sym^5.
- **Scalings (12).** Typeset as displayed fractions with explicit exponents.
- **G_R, its 7-primary projection, T_1.** Separated explicitly; verified `#R_9(F_23) = 21`,
  `G_R = (0,9)`, `T_1 = 15 G_R = (5,14)`.
- **(18) arithmetic.** Added `4 * 2 = 1 mod 7`, with the transport law cited. Recomputed
  `kappa(T_1) = (4,12) = 2(0,6)` and `4 kappa(T_1) = (0,6)` on E(F_23).
- **Lemma 3.4 factorizations.** A root table (roots of g_t mod 23 and the Fricke point) is in the
  proof; values match `verification/arithmetic/tower23.json`.
- **Lemma 4.2 direction.** The proof now says that `t_m` is the coarse point of
  `(E'/C_m, C_{m+1}/C_m)`, so `R_{t_m} = E'/C_{m+1}` geometrically, and that descent of that
  isomorphism is handled after the proof. A short summary of the fields `K_n`, normal closure, `F_n`,
  `D`, `L` follows the construction of `beta_n` (this also answers the notation-crowding remark).
- **Proposition 5.2.** Added that D is normal over Q and contains every earlier F_j.
- **Spreading algebraic equivalence.** No new reference added (none was verified for the exact
  statement); instead the final paragraph now names the data spread (curves, correspondences,
  divisors, rational functions), the finitely generated algebra, the flatness after shrinking, and
  the specialization at a closed point, as the referee's alternative suggests.
- **Versions of [22], [23], [27].** [22] and [23] now cite version DOIs (Fano/Selmer paper v0.6.0,
  doi:10.5281/zenodo.24851864; family paper v0.8.0, doi:10.5281/zenodo.24887030) alongside the
  all-versions DOIs, checked against the Zenodo API on 2026-12-05. Theorem numbers cited from [22]
  were checked against that paper's current source. [27] and [26] are pinned to arXiv v1.
- **AI disclosure.** No change requested; none made.

## Exposition remarks (section 4 of the report)

- Notation: the cubic is renamed `\mathcal V_s` (was `\mathcal X_s`, too close to the cycle `X_z`)
  and the incidence polynomial `\Phi_s` (was `f_s`, clashing with the maps `f_ij`).
- Density of Section 2: answered by the dependency table and the Section 2 orientation; the recipes
  are kept in place rather than moved to an appendix, to keep the cited pinpoints next to the
  statements they support.

## Defect found while revising

- Two pinpoints into [22] named the wrong tables: the raw rows are in its Table 2 (was cited as
  Table 1) and the transport in its Table 3 (was cited as Table 2). Fixed in the text and in
  `verification/imported-sources.json`.

# Round 2: Fable cold read (`notes/C1372/coldread-sym5-griffiths-tower.md`)

Gate: `make manuscript` without warnings; `make release-check` exit 0 (15 statements, 10 imports,
2 evidence entries).

1. **Imported nonvanishing.** The intro dependency paragraph and table now say: the value
   `Lambda_23(cl B) = (0,6)` is imported from the Fano/Selmer paper, resting on its Theorem 3.2(1)-(2)
   and on the computations behind its Lemmas 3.7, 3.8 and Table 2; those are replayed by that
   paper's package, not by this one (stated in the body, Appendix A and the README). **No replay
   was added here.** The companion scripts run in seconds per marking, but they are SageMath 10.9
   programs that import about eight other modules of the companion package; adding them would
   vendor that code and a Sage toolchain into a package that is otherwise standard-library Python.
   That is an architecture choice for the coordinator/author; it is a cheap add if wanted. No second
   certificate was requested or added.
2. **"Proof of" citations.** All replaced. Relative Fano smoothness now cites Altman-Kleiman (4.2)
   directly. Isogeny transport is a new Lemma (`lem:transport`) proved here. The correspondence
   argument of Lemma 5.1 cites the statement Proposition 5.3. The detector is stated exactly
   (`eq:detector-statement`) with the composite through `loc_p` and `inf^{-1}` displayed; the
   pinpoint for that definition is "[22, §3.2, Step 7]" because the companion displays the
   definition there (it is a definition, not a proof step, but flag it if the coordinator wants a
   different treatment).
   **Specialization:** proved here as `prop:specialization` (Gysin pushforward of 1 from smooth
   projective models, base change of the trace, proper base change, comparison of Leray and
   Hochschild-Serre sequences). **Narrowing, reported:** the statement covers cycles of the form
   `Pi sum a_i f_{i*}[S_i]` with `S_i` smooth projective over the henselian base, not arbitrary
   relative cycles. This covers every use in the paper (both Fano markings over Z_23, inversion,
   half trace), so no result is weakened. The general case would need a cycle class on the regular
   total space (absolute purity), which was avoided. Citations to SGA 4 (Exp. XII §5, XVI, XVIII §2)
   and SGA 4½ (Cycle §2) are at exposé/section level; the pinpoints were not checked against the
   sources (not in the literature cache).
   Lemma 3.7 (`lem:return`) is rewritten on top of it, without the Stacks citation.
3. **Direct construction and smooth locus.** New `def:direct-cycle` defines admissible parameters
   and the half trace `X_z = (1/2) nu_* Z_s` in full, says it is defined in this paper for general
   z, equals `D_w` of [22, Def. 2.10] at z = w, and lists which companion statements apply (Defs
   2.3, 2.7, Props 2.4(1), 2.6, each for one marked member over a field). The unused "direct smooth
   locus is open / relative cycles" paragraph was removed. Appendix A now says exactly what is
   computed at 23: a Gröbner-basis check that the partials have no common zero over the algebraic
   closure, the assertion on `Phi_s`, enumeration of the lines fixed by `hF` for the four
   permutations with Lefschetz-count assertions (555, 530, 530, 588 at each marking), the chord
   comparison on every orbit, the raw rows; programs `twist_fixed_lines`, `rational_pair_97`, K1
   (seconds per marking), `detector_rows` for the identity. Values checked against the companion's
   `marked-sums-k1/23-w-±3.json` and `twist_fixed_lines.json`.
4. **Lower powers.** New `prop:lower-powers`: for m <= 4, Pi Gamma_* kills rational Abel-Jacobi
   classes (Schur for SL_2), and the span of B, beta_3, ... meets the span of such images only in
   zero over Q-bar. A paragraph states the limit: the whole Griff^3(E^5) contains Griff^2(E^3), and
   Shnidman-Sweeting do not apply to 176c2 (no rational 2-torsion; quadratic twists keep the
   2-division field). Summand named in the abstract, README lede and first paragraph. Title unchanged.
5. **Depths divisible by three; twist.** Intro now explains the period-three residues 9, 1, 13: at 1
   a marking reduces to the excluded s = 1, at 13 the local group is zero. A paragraph after Lemma
   3.6 gives the twist (567 = 3^4 * 7 points, eigenvalue 1 twice, nonzero local group) and the
   residue-13 computation (27 points, eigenvalues 5, 6 on R[7], 3, 5, 6 twice on T/7). These
   eigenvalue computations are hand arithmetic in the text, not in the replay package.
6. **Abstract and README lede.** "non-CM" added; the imported status of the value at 23 stated; the
   E^3 sentence replaced by the lower-powers statement. The two are still checked to match.

Not done in this round (outside the six items): cold-read minors 2, 6-8, 10-23 (section heading,
notation clashes, Bloch-Kato paragraph, eta-quotient, `psi_n` comments, sigma-action convention,
`literature-audit.md` public-package question).

# Round 3: second cold read (`notes/C1372/coldread2-sym5-griffiths-tower.md`), majors 1-2 only

1. **Lower-powers hypothesis restored.** Abstract, README lede, Section 1 first paragraph and the
   related-work sentence now say the correspondence is applied to homologically trivial cycles and
   that the span of the new classes meets those images only in zero; the phrase "the part of the
   Griffiths group not reached from lower powers" is gone. Abstract and README lede still match.
2. **Dependency statement corrected.** The dependency paragraph now cites all of [24, Theorem 3.2],
   with part (3) (Steps 1-6, Lemmas 3.4-3.5) depending on the computer-assisted calibration
   Lemma 3.3, plus Lemma 2.2 (computer-verified model identities), Proposition 4.1(1), and Lemmas
   3.7-3.8/Table 2. It says only the nonvanishing of loc_23 cl(B) is used, so scalings and signs do
   not matter but the shape of (5,5,2,0,1) does. Table 1 has a new row for Lemmas 3.3 and 2.2
   (computer-assisted, not replayed here). The appendix sentence "proofs, not computations" is
   replaced by an accurate one naming `frobenius-intersection` and `reciprocal_pair`. README table
   and `imported-sources.json` (detector pinpoint and use) are aligned.

Other comments of this cold read were left as instructed (including major 3: conditionality
sentence, special-data remark, wording "only depths divisible by three occur" as a statement about
the method).
