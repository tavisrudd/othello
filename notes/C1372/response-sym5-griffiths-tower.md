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
