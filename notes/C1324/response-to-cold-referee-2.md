# Response to the second cold referee report

Report: `notes/C1324/cold-referee-report-2.md` (PDF-only read of the
codimension-four manuscript; recommendation: accept after minor revision).
Manuscript: `papers/elliptic-integral-hodge/`. Every comment was accepted;
none is rebutted. Labels are the stable LaTeX identifiers.

## Major comments

1. **Two integral-image conclusions.**
   - `prop:pinned-generation`, Step 3: after "the coefficients span T modulo
     p" the proof now states that T is a finite free Z_p-module, so by
     Nakayama's lemma the Z_p-span of the coefficients is T.
   - `lem:double-fork`, "The kernel": the proof now says that the rational
     span of ev_4(H_2) has dimension twelve and equals Lambda_12 ⊗ Q_2, that a
     saturated sublattice of T_4 is the intersection of its rational span
     with T_4, and hence ev_4(H_2) ⊂ (Lambda_12 ⊗ Q_2) ∩ T_4 = Lambda_12.

2. **Guide to the small-prime case analysis.** New Table
   `tab:small-primes` before the proof of `prop:octet-local`, with a lead
   paragraph defining v and s. Rows: demand at most p + 1
   (`lem:demand`); demand five at p = 2 (`thm:three-leaf`); demand five at
   p = 3 with all free slots at v (`lem:four-equal`) or with a swap
   (`lem:singleton-swap`, then `lem:demand`); demand four at p = 2 with the
   swap (`lem:singleton-swap`, then `lem:demand`), with s ≤ 1
   (`lem:triple-hub`), and with s = 2 (`lem:demand`, `thm:three-leaf`, or
   `lem:double-fork` when k = 1 and h_x = 2). The requested diagram of the
   double fork is Figure `fig:double-fork` after the statement of
   `lem:double-fork`; the last branch of the proof now refers to it and says
   that the repeated vertices v and x are the two hubs and the four slots
   alone in their arms are the leaf slots. No computation was added.

3. **Literature-search narrative.** The introduction paragraph listing
   search dates, databases, citation indices and coverage gaps is removed;
   that detail lives in the literature audit
   (`notes/C1314/literature-audit-paper-a.md`, with the C1324 addendum).
   One sentence of precise comparison is added: Theorem `thm:main` removes
   both hypotheses of Theorem 3.1 of rStation 136 in codimension and
   dimension at most four, and replaces them in every degree by a bound on
   the multiplicity of each isogeny class without complex multiplication.
   The qualified novelty sentences remain verbatim quotes of ledger rows
   N10 and N11 (and N3, N4, N7 for the other statements); nothing in them
   was reworded.

4. **Independent identifiability of the computational claim.** Section
   `sec:computational-checks` already named the certificate
   `verification/octet/octet-depth.json`, its generator, its SHA-256
   manifest and the all-versions DOI 10.5281/zenodo.24770027. It now also
   names `verification/README.md` as the location of the commands that
   regenerate the certificate with PARI/GP and compare it byte for byte.
   Whether the archived deposit contains these files is a publication-time
   check for the journal, as the referee says.

## Minor comments

1. **`lem:veronese-values`, units sentence.** Replaced. The sign in (1)
   depends only on Q; in (2) the unit is a sign depending only on S times
   the product of the units det(y_i, z), i ∈ S, when |S| = 3, or det(z, y_i),
   i ∉ S, when |S| = 4, so it depends on the y_i as well. The valuation
   argument is unaffected.

2. **`prop:pinned-generation`, two D's.** The scalar Vandermonde polynomial
   is renamed Omega (and its reduction \bar Omega); the determinant-valued
   polynomial keeps the calligraphic D. The remark after the proof now
   reads "the polynomial Omega".

3. **`prop:exact-order`, u_j.** u_j is now defined as the residue of
   p^a/(j − 1) when v_p(j − 1) = a and as 0 when v_p(j − 1) < a, so the
   reduction e_∅ − u_j e_{1} holds for every j > 1. The two-block witness now
   says that a partition with k blocks has a selector of m − k elements, so
   I = I_S is the only selector of size m − 1.

4. **`rem:ten-slots` and `prob:ten-slots`.** The rank count is a proof,
   not a heuristic: the contraction of Step 1 of `thm:depth-gap` with r = m
   gives the identity of `lem:veronese-values`(1) with m − 1 free slots in
   characteristic zero, and the argument of `lem:five-pin`(1) then shows
   that evaluation at m + 1 pairwise non-proportional pins is onto the
   (m − 1)-linear forms, with kernel of dimension C_m − 2^(m−1) (26 for
   m = 5). The remark now states this as proved, adds that no linear space
   of forms alpha(v) has dimension 26 (the lines form a family of dimension
   at most sixteen), and states the genuine unproved issue in the
   referee's terms: integral generation of the larger kernel, and the
   crowded configurations at small primes. The open-problems discussion is
   aligned ("Two things are missing for ten slots, and both are
   integral"). No ten-slot theorem is claimed.

5. **`rem:question-five-three`.** The final sentence now reads
   "codimension at most four, and of dimension at most four", matching
   `prop:abelian-generation`. Ledger row N9 is updated to the same words.

6. **Evidence table.** `thm:four-curve-powers` and `prop:four-type-smith`
   are now grouped in the "Proved in the text" row in section order instead
   of as a trailing sentence. The optional proof-dependency diagram near the
   introduction was not added: the strategy paragraphs of the introduction
   already give the dependency chain in prose, and the case table and the
   double-fork figure address the forward-reference burden where it is
   heaviest.

7. **AI disclosure.** Missing space inserted ("it. The").

## Ledger

`papers/elliptic-integral-hodge/claim-proof-novelty-ledger.md`: new section
"Changes made by the second cold-referee revision"; N9 permissible sentence
updated ("at most four"); O5 entry records that the kernel dimension is
proved and its integral generation is open. No theorem statement changed.

## Build

`make -C papers/elliptic-integral-hodge check` passes (lint, build, no
warnings); 53 pages (was 52).
