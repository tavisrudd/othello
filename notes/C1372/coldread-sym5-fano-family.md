# Referee report: "Selmer Rank in a Symmetric Fifth-Power Family" (T. Rudd, December 2026)

Cold read of `papers/sym5-fano-family/sym5_fano_family.tex` (single file, no `\input`s),
`refs.bib`, `README.md`, and `verification/README.md` with the stored check outputs. No
drafting history, earlier reviews or responses were read. Cited sources were not re-read;
where I comment on an imported statement I say whether the comment is from memory.

## 1. Summary and contribution

The paper studies the elliptic curves E_u, u in Q, of a one-parameter family over a double
cover of X_0(3) (z = (5u^2-729)/(u^2-5) the Hauptmodul, w = 729/z its Fricke image). A
companion preprint by the same author ([Rudd]) builds, on the single fibre u = 7 (curve
176c2), two codimension-three cycles on E^5 from Fano surfaces of A_5-invariant cubic
threefolds, and proves that their seven-adic Abel--Jacobi classes are independent in the
Bloch--Kato Selmer group of Sym^5 V_7(E)(-2), using a mod-7 "graph functional" Lambda_p
evaluated at p = 23 and 97. The present paper spreads this over the family:

1. Theorem 1.1 (progression): independence of AJ(A_u), AJ(B_u) in H^1_f(Q, V_u) for all
   u in U(Q) with u = 7 in the residue disks at 5, 23, 97; in particular on 7 + 11155 Z.
2. Theorem 1.1 (density): the same for all rational u of height <= H outside a set of size
   O(H^{3/2} log H), by packaging the two mod-7 classes and the mod-7 representation into
   one finite Galois cover of U and applying quantitative Hilbert irreducibility
   (Cohen--Serre in Zywina's form).
3. Theorems 1.2, 1.3: on non-CM fibres with Selmer independence the two cycles are
   independent modulo algebraic equivalence over Q-bar and C (Griffiths rank >= 2), and
   the same on the geometric generic fibre.
4. Section 4: the lift u -> 27/u of the Fricke involution and a 3-isogeny psi_u exchange
   the cycles: psi_* B_u = A_{27/u}, psi_* A_u = [3]_* B_{27/u}; A_{-u} = A_u,
   B_{-u} = -B_u.
5. Section 5: descent to the z-line, with B on the quadratic twist by delta(z); for
   density one of z both classes are nonzero, so rank >= 2 over Q(sqrt(delta(z))). This
   needs a local lemma at seven for bad reduction (H^1_g = H^1_f for Sym^5 V_7(E)(-2)
   over Q_7).
6. Two further computer-assisted fibres (u = 3/2 and u = 9/5), a proved formula for the
   product of local root numbers of Sym^5 E_u at p >= 5, p != 11, a fitted (unproved)
   formula for the factors at 2, 3, 11, and numerical evidence for a triple central zero
   at u = 9/5.

## 2. Significance and scope; positioning

The headline is a density-one lower bound of two for a Bloch--Kato Selmer rank in a
family of six-dimensional motives, with both classes of geometric origin and defined over
Q. Via Bloch--Kato it predicts analytic rank >= 2 for 100% of a one-parameter family of
Sym^5 L-functions, and >= 3 on the half with sign -1. That is a striking prediction and
the cleanest reason to care about the result.

The positioning is fair and specific. The comparison with Buhler--Schoen--Top is apt and
the paper says plainly that the progression argument "has the same shape one symmetric
power higher". The Shnidman--Sweeting results (Sym^3, rank >= 1 or infinite-dimensional
Griffiths groups, via modified diagonals at semistable primes) are described with theorem
numbers; the present paper differs in the motive (Sym^5), in the detection method (good
reduction and a mod-p pairing) and in giving rank two over Q. Collino--Naranjo--Pirola is
correctly distinguished (general cubic versus these special arithmetic members). I could
not check the three 2026 arXiv items or [RuddTower] against their sources.

The reader should be told more directly how much of the weight sits in the companion.
What is new here is, in decreasing order of substance: the local lemma at seven
(Lemma 5.3) and the z-line descent; the Fricke exchange (Prop. 4.1); the finite-cover
packaging that feeds Hilbert irreducibility; persistence on disks. The last two are
short and essentially formal once the graph functional exists: any single fibre with
independent residual classes and M^{G_Q} = 0 gives density one. The cycles, the graph
functional and the seed computation, which are the hard part, are all in [Rudd]. As an
increment over the companion the paper is solid and of moderate size; its publishability
is tied to the companion's.

