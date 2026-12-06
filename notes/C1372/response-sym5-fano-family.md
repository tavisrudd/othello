# Response to the referee report on *Selmer Rank in a Symmetric Fifth-Power Family*

Report: `notes/C1371/referee-sym5-fano-family.md`. Paper: `papers/sym5-fano-family`.
Gate: `make manuscript` and `make release-check` both exit 0 after the revision.
Ledger row N1 was not touched.

## Structural changes

- New "Dependencies" paragraph and Table 1 (`tab:dependencies`) right after the
  explanation of Theorem 1.1: proved here / imported from the companion paper (with
  the exact lemma, theorem and proposition numbers, December 2026 version) / imported
  classical results / computer-certified here / numerical only.
- New Appendix A (`app:rows`), "Graph-row certificates": seed model and normalization
  at u=7 (kappa_0 to the 176c2 minimal model, generators (0,6) and (10,15),
  A_7,B_7 = companion Definition 2.10 cycles), the row arithmetic
  `entry = (1/2) mu (l_+ + l_-)` with `l = 8 h_p . r`, a table of every raw-logarithm
  vector r, root value, transport logarithm mu and entry at u=3/2 (167, 223) and
  u=9/5 (149, 419), and a paragraph saying which checks the release check reruns
  and which only the full replay regenerates. Every value in the table was
  recomputed from `verification/family-graphs` and `verification/fibre-9-5/graphs`
  records (measure/*.json, transport/control.json, rows.json) and matches.
- Section order: independence modulo algebraic equivalence is now Section 8, before
  root numbers (Section 9), as the referee suggested.
- The paragraph on the companion Griffiths-tower result moved from the end of the
  Griffiths section to the end of Related work.

## Major comments

1. Imported and computational inputs. Addressed by Table 1 and Appendix A (above).
   The README "Reproducing the results" section now says directly that the release
   check does not regenerate the graph sums, names the two regeneration replays, and
   says the u=7 rows are imported and certified in the companion paper. Not done:
   reproducing the companion's seed enumerations inside this paper; the referee does
   not ask for it, and Table 1 marks them as computer-assisted there.
2. Lemma 6.3 (`lem:local-seven`). Fixed. The proof now first proves H^1_g = H^1_f in
   both cases by showing phi^f has no eigenvalue 1 on D_cris,L(V'): potentially good
   via crystalline comparison (Faltings 1989) and Katz–Messing Theorem 1 (eigenvalues
   of absolute value q^{-1/2}); potentially multiplicative via the existing Tate-curve
   computation (q^{-3}). Membership then follows in each case. Added the explicit
   sentence identifying the codimension-three summand of the Chern-character splitting
   and the Hochschild–Serre edge map. New bibliography entries: Faltings,
   KatzMessing. These two citations are standard but were not re-read against the
   sources in this round (not in the literature cache); the ledger row says so.
3. Proposition 8.1 (`prop:root-number`). Fixed. The proposition now states only the
   proved product of local signs at p >= 5, p != 11. The full formula with
   epsilon_6, epsilon_11 is a separately headed "Observation (fitted factors)", stated
   as a numerical observation with its range. The archimedean sign is stated before
   it. At u=9/5 the conductor, sign and bad Euler factors are now explicitly PARI/GP
   imported inputs, and the text checks that the proved factor (-1 from p=5) and the
   observed epsilon_6 epsilon_11 = +1 agree with the computed sign (checked by hand:
   a=9, b=5 gives delta_2=delta_3=+1, a = 4b mod 11, v_11(N)=v_11(D)=v_11(P)=1).
4. Remark 5.3 (`rem:fricke-operator`). Fixed. The remark now says the operators are
   formal, defined on the span of the named classes, restricted to fibres where the
   classes are independent, and not induced by an endomorphism of the curve, its motive
   or its Selmer group; the identity of E_u acts trivially, and the u -> -u operator
   only records how the named cycles change. The introduction and README no longer
   speak of a symmetry "acting on a single fibre".

## Minor comments

1. Abstract and README lede split: the Selmer theorem with its density qualifier comes
   first; the Griffiths consequence and the z-line statement follow in separate
   sentences, and the z-line sentence now says where each cycle lives. README bold
   lede is the "We prove" Selmer sentence.
2. Remark 2.1: now states that j(tau)t^3 and j(3tau)t are polynomials of degree at
   most four in t, so the coefficients of q^{-4},...,q^0 determine them, and that the
   check runs through q^35 (matches `verification/fricke-hauptmodul.py`, NTERMS=40).
3. Section 4: added that G is the Galois group of a connected finite etale cover of U,
   that pi_1(U) is the arithmetic group, and that G need not be the geometric image.
4. Section 4: Zywina Theorem 1.2 now specialized explicitly (k=Q, n=1, absolute height
   of [t:1], rational bound B^{3/2} log B, integral bound B^{1/2} log B for |t| <= B).
   Checked against the arXiv text of Zywina (fetched this round).
5. "Every reduction type" replaced in the introduction, Section 6 and README by good,
   additive potentially good, and potentially multiplicative reduction; Section 6 says
   the lemma works by the potentially good / potentially multiplicative dichotomy and
   does not distinguish Kodaira types.
6. Section 8 (was 9): added the Hodge-group argument (Hg connected reductive with
   commutant Q forces Hg = SL_2; Sym^5 of the standard representation is irreducible),
   that a nonzero morphism into a simple Hodge structure is surjective, and the
   Abel–Jacobi/correspondence/Kummer compatibility sentence. No new citation was added
   for these standard facts; the argument is given in the text.
7. Spreading arguments: now say which properties are kept after shrinking (smooth
   projective curves, degree-zero relative divisors, flat cycles) and cite
   Fulton, Proposition 10.1, for specialization commuting with proper pushforward,
   flat pullback and intersection. New bibliography entry: Fulton.
8. References: [Rudd] and [RuddTower] now both carry "version of December 2026" and a
   DOI; the duplicated year/month wording is gone. Recent arXiv entries keep their
   version numbers.
9. README: directly under the Make commands it now says the release check does not
   regenerate the graph sums and names the regeneration replays.
10. Numerical discussion: added a one-sentence specification of the interval method
    (smoothed approximate functional equation, Dirichlet series cut at 10^8, interval
    arithmetic, explicit rounding and tail bounds, imported functional equation and
    PARI/GP local data), matching `verification/fibre-9-5/lvalue`.

## Other points in the report

- Theorem-number checks for the recent preprints [4], [15], [16] (GJS,
  Shnidman–Sweeting x2): not repeated; they are recorded in
  `papers/sym5-fano-family/literature-audit.md` from the earlier rounds.
- Novelty wording: unchanged; no new priority claims.

# Round 2: cold read `notes/C1372/coldread-sym5-fano-family.md`

Gate: `make manuscript` (no warnings), `make release-check` exit 0; export audit run after commit.

1. Companion dependence. Section 2 now defines the labels, the A_5 action, W, the cubics X_h,
   the base line, Q_0, D_h, rho, the edge maps f_ij and the star f^flat, and Y_h with
   multiplicity. The graph-functional paragraph now defines e_1, e_W with the explicit
   coefficients c_g, the linear system for kappa (forms m_{g,i}, D on the three-dimensional
   space L; solvable for p = 2, 6 mod 7), and, after the theorem, what "reduction" of Y and
   Z_h means and the explicit raw-logarithm form 8 h_p . r. The abstract and README lede now
   say the theorems rest on the companion for the cycles, the graph functional and the
   computer-assisted seed evaluation. Nothing about joint refereeing. Not done: the
   explicit formulas for m_{g,i} and D (they need the companion's Gram matrix I_0); they stay
   cited to companion equation (6).
2. "cap U(Q)" settled: new Lemma `lem:disk-in-U` proves every rational u with u-7 in 23Z_23
   lies in U ((U1)-(U2) by residues, -3 and -27 non-squares mod 23; (U3)-(U4) from
   companion Lemma 3.7 by the flat-model argument). Qualifiers dropped in Theorems 1.1, 1.2,
   Proposition 5.2, Lemma 8.1, README.
3. New Lemma `lem:family-class` (fibre of relative cycle via refined Gysin; cycle-class
   compatibility; collapse of Leray and Hochschild-Serre using companion Proposition 2.6(1));
   used for the z-line families too. Integrality in Section 2 now cites companion
   Proposition 2.6(2) (checked in the companion source) and states Pi A_u = A_u. Fulton is
   cited at chapter level; Fulton Ch. 6/10, Katz-Messing and Faltings are marked unchecked
   in the ledger (theorem numbers removed from the text).
4. Root numbers: proof moved directly after Proposition 9.x, with the explicit integral
   model (c_4, c_6, discriminant, recomputed with SymPy) and the 5 does not divide P
   argument. The fitted epsilon formula is removed from the body; a short "Observation"
   reports the census and says the fit is in the supplement and not a proof. Global sign is
   stated as not proved for any parameter. PARI/GP cross-check of L'(3): tried
   `lfunsympow` + `lfuninit`; it overflowed a 4 GiB stack after about five minutes, so no
   cross-check is included. The paper and verification README now state what is replayable
   without the Ergodis evaluator (PARI local data, rows, invariants, sympow) and what is not
   (the enclosure); Ergodis is named with its public URL instead of "the Ergodis kernel".
5. Density section: new paragraph saying it is a formal consequence of the seed, G is not
   determined, constant not explicit, no individual fibre outside the disks is certified.
   Introduction now says the z-line theorem is rank at least one in each of the two Selmer
   groups over Q.
6. verification/README.md: u=78/25 removed (it was not used by the paper); family-transfer
   check.py, certificate and README now cover only u=3/2; manifests regenerated.
   "Ergodis has no power-series layer" and "archived" wording removed. progression-inputs
   README rewritten without execution-order history and without the $HOME path. Gap: the
   pinned Ergodis library is identified by SHA-256 only; the public source revision that
   produced it is not recorded anywhere I could find, so the README says the pin identifies
   an artifact, not a revision, and that the optional native mode needs a matching build or
   a relaxed pin. Tavis may want to record the revision.

Also done from the minor list: 4 (which cycle at 23/97), 7 (Pi commutes with isogeny
pushforward), 16, 18, 21. Not done (low priority, not requested): minor 2, 3, 6 beyond the
multiplicity clause, 8-14, 17, 19, 20, 22-27; [Rudd]/[RuddTower] still have no year field.