Scope limits that are stated and should stay stated: only a lower bound; no control of
which fibres are exceptional beyond the count; the constant depends on a cover whose group
is not determined; root-number factors at 2, 3, 11 and all L-value statements are
numerical.

## 3. Correctness

I checked the arithmetic and each proof step that can be checked from the text. I found
no error. Detailed status:

### 3.1 Proved in the paper, checked

- Identities for z-5, 729-5z, z+27; z, w, c at u = 7, 3/2, 9/5; the j-values
  -199794688/1331, 50577408/24389, 221184/125. Recomputed by hand: correct.
- Discriminant 2^12 3^12 z^3 (z+27)^2 d^6: recomputed (exact rational check at three
  sample z): correct.
- Lemma 3.1 (H^1(Q_p, V') = 0, p != 7): weights, the inertia computation in the
  multiplicative case, self-duality V'^*(1) = V', Euler characteristic: correct. The
  lemma is stated over Q_p but is later needed, harmlessly, over completions of
  Q(sqrt(delta)); see minor comment 14.
- Lemma 3.2 (good reduction at seven on the u-line): 5, 3, 6 are the non-residues mod 7
  and the three forms reduce as claimed (N = 5a^2 - b^2 mod 7, P = a^2 - 6b^2); the
  rescaling by b^2 is right. Correct.
- Lemma 3.3 (residual to rational independence): correct.
- Lemma 3.5 (persistence): residues 9^2 = -11 mod 23, 38^2 = -11 mod 97, 27/9 = 3,
  27/38 = 39 mod 97 all correct. The logic is sound given Theorem 3.4 as restated.
- Progression proof: determinant -3; point counts 9, 21, 105 of E_7 at 5, 23, 97 and
  det(1 - F_5 | M) = 10044/125 = 1 mod 7 recomputed independently: correct.
- Section 3 (density): the Leray identification, the homomorphism to
  (M + M) x| GL(M), independence in H^1(G, M) by restriction to the seed, injectivity of
  inflation at full-image points, and the count. The remark that only the arithmetic
  Galois group is used, so a constant field extension is harmless, is correct and needed.
  Sound, but one step is compressed (major comment 3).
- Prop. 4.1: c c' = 1/3; chi^*(dx/y) = 3 dx/y; chi = [3] generically hence on fibres;
  [3]_* = 3^5 on T; the sign statements for -u. All correct.
- Prop. 4.2 and Remark 4.3: X^2 - 3^5 irreducible over Q_7 since 3 is a non-residue:
  correct. The remark's content is thin (minor comment 9).
- Section 5: the images of the (U1) points on the z-line; delta(-11) = 49; the twist
  identity for R_w (re-verified exactly at sample z); tau_c = iota_u o tau_k. Theorem 5.1
  and its eigenspace argument over K: correct. The three sample reduction types at seven
  (z = 7, 12, 1) are right.
- Lemma 5.3: the Bloch--Kato codimension dim D_cris(V'^*(1))^{phi=1}; Frobenius weights
  q^{-1/2} (potentially good) and q^{-3} on the N-kernel line (potentially
  multiplicative); descent of H^1_f, H^1_g along a finite extension. Correct. The
  potentially-good cycle argument via Niziol over O_L is redundant once
  Nekovar--Niziol plus H^1_g = H^1_f is available (minor comment 11), but not wrong.
- Lemma 7.1 (no CM): the thirteen j-invariants are the right list; the stored check
  output shows the claimed residue separations; non-integrality at 3/2 and 9/5 is
  immediate.
- Theorem 1.2: the factorisation through H^1 of curves, the Hodge-type argument
  (Hg = SL_2, Sym^5 simple with a (5,0) part), corestriction, and the spreading-out from
  C to Q-bar: correct. Theorem 1.3: correct; it uses that infinitely many progression
  fibres lie in U.
- Prop. 8.1: the case analysis (split multiplicative at p | ND, including why -c_6 is a
  square: 5 is a square mod p when p | N; e = 12/gcd(12, 2k) at p^k || P; Sym^5 tame
  exponents 6, 6, 4 for e = 2, 6, 3) is consistent, and the formula evaluates to -1 at
  u = 9/5 as claimed. Why 5 never divides P (2 is a non-residue mod 5) is not said
  (minor comment 16).
- Appendix A table: all twelve values 8 h_p . r, the six row entries, the constraint
  r_1 + 3r_2 + 3r_3 + 3r_4 = 0 at 149, and both determinants (6 and 2 mod 7) recomputed
  by hand from the printed r, h_p, mu: correct. Point counts 168, 231 (u = 3/2 at 167,
  223), 168, 420 (u = 9/5 at 149, 419), traces 0 and -3 at 11 and the determinants 6 and
  1 mod 7 recomputed independently: correct.

### 3.2 Imported

- From [Rudd] (unrefereed preprint, same author): the whole cycle construction (marked
  cubics, edge maps, base line, projector), Theorem 3.2 (graph functional), Lemma 3.7,
  Prop. 3.9 (seed rows, computer-assisted), the F_5 determinant, Prop. 5.3 (template for
  the Griffiths argument), Lemma 6.1/6.2 (archimedean sign, functional equation).
  Theorem 3.4 here restates Theorem 3.2 "without change", but the restatement is not
  self-contained: e_W, kappa, the linear system (6), the A_5-action on S and the maps
  f_{i5} are not defined in this paper. I cannot confirm exactness of the restatement
  without the companion. Every theorem of this paper is conditional on it.
- Niziol, Theorem 3.2: hypotheses and conclusion are spelled out carefully, including the
  explicit remark that no bound relates p to dimension or codimension. From memory this
  matches the source (the K-theoretic method needs a smooth projective model and no
  p > dim condition); the editor should have this confirmed since it is load-bearing with
  p = 7 and relative dimension 5.
- Nekovar--Niziol Theorem 5.9 and Remark 5.10; Raskind--Xarles Theorem 13; Nekovar
  (Banff) Theorem 3.1 and section 3.2; Bloch--Kato Cor. 3.8.4: used as stated; plausible
  and standard; not re-read.
- Zywina Theorem 1.2: the exponents [k:Q](n + 1/2) and n - 1/2 and the height convention
  match my memory of the statement. The application is correct.
- Rohrlich Props. 2(v), 3(iii); Martin--Watkins section 4.3; Newton--Thorne Theorem A;
  Fulton Prop. 10.1; Katz--Messing; Faltings: used in the standard way.

### 3.3 Computation or consistency only

- Graph rows at u = 3/2 and 9/5: the raw logarithms r come from line enumeration on
  reduced Fano surfaces. The fast release check does not regenerate them; a separate
  SageMath replay does. The paper says this accurately in Appendix A.
- (U3), (U4) at 3/2 and 9/5: certified through reductions by the same programs.
- Rational-function identities (Remark 2.1, Section 5, Prop. 8.1): exact scripts.
- Root-number factors at 2, 3, 11: fitted to PARI/GP signs up to height 4000; conductor,
  sign and bad Euler factors of Sym^5 E_{9/5}: PARI/GP outputs; the L'(3) enclosure uses a
  non-distributed binary; L'''(3) from sympow without error control. No theorem depends
  on these, and the paper says so.

## 4. Exposition and organization

The paper is tightly written and the dependency table (Table 1) is a good device: it tells
the reader what is proved, imported, certified and merely numerical. Proofs are terse but
complete at the level of a specialist.

Abstract and README lede. Both state the object (E_u, the A_5 pencil, the double cover of
X_0(3)), the result (rank >= 2 for density one with the explicit exceptional count;
Griffiths rank; the z-line statement), and the mechanism (detection on one fibre by
reduction, then quantitative Hilbert irreducibility). They agree with each other; the
README lede is the abstract with its first two sentences reordered. The boundary is only
partly stated: neither says that the single-fibre detection, and the cycles themselves,
are imported from a companion preprint whose seed computation is computer-assisted, and
neither says that the result is a lower bound with no statement about equality. The
README body does both; the abstract should carry one clause on the first. The abstract
is silent on Sections 4 and 8 (Fricke exchange, root numbers); that is acceptable, but a
half-sentence on the Fricke exchange would advertise the most structural new result.

Organization. The introduction front-loads three theorems and a long related-work
paragraph before any definition of the cycles; this works. Section 6 (u = 3/2) is used in
Section 2 (to show 3/2 in U) and Section 4 before it appears; forward references are
given. Section 8 mixes a proved proposition, an "Observation" paragraph placed between
the proposition and its proof, a census, and a numerical experiment; the `proof`
environment following the Observation reads at first as a proof of the Observation
(minor comment 15).

The README sections match the paper section by section and make no claim the paper does
not. `verification/README.md` lists a "transferred seed example u = 78/25" that does not
occur in the manuscript or the top-level README.

## 5. Major comments

1. Dependence on the companion preprint. Every theorem rests on [Rudd]: the construction
   of A_u, B_u (Section 2 "recalls" it but defers the edge maps, base line, ordering of
   edges and the incidence recipe), the graph functional, and the seed rows. The paper
   cannot be refereed independently of that preprint. The author should (a) make
   Section 2 and Theorem 3.4 self-contained at the level of definitions (define the edge
   maps f_{i5}, the A_5-action, e_W, the system for kappa, and what "reduction of Z_h"
   means in part (3)), so that a reader can at least parse every statement used; and
   (b) say in the abstract that the seed fibre and graph functional are from the
   companion. The editor should handle the two submissions together or require the
   companion to be accepted first.

2. The progression and the set U. Theorem 1.1 and its corollaries carry the qualifier
   "in U(Q)" or "on the smooth locus of the progression". The argument given in Section 2
   for u = 7 (smooth marked reductions at 23 force smoothness and a nonempty chart on the
   generic fibre; (U1) by units) appears to apply verbatim to every rational u in the
   23-adic disk about 7, provided the (U2) quantities are units modulo 23 at the four
   marking residues, which is a finite check. If so, the whole disk lies in U, the
   qualifier is vacuous, and Theorem 1.1 becomes "for every rational u with u = 7 mod
   5, 23, 97". If not, the paper should say which condition can fail. Either way this
   should be settled in the text; as written the reader cannot tell whether any
   progression member is excluded.

3. Compatibility of the family class with the fibrewise integral Abel--Jacobi class
   (Section 3). The density theorem turns on the sentence "By naturality of cycle
   classes, change of coefficients and the edge map, restriction to u in U(Q) gives
   precisely the reductions of AJ(A_u), AJ(B_u)". This is true but carries several
   points that deserve a short lemma: the fibre at u of the relative cycle is the cycle
   A_u defined on the fibre (refined Gysin pullback commutes with the proper pushforward
   from the smooth relative Fano scheme and with the finite etale marking trace); the
   relative projector acts on the Leray spectral sequence; the mod-7 class obtained from
   the F_7-coefficient cycle class and the Hochschild--Serre edge map equals the
   reduction of the integral class in H^1(Q, T_u), which uses torsion-freeness of
   H^*(E^5, Z_7) and integrality of Pi and the half-trace at seven. The same lemma is
   reused for the twisted family in Theorem 5.1. Likewise "integral Abel--Jacobi classes
   in H^1(Q, T_u)" at the end of the construction in Section 2 is asserted in one
   sentence; cite the place in [Rudd] where it is proved or prove it.

4. Section 8 is of a different evidentiary grade from the rest. The fitted factors
   epsilon_6, epsilon_11 are an empirical formula with a contrived-looking 11-adic
   condition, validated only against the software whose output they were fitted to. The
   local root numbers of Sym^5 at 2, 3, 11 for this explicit family are computable by
   standard methods (Rohrlich at 11, where the family has a fixed finite list of
   reduction behaviours; the Dokchitsers' or Kobayashi's formulas at 2 and 3). Either
   prove the factors, or cut the Observation to a sentence reporting the census ("the
   sign is -1 for 49.97% of parameters of height at most 4000") and keep only
   Proposition 8.1 and the u = 9/5 experiment. The L'(3) enclosure is presented as
   interval-certified, but it is replayable only with a binary that is not distributed
   and takes PARI/GP's conductor, sign and bad Euler factors on trust; the text should
   call it a numerical computation with rigorous rounding and truncation control
   conditional on those inputs, and the supplement should either ship the tool or
   provide a second evaluation by public software (PARI `lfun` with the same data
   suffices for this purpose).

5. What the density theorem does and does not give. The reader should be told explicitly
   that Section 3 is a formal consequence of the seed fibre: no information about the
   group G is obtained (its order, whether rho has large image, whether the translation
   part is all of M + M), so the exceptional set is uncontrolled beyond the generic
   Hilbert bound and no fibre outside the disks is certified by the theorem. A remark
   determining the image of rho (the mod-7 image of Sym^5 of the family, presumably the
   image of GL_2(F_7)), and a sentence on whether a larger-sieve bound in terms of |G| is
   available, would sharpen the result. In the same spirit, the z-line theorem
   (Theorem 5.1) gives only nonvanishing of one class in each of two Selmer groups; the
   abstract's "Selmer rank at least two over Q(sqrt(delta(z)))" is correct, but the
   introduction should say that this is rank >= 1 for each of E_z and E_{729/z}
   (which the paper itself notes after the proof) rather than leave it to Section 5.

## 6. Minor comments

1. Abstract, l. 23--39: "a one-parameter family attached to the pencil" does not say
   how; one clause (E_u is three-isogenous to the elliptic curve in the intermediate
   Jacobian / discriminant data of the marked cubic) would help. Add the companion
   dependence (major 1).
2. Section 1, l. 42: w and d are introduced before the reader knows their role; d is
   then redefined as d' in Lemma 3.2 and as "d = 7" (a value) in Section 5, l. 906, and
   D denotes both a2 - 5b2 and the decomposition group (l. 1040) and D_h a curve.
3. l. 51: "It contains 7 and 3/2" is proved only in Section 2 with input from
   Section 6; say so.
4. l. 76--83: the introduction says "at 23 one cycle has a nonzero graph evaluation and
   the other has zero"; name which (A = 0, B = 1 at 23; A = 3, B = 0 at 97) as in the
   table at l. 609.
5. Section 2, l. 264--267: "Base each map at the common line ... keep the five edges
   indexed by the last label, in that paper's order" is not a definition. See major 1.
6. l. 272: "with its degree" (pushforward of [S_h]) should say that the product map may
   fail to be generically injective and the pushforward is taken with multiplicity.
7. l. 279--289: note that Pi commutes with pushforward along isogenies (they preserve
   the origin), so Pi A_u = A_u and Theorem 3.4(1) applies to A_u, B_u; this is used
   silently in Lemma 3.5. Also, [-1] acts by -1 on Sym^5 h^1, so Z_h = 2 Pi Y_h in the
   Chow group of the motive with rational coefficients; the antisymmetrisation is
   cosmetic and this could be said.
8. Theorem 3.4(3), l. 519--539: "integral at a place v" for a marking h; "the reduction
   of Z_h" is not defined in the statement (specialisation of the cycle over the
   completed local ring). The symbol G is later reused for the Galois group (l. 650).
9. Remark 4.3: the "formal operators" are defined by matching names and, as the remark
   says, are induced by nothing. The first paragraph can be cut to two sentences
   (psi-hat_* psi_* = 3^5; the span is preserved; A +- B are not distinguished). The
   second paragraph (the sign at 653 is a labelling artefact) is the useful part. In
   l. 817--820 the two sides of the relation live in E_7(F_653)[7] and
   E_{27/7}(F_653)[7]; say that they are compared through psi.
10. Section 3, l. 675--693: Zywina's theorem is stated for a polynomial; say explicitly
    that the Galois group of its splitting field over Q(u) is G, including any constant
    extension, and that the "smaller splitting group" fibres are exactly those with
    proper specialisation image. The last sentence on integers (O(sqrt(H) log H)) is a
    result and could be promoted to the theorem statement.
11. Lemma 5.3: the split into potentially good and potentially multiplicative cases is
    needed for H^1_g = H^1_f but not for the cycle class: Nekovar--Niziol applies to
    every E'. Either drop the Niziol paragraph or say it is an independent second proof.
    Lemma 3.2's second sentence is then a special case of Lemma 5.3; say so.
12. l. 946--955: state that V' is de Rham (needed for the Bloch--Kato formula) and that
    the formula is being applied over Q_7, with D_cris taken over Q_7.
13. l. 1057--1059: "chi_delta is nontrivial on G, since delta has a simple zero at
    729/5" shows delta is not a square in Q(z); to conclude that delta(z) is a
    non-square at full-image z, say that chi_delta is a coordinate of G. Fine as is, but
    one more clause helps.
14. Theorem 5.1, last step: the finite condition at places of K above p != 7 is
    automatic because the classes over Q_p are zero (Lemma 3.1); Lemma 3.1 is stated
    only for Q_p. One sentence.
15. Section 8, l. 1266--1316: move the proof of Proposition 8.1 to directly after its
    statement and put the Observation after the proof.
16. Prop. 8.1: the product over p | P is restricted to p >= 7 while the count over
    p | ND allows p = 5; explain (5 never divides P for coprime a, b because 2 is a
    non-residue mod 5). State the integral model and its c_4, c_6 explicitly instead of
    "gives an integral model in a, b".
17. l. 1318--1330: the density of the three-disk condition predicts about 1380 parameters
    of height <= 4000; the paper reports 1297. Plausibly a boundary effect since
    4000 < 11155, but a word of explanation would pre-empt the question.
18. l. 1357--1359: "the value x of B at 419, which was not computed". A reader will ask
    why; say that the determinant does not need it, or compute it.
19. Appendix A, l. 1404--1413: "five raw logarithms read at four elements h_2, h_5,
    h_5', h_3 of A_5" is not intelligible without [Rudd, Lemma 3.8] (which element
    gives two logarithms?). The symbol h is overloaded (marking h, group elements h_i,
    vectors h_p, pair (h, epsilon) at l. 1034). At l. 1424--1426 say whether the printed
    r at 167 are before or after the factor 4.
20. Table 2: for u = 9/5, p = 149 the two markings are printed as one line "+-16" with
    one r; say that the two r coincide, as is done by listing both lines elsewhere.
21. Section 7, l. 1127--1132: the heading sentence says the argument "fails" with CM; it
    is the method that fails, the statement may still hold. Reword.
22. l. 1198--1215: specify that the relation is in CH^3 tensor Q of the total space
    after shrinking Spec R, so that Fulton 10.1 applies to rational equivalence classes.
23. Related work, l. 241--249: the description of [RuddTower] is long relative to its
    role here; and with [Rudd] it makes three interdependent preprints. One sentence is
    enough.
24. Bibliography: [Rudd] and [RuddTower] have no year field and print the date only in a
    note; [Stacks] hard-codes Tag 0H4M in the entry; [Zywina], [MartinWatkins],
    [Helfgott] are cited as arXiv versions although published versions exist
    (Helfgott's is unpublished; the other two should be checked).
25. Title: "Selmer Rank in a Symmetric Fifth-Power Family" does not name the family or
    the bound; consider "Selmer rank at least two in ...".
26. `verification/README.md`: the fibre u = 78/25 in `family-transfer` is not in the
    paper; its stated imported rows (0,-1), (3,0) differ in the sign of B from the
    paper's (0,1), (3,0). Either explain (a relabelling under u -> -u or a generator
    choice) or remove.
27. `verification/README.md` says the release check does not regenerate the graph sums.
    The paper says the same; good. State the SageMath version used for the full replay.

## 7. Recommendation

Minor revision, conditional on the companion paper.

Reasons. Every argument I could check is correct, including all printed arithmetic in the
tables and the independent recomputation of the point counts, Frobenius determinants and
identities. The local lemma at seven, the Fricke exchange and the twisted z-line
statement are genuine additions; the density theorem is a clean if formal consequence of
the seed. The dependency table and the separation of proved, imported, certified and
numerical material are exemplary. The requested changes are expository and structural:
make the imported construction and Theorem 3.4 parseable without the companion (major
1), settle whether the progression lies in U (major 2), supply the compatibility lemma
behind the family class (major 3), and bring Section 8 to the standard of the rest or
shrink it (major 4). None of these threatens a stated theorem. The condition is
substantive: the paper has no independent content without [Rudd], whose graph functional
and computer-assisted seed rows I have not seen; acceptance should wait on that paper
being refereed. If the journal will not consider the pair together, the recommendation
becomes major revision, with the revision required to import enough of the companion to
stand alone.

## Process detail and disclosure (separate list)

- AI assistance disclosure: present, in the manuscript (unnumbered final section,
  l. 1479--1486) and in the README, with identical wording.
- Manuscript: no mention of reviewers, referees, drafts, forecasts, registration timing,
  corrected mistakes or internal task identifiers. Borderline items: "Version of December
  2026" for the companion (appropriate); "which was not computed" (l. 1359, a
  computation-scope aside); "the Ergodis kernel" (l. 1372, an internal tool named
  without reference or availability statement in the paper).
- README.md: none of the listed process terms. "left open by the companion paper" is
  mathematical, not process.
- `verification/README.md` and `verification/progression-inputs/README.md`: tooling
  history asides ("archived native/Evolve controls", "Ergodis has no power-series
  layer", "Their original execution order was native, then Evolve, then independent
  Fraction replay", a `$HOME/src/ergodis/nix` path). These are internal-workflow
  details and should be rewritten as plain replay instructions.
- Two files in the paper directory, outside the files I was asked to read but shipped
  alongside them, contain internal identifiers and process language:
  `claim-proof-novelty-ledger.md` ("round C1372", `notes/C1369/report.org`) and
  `literature-audit.md` (`notes/C1357/...`, "Round 3", "Unrefereed"). If the directory
  is published as is, these should be removed or scrubbed.
