# Referee report: "A Second Leading-Term Comparison for a Symmetric Fifth Power"

Cold read, 5 December 2026. Material read: `papers/sym5-fano-second-fibre/sym5_fano_second_fibre.tex`
(complete, including the appendix, the disclosure and `refs.bib`; the file has no `\input`s),
`README.md`, `verification/README.md`, `verification/height-inputs.md`, the two short index files
`claim-proof-novelty-ledger.md` and `literature-audit.md` (headers and source list only), and the
small text records `verification/analytic/tail.txt` and `sym5.local`. I ran
`bash verification/replay.sh` (PASS, a few seconds) and an independent recheck script of my own
(mpmath, 50 digits, plus exact integer arithmetic). After the first pass I was also given
read-only access to the public companion mirrors under `~/src/math-papers/`; I used the built
PDFs of `sym5-fano-heights` (HEAD adf9def) and `sym5-fano-family` to compare the imported
statements with the companion text. Section 3.5 records exactly which companion statements were
checked and which were not. No drafting history, earlier review or response was consulted.

## 1. Summary and contribution

The paper studies one elliptic curve, E: y^2 = x^3 - 3024x - 26136 (the fibre u = 3/2 of a
one-parameter family from a companion preprint), and two homologically trivial codimension-three
cycles A, B on E^5 built from Fano surfaces of cubic threefolds. It forms

    q = L''(Sym^5 E, 3) / (2 Omega R),

where R is the absolute determinant of the Beilinson-Bloch height pairing of A, B and Omega is a
Deligne period, and reports:

1. Theorem 1 (direct comparison): given retained computer outputs (heights, L-series sums) and the
   assumed analytic properties of L, q lies in an interval of relative half-width 1.13e-6 that
   contains q_* = 405/29^3.
2. Corollary 2: with a separate enclosure |L(3)| < 4.26e-10 the relative error drops to 8.1e-9.
3. Proposition 3 and Corollary 4: under the Bloch-Kato leading-term formula and several further
   hypotheses (L(3) = 0, the rational Selmer group is spanned by the realizations of A and B,
   finiteness of the Bloch-Kato quotients, nondegenerate height), q I^2 is an explicit
   {2,3,5,29}-number times s_f, hence a rational q lies in one of eight square classes 29a(Q^x)^2
   with denominator prime to 7.
4. A bounded search: among reduced fractions of that shape with numerator and denominator at most
   10^6, 31 lie in a coarse enclosure and only q_* lies in the direct interval.

The paper is explicit that exact equality, rationality of q and vanishing of L(3) are open. The
contribution is one further data point, of the same kind as the 176c2 example in the companion
heights paper, at a fibre where the multiplicative prime, the sign of the discriminant and the
arithmetic "shape" of the candidate differ.

## 2. Significance and scope; positioning

Numerical tests of the Beilinson-Bloch conjecture in rank two at a central point, with heights of
explicit cycles of codimension greater than one and with all local Tamagawa data specified, are
rare, and a second independent instance has real value: it tests that the first agreement was not
tuned to one curve. The observation that the candidate equals c_29/8, with the same odd part
3^4*5 of the inertia matrix as at 176c2, is the most interesting structural remark in the paper
and is correctly labelled as an observation.

The scope is narrow. Everything substantial (construction of the cycles, the height frames, the
finite-place method, the kernel evaluator, the leading-term normalization) lives in three
unrefereed preprints by the same author. This paper on its own is a specialization plus a
computation; a journal would have to decide whether it stands as a separate article or belongs as
a section of the heights paper. I regard it as publishable as a short companion note only if the
companions are refereed in parallel.

The related-work paragraph is fair and appropriately modest: Gross-Zagier, Zhang and
Yuan-Zhang-Zhang as proved rank-one identities; Golyshev, Golyshev-Kerr and
A'Campo-Bekki-Horawa as numerical comparisons; Buhler-Schoen-Top, Martin-Watkins and
Dummigan-Watkins for symmetric powers. No priority claim is made, which is right. Two remarks:
(a) the paper does not say what distinguishes it from A'Campo-Bekki-Horawa and Golyshev-Kerr in
one sentence (central point and height pairing versus non-central point and regulator); (b) I
could not verify three bibliography entries that carry very recent arXiv numbers (Gu
2609.33223, A'Campo-Bekki-Horawa 2612.03407, and BGK 2512.07431); the editor should confirm them.
Newton-Thorne II (Publ. IHES 134, 117-152, Theorem A) is cited correctly for non-CM forms.

## 3. Correctness

### 3.1 What I rechecked from the printed numbers (all reproduce)

| Item                                         | Paper                                   | Recheck                                         |
|----------------------------------------------|-----------------------------------------|-------------------------------------------------|
| Discriminant, j                              | positive; split mult. at 29, v(q_E) = 3 | Delta = 2^10 3^10 29^3, j = 2^14 3^2 7^3 / 29^3 |
| a_5, a_29                                    | -3, split                               | -3, +1                                          |
| N = 2^18 3^10 29^5                           | 317499070821433344                      | same                                            |
| gamma(3)                                     | 1/(4 pi^6) (verification README)        | same                                            |
| gamma(19)/gamma(3)                           | 16! 17! 18! / (2^49 pi^48)              | same (1.1597528604e5)                           |
| (log g)'(3), (log g)''(3)                    | closed forms in proof of Cor. 2         | agree with numerical differentiation; C = 234.6091 |
| Finite + real = global heights               | Table 2                                 | all three lower endpoints reproduce             |
| R                                            | [231288910.339036595154, ...155]        | 231288910.33903659515483                        |
| 10^6 Omega via roots and AGM                 | [2.59451517164063688053, ...054]        | 2.594515171640636880532                         |
| 2 Omega R                                    | [1200.1651738137228113450, ...503]      | 1200.16517381372281134935                       |
| q interval from L'' interval                 | [0.016605828217084690, 0.016605865579298671] | same to all printed digits                 |
| relative error, Theorem 1                    | < 1.13e-6                               | 1.12497e-6                                      |
| relative error, Corollary 2                  | < 8.1e-9                                | 8.0781e-9                                       |
| Bands for q_*, q_2                           | 19.929759128892.., 19.933777886906..    | same                                            |
| Budget table sums                            | 2.24205e-5; 1.6100e-7                   | 2.242048e-5; 1.609963e-7; widths match          |
| Second-moment tail at sigma = 16             | < 9.453e-10                             | my bound 8.29e-10 (paper's is valid, slightly looser) |
| Central-value tail                           | 9.553e-8                                | 9.56e-8 at integer sigma = 17; consistent       |
| det of inertia matrix                        | 3^5 * 5! = 29160                        | same                                            |
| gcd of 5x5 minors with diag(29^(5-i) - 29^3) | 3240                                    | 3240 (and 1620 at p = 11)                       |
| Graph-row determinant mod 7                  | 20 = 6 mod 7                            | same                                            |
| Coarse q enclosure                           | [0.0165996, 0.0166121]                  | [0.01659967, 0.01661203]                        |
| Bounded search                               | 31 candidates, one in direct interval   | 31; only 405/24389; two smallest denominators 17400, 24389 |
| Global and 3-adic mod-2 image S_3            | asserted                                | cubic irreducible over Q, Eisenstein at 3 after a shift, disc class 29 nonsquare in Q_3 |

### 3.2 Proof steps checked

1. Identity (3), L''(3) = 4 S_2/gamma(3) + ((log g)'^2 - (log g)'') L(3). Correct: for Lambda = gL
   even about 3, Lambda'(3) = 0 and (1/g)'' = ((log g)'^2 - (log g)'')/g; the h^2 coefficient of
   the two-sided Cauchy expansion is 2 N^{3/2} S_2. Verified.
2. Kernel bound K_j(y) <= y^{-sigma} gamma(3+sigma)/sigma^j. Correct: gamma(3+z) is the Mellin
   transform of a positive density, so K_j(y) is the integral of that density against
   log(t/y)^j/j! on t > y, and L^j/j! <= e^{sigma L}/sigma^j. The proof states this in one clause;
   it deserves two sentences.
3. Divisor-sum bound sum_{n<=x} d_6(n) <= x sum_j C(5,j)(log x)^j/j!. Correct; the induction
   closes via Pascal's rule.
4. Order statement ("if L(3) = 0 then the order is exactly two"). Correct and elementary.
5. Corollary 2. The decomposition L'' = D_M + C(L(3) - L_M) + 4R_2/gamma(3) is correct, as are the
   closed forms and the arithmetic.
6. Proposition 3, bookkeeping: prod c_v / 4 = 2^{8+k_2} 3^{4+k_3} 5/29^3 follows from the table of
   local factors; with q = (J/I^2) s_f prod c_v/4 this is (4). Verified.
7. Dual index. 10 T subset T' subset T gives 10 S subset S' subset S and J = 2^{j_2}5^{j_5},
   0 <= j <= 2 in rank two. Correct.
8. Parity. For odd l != 5 the pairing on T_l is perfect and skew; with Flach's theorems the
   finite quotient carries a nondegenerate skew, hence (odd order) alternating, form. Correct as
   an application, subject to the import (see 3.3).
9. Saturation at seven. The argument (no invariants in T/7T, so H^1(Q,T_7) is torsion-free;
   independent reductions exclude 7 | I_7) is correct given the imported proposition.
10. Corollary 4 and the two valuation discussions for q_* and q_2 (17400 = 2^3 3 5^2 29;
    v_5 equation 2 v_5(I) - v_5(s_f) = 3 + j_5). Correct. q_* is in class a = 5, q_2 in class a = 6.

### 3.3 Proved here, imported, or only computed

Proved in the paper (and correct as far as I can check): items 1-5, 7, 9, 10 above; the exact
rational assembly of R, Omega, the quotient and the search (also replayed by the supplement).

Imported:
- Cycles, their Abel-Jacobi independence mod 7 and the "no invariants" lemma (family, Prop. 7.1,
  Lemma 3.3). The statement is not quoted; only the two specialization rows are given.
- Height frames and finite-place method (heights, Props. 2.1, 5.15), and the leading-term
  formula (heights, Prop. 7.3), on which the whole of Proposition 3 is modelled. Neither is
  restated; "Follow the proof of [heights, Prop. 7.3]" is not a proof a reader can check here.
- Newton-Thorne Theorem A: stated accurately. What it yields is automorphy; the functional
  equation with the specific conductor, root number +1 and bad Euler factors additionally needs
  local-global compatibility at 2, 3, 29 and the correctness of the PARI/GP output. The paper's
  (H3) and abstract correctly call these assumed, but Table 1 calls continuation and functional
  equation an "Imported theorem" (see major comment 3).
- Dummigan-Watkins Prop. 3.3(1) (period) and Prop. 4.2 (the factor 29^{-3} at l = 29),
  Bloch-Kato Thm 4.1(iii) and Prop. 3.8, Flach Thms 1 and 2. None is quoted; for DW Prop. 4.2 in
  particular the reader cannot tell what exactly is being imported or in which normalization.
- The local factors at 2, 3 and infinity are justified by one-line sketches referring to
  [heights, Prop. 7.2]. I could not verify the exact powers 2^3, 2 and 8. Note that Corollary 4
  and the search are insensitive to them (2 and 3 are free in the square class); only the
  displayed formula (4) and the "c_29/8" reading depend on them.

Only computed or checked for consistency (not reproducible from the supplement):
- the three finite height coefficients (1) on this fibre;
- the real Green integrals of Table 2;
- the truncated sums D_M, L_M, the kernel tables, and the 653099301 traces;
- the scalar enclosure of L(3);
- conductor, gamma shifts, bad Euler factors, root number.
The replay script verifies hashes and the downstream rational arithmetic only. Two contours and
two cutoffs share the implementation, as the paper says.

### 3.4 Points where the argument is incomplete or unclear

(a) The factor at 29. The text fixes T = Sym^5 T_l(E)(-2) and a Frobenius lift
(x, y) -> (29x, y). On x^{5-i}y^i this gives eigenvalue 29^{3-i}, so 29^{-2} on the free quotient
y^5, and Frobenius-minus-one columns proportional to 29^{5-i} - 29^2. The paper instead uses
29^{-3} on the free quotient and columns 29^{5-i} - 29^3, "after clearing the twist". The paper's
choice is what one gets from H^1(I, T) = T_I(-1), i.e. one further Tate twist on the inertia
coinvariants, and I believe it is right; but that identification is never stated, and the
difference is not cosmetic: with exponent 2 the gcd of minors is 72, with exponent 3 it is 3240
(I computed both; at p = 11 they are 360 and 1620). Since the headline observation is
q_* = c_29/8, the derivation of 3240 must be made airtight.

(b) Same paragraph: "Its unit part is a cube, since gcd(3,28) = 1" is offered as the reason a
diagonal Frobenius lift exists for every l != 29. It handles l = 3 only. For l = 2 and l = 7
(which divide 28) the Kummer class of the unit part need not vanish; a diagonal lift still
exists because one may modify the lift by a power of the inertia generator, 3 being an l-adic
unit. That sentence is missing.

(c) Theorem 1 says the (H2) enclosures are "listed in Appendix A", but the appendix lists only
half-widths. The enclosures (or midpoints) of D_M and L_M are not printed anywhere in the paper,
so the L'' interval cannot be reconstructed from the text.

(d) Hypotheses of Proposition 3: "I and J are finite products" and "the dual basis being
identified by the polarization" are stated loosely. The regulator R/(I I') with I' = I/J uses that
the same cycles serve as a basis on the dual side; this is where the polarization and the
elementary divisors (1,5,10,10,5,1) enter, and it should be written out rather than inherited.

None of (a)-(d) is, to my reading, an error; each is a gap in what is on the page.

### 3.5 Imported statements compared with the companion text

Checked against the companion PDFs in the public mirrors:

1. [family, Prop. 7.1] and [family, Lemma 3.3]: both exist under those numbers and say what the
   paper uses. Prop. 7.1 is the fibre u = 3/2 itself (z = 261, w = 81/29, same Weierstrass
   model), with graph primes 167 and 223, rows (4,3) and (0,5), determinant 20 = 6 mod 7, and the
   vanishing of invariants of T/7T from det(1 - F_11) = 6 mod 7 (a_11 = 0, which I confirmed by
   point count). Lemma 3.3 is the "no invariants plus independent reductions implies rational
   independence" statement. The retained `family-graphs/rows.json` contains the matrix
   [[4,3],[0,5]] for primes [167,223]. One detail to reconcile: the family proof says the
   calculation "takes the two half-traces", whereas this paper defines A, B as full traces
   "without division by two". A factor of two does not affect the mod-7 argument, but the paper
   should say which classes the rows refer to, since I is defined for the full traces.
2. [heights, Prop. 2.1] and [heights, Prop. 5.15]: both exist under those numbers (the pairing
   in a frame; "Primitive rational mixed frame"). I checked existence and subject only, not the
   proofs.
3. [heights, Prop. 7.3] and [heights, Prop. 7.2]: THE NUMBERS DO NOT MATCH the public heights
   paper at HEAD adf9def. There, 7.3 is a lemma on the five-adic dual map, 7.2 is a theorem on
   the dual index at five, the local-factor statement is Proposition 7.8 and the conditional
   leading-term equality is Proposition 7.9. Either the mirror lags the cited version or the
   citations (which occur in the abstract-level introduction, Section 1, Section 4, the proof of
   Proposition 3 and the table caption) are stale. This must be fixed or pinned to a version.
4. Content of the heights leading-term proposition (7.9 in the mirror): hypotheses (named
   rank-two bases, dual basis via cup polarization, finite realization comparisons, nondegenerate
   height, finite index products, finite s), the regulator R/(I I') with I' = I/J, and the
   determinant-line normalization agree with what Proposition 3 here assumes and uses. The
   176c2 values 1620/1331, 180 | I, j_5 = 1 and q_0 = 1/(2^13 11^3) quoted in the paragraph
   "What the second fibre tests" agree with that text.
5. Content of the heights local-factor proposition (7.8 in the mirror), split multiplicative
   prime: the companion states explicitly "On these coinvariants Frobenius acts by its twisted
   coefficient action divided by 11" and uses a non-diagonal Frobenius lift (x,y) -> (11x, y+x).
   This confirms the reading in 3.4(a): the extra twist is the missing sentence here, and the
   present paper silently replaces the companion's lift by a diagonal one with an incomplete
   justification (3.4(b)).
6. The same proposition does NOT cover the fibre-specific local factors claimed here "by the
   arguments of [heights, Prop. 7.2]":
   - at 2 the companion's argument is an explicit computation for the 176c2 cubic
     (Newton polygon, a specific nonsquare delta) giving c_2 = 2^{1+k_2}; here the claim is
     2^{3+k_2} for a different curve, with a different count ("eight invariant cosets");
   - 3 is a prime of good reduction at 176c2, so the companion contains no argument at all for
     additive reduction at 3 (c_3 = 2 * 3^{k_3} here);
   - c_infinity = 1 in the companion and 8 here; the companion uses DW Prop. 3.3(2), this paper
     Prop. 3.3(1).
   So the factors at 2, 3 and infinity on this fibre are new assertions supported only by the
   one-line sketches in the table. As noted, they move only powers of 2 and 3 and so do not
   affect Corollary 4 or the search, but they do affect formula (4) and the statement
   q_* = c_29/8 as an arithmetic reading.

Replayability of imported computations:

7. This paper's `verification/replay.sh`: ran, PASS.
8. Family replay (`sym5-fano-family/verification/replay.sh`): not completed; it needs `gp` and
   `Singular` on PATH (I supplied PARI ad hoc and it then stopped at Singular). I did not enter
   the paper's own development shell. The retained rows were inspected instead (item 1).
9. Green integration and finite-place derivations for this fibre: the directory
   `verification/family-heights` exists at the pinned commit 6293ccab of the heights repository
   and is absent at its HEAD, as `height-inputs.md` says. I confirmed presence at the commit and
   absence at HEAD; I did not check out or run it.
10. The L-series evaluator `ergodis-tools` is not on this machine's PATH and is not in any of
    the mirrors I was given; the native summation is not replayable from public material.

Not checked: the proofs of any companion statement; [Rudd] (the Selmer paper) entirely; the
Dummigan-Watkins, Bloch-Kato, Flach, Burns-Flach and Newton-Thorne statements against their
sources (Newton-Thorne Theorem A from memory only); the `sym5-griffiths-tower` and
`sym3-bst-comparison` mirrors (not cited by this paper).

## 4. Exposition and organization

The paper is short, the claims are scoped carefully, and the dependency table (Table 1) plus the
"What the supplement checks" paragraph are a model of stating a trust boundary. The repeated,
explicit statements of what is not proved (rationality, equality, vanishing, no height bound) are
appropriate.

Weaknesses:

1. The paper is not self-contained to a degree unusual even for a companion note. The cycles are
   never defined beyond "full projected traces of the direct and reciprocal marked Fano surfaces";
   "chordal-normalized direct frame", "primitive mixed frame", "norm-normalized reciprocal frame",
   "Fricke image", "graph rows", "monomial quotient lattice", "tangent monomials" are used without
   definition. Section 2 is unreadable without the companions open.
2. The coarse cutoff-10^10 enclosure serves no mathematical purpose. Enumerating shape-allowed
   fractions in the coarse interval and then intersecting with the direct interval is equivalent
   to enumerating in the direct interval. The figure "31" has content only as a rough density.
3. The local-factor table compresses five separate arguments into fragments.

Abstract and README lede. The README's bold lede plus the following sentences are the abstract
verbatim, so they agree. Against the four requirements:
- Object: stated (the curve, L(Sym^5 E, s), the two Fano cycles). "A second fibre of the Fano
  family" is opaque to a cold reader; the cycles' ambient variety (E^5) is not mentioned.
- Result: stated with numbers (405/29^3, 1.13e-6). The sharper 8.1e-9 appears in the README body
  but not in the abstract.
- Mechanism: "certified enclosures and the functional equation" is accurate but thin; it does
  not say that the heights are finite-place terms plus validated real integrals.
- Boundary: stated ("Exact equality and central vanishing remain open"; local data and
  functional equation assumed). However "Under the conditional Bloch-Kato leading-term formula, a
  rational ratio lies in one of eight square classes" omits the other hypotheses of
  Proposition 3: L(3) = 0, that A and B rationally span the motivic group, finiteness, and
  nondegeneracy of the height. As written the abstract overstates what the conjecture alone gives.
- "We prove ... agrees with" is a strong verb for a statement whose hypotheses are retained
  computer outputs that the supplement does not regenerate.

## 5. Major comments

1. Reproducibility of the primary inputs. Every non-trivial number in Theorem 1 comes from a
   computation the supplement does not repeat: the Green integrals (driver available only at a
   pinned commit of another repository, described as absent from its current sources), the
   finite-place coefficients (derived in org files of that commit), and the L-series summation
   (needs a "derivative-enabled ergodis-tools executable", described as an external dependency;
   only a binary hash is given). The paper is candid about this, but a referee cannot certify the
   theorem's hypotheses. Please either publish the evaluator source and a pinned build recipe, or
   reproduce at least the L-function side at reduced precision with independent public software
   (PARI/GP lfun or Dokchitser's ComputeL at 10-12 digits would already be an independent check
   of L''(3), of the sign, and of the smallness of L(3)). Likewise an independent non-validated
   recomputation of one real height entry would add much.

2. The factor 3240 at 29 (3.4(a),(b)). State H^1(I,T) = T_I(-1) and the resulting Frobenius
   eigenvalues explicitly, give the 5x10 matrix, and repair the diagonal-lift argument for
   l = 2, 7. State Dummigan-Watkins Prop. 4.2 exactly, including its normalization, since a
   Tamagawa factor with negative 29-adic valuation needs explanation for a non-specialist.

3. Status of the functional equation and local data. Table 1 ("Imported theorem") and the
   abstract / (H3) ("assumed") disagree. Say precisely what Newton-Thorne gives, what additional
   compatibility is needed to identify N, the root number and the bad factors with the PARI/GP
   output, and whether PARI's symmetric-power local data at the additive primes 2 and 3 are
   proved or heuristic. Also report a numerical functional-equation test (e.g. evaluation with
   two different smoothing parameters, or the agreement of the cutoff-10^10 and cutoff-1.46e10
   midpoints); the supplement has the data but the paper does not use it as evidence for (H3).

4. Calibrate the uniqueness statement. The paper gives no null expectation. By my count roughly
   1.1e4 reduced fractions with entries up to 10^6 lie in the direct interval without the shape
   condition; with it, the expected number is about 31 x (3.7e-8 / 1.24e-5), about 0.09, in the
   direct interval and about 7e-4 in the refined one. These figures (or better ones) belong in
   the paper, together with the statement that q_* was identified after the computation. In the
   same vein: the midpoints of both printed L'' intervals (19.92975912889229) agree with
   q_* x 2 Omega R = 19.92975912889244 to about 8e-15 relative, seven orders beyond the certified
   radius. This uncertified agreement is the strongest evidence in the paper and is not
   mentioned; it should be reported, clearly labelled as uncertified. It also suggests the
   certified radius is dominated by a pessimistic tail bound (d_6 majorant), which the authors
   could tighten.

5. Joint-test caveat. The finite coefficients (1), in particular the non-integral
   -(3040/9) log 29 and the good-prime term 144 log 11, are fibre-specific computations that are
   neither proved here nor replayed. The agreement of q with q_* is therefore simultaneously the
   only check of those coefficients and the evidence for the conjecture. The paper should say
   this, and should say what independent check of (1) exists (for example, frame-independence:
   the README mentions an alternative frame giving 496/45 at 29 with a compensating real term; a
   recomputation in that frame would be a real test).

6. Self-containment. Restate (not re-prove) [heights, Prop. 7.3] and [family, Prop. 7.1,
   Lemma 3.3] as numbered imported statements with their hypotheses, define the cycles A, B and
   the three frames in a paragraph each, and expand the local-factor table at 2, 3, infinity
   into short proofs or precise citations. As it stands Proposition 3's "formula" step is a
   pointer.

   Two specific defects found on comparison with the companion (section 3.5): the citations
   "[heights, Proposition 7.3]" and "[heights, Proposition 7.2]" do not match the numbering of
   the public heights paper (7.9 and 7.8 there); and the local factors at 2, 3 and infinity are
   attributed to "the arguments of" a companion proposition that treats a different curve, at
   which 3 is a good prime and the real factor is 1. Those three factors need their own proofs
   here, or the paper should state that only their {2,3}-primary nature is used and prove that.

7. Abstract hypotheses. Add the missing hypotheses of Proposition 3 to the abstract and README
   sentence on square classes (see section 4).

## 6. Minor comments

1. Abstract, l. 23: "We prove from certified enclosures" - consider "Assuming retained certified
   enclosures ..., we show".
2. l. 60-63: "it is 8/(2 pi)^3 times a monomial in the real and imaginary periods" - give the
   monomial U^6 V^3 here; define "primitive" real period (with positive discriminant the real
   locus has two components and conventions differ by 2, i.e. by 2^6 in Omega).
3. l. 92-93: "excludes 289/17400" appears in the theorem before the reader knows why that
   fraction matters.
4. l. 99-101: Table 1's fifth row includes "bounded search", which Theorem 1 does not use; and
   the imports used by Proposition 3 (DW Prop. 4.2, BK Thm 4.1(iii), Prop. 3.8, Flach) are not
   rows of the table although the text says the criterion "adds the tenth" row only.
5. l. 140-141: "a real Tamagawa factor eight" and "a factor eight to Omega" - make clear these
   are two different eights.
6. l. 143-150: this sentence defines I, J_5, s_f by forward reference; move the definitions up or
   the discussion down.
7. l. 204: "reciprocal parameters z = 261 and 729/z = 81/29" - the formula for z in terms of u is
   only in `verification/height-inputs.md`.
8. l. 211-213: "Its two specialization rows are (4,3) and (0,5) modulo seven" - rows of what?
9. l. 224: "The good prime 11 occurs in the mixed frame" - explain in one sentence why a prime of
   good reduction contributes (the supplement's explanation via (u^2-5)/11 is clear).
10. l. 227-228: "its Fricke image 18" - say u -> 27/u.
11. Table 2: headers "a <= r <= a + 10^{-18}" - r and H are not otherwise defined; the heights
    are printed to 12 places but R to 12 places after nine integer digits, which needs the
    18-place real entries; say so.
12. l. 250-251: note that negative definiteness is the sign predicted by the Hodge index
    conjecture for codimension three, a free consistency check.
13. l. 265: quote DW Prop. 3.3(1) in their notation and state the dictionary.
14. l. 295-298: Euler factor at 29 - say Frobenius convention (geometric) once; it recurs in
    Section 4.
15. l. 306-309: Dokchitser's method is cited, but the kernel tabulation described in the
    appendix is the author's own; say what is taken from Dokchitser.
16. l. 328-329: add the two-line justification of the kernel bound (3.2 item 2).
17. l. 373: "|C| < 330" while C = 234.61 (appendix). Using an enclosure of C would improve the
    Corollary's half-width from 1.61e-7 to about 1.2e-7; explain the loose constant or tighten.
18. l. 384-389: good paragraph; move its content into the Corollary's statement ("same
    coefficients, independent truncation").
19. l. 396: "monomial quotient lattice" - define (Sym^5 as coinvariants of the tensor power).
20. l. 413-416: the definition of k_p is too compressed to be usable.
21. l. 455-463: "eight invariant cosets", "no diagonal three-torsion" - undefined jargon.
22. l. 544: v_7(q) = v_7(s_f) is moreover even; harmless but worth saying.
23. l. 551-553 and 645-647: see section 4 item 2; drop the coarse enclosure or motivate it.
24. l. 564-566: list the 31 fractions (or at least their denominators) in a table or point to
    the supplement file that lists them.
25. l. 623-628: "A second run regenerated the certificate byte for byte, which shows only that
    the computation is deterministic" - fine, but belongs in the supplement.
26. l. 632-640: the phrase "the native record attributes" is supplement vocabulary.
27. Bibliography: `Rudd`, `heights`, `family` need repository or arXiv identifiers that a journal
    can archive; `MartinWatkins` was published (ANTS VII, LNCS 4076, 2006); `YuanZhangZhangTriple`
    is a manuscript URL; `BurnsFlach`, `NewtonThorne`, `BuhlerSchoenTop` use a `doi` field while
    the others use `note` hyperlinks, which will typeset inconsistently in `plain`.
28. README "Reproducing the comparison": "a successful replay certifies the arithmetic built on
    those outputs" is the right sentence; consider making it the first.
29. `verification/README.md` line 99: "The exact determinant assembly is independent of the
    numerical assembly of the endpoint records" is unclear.

## 7. Recommendation

Major revision.

I found no error. Every number I could recompute from the printed data reproduces, the analytic
identities and tail bounds are correct, and the conditional arithmetic is correct given its
imports. The paper is also unusually careful about what it does not claim. The reasons for
"major" rather than "minor" are structural: (i) the hypotheses of the main theorem are computer
outputs that cannot be regenerated from public material (major 1); (ii) the one new local
computation, the factor 3240, has a gap in its written derivation on which the value depends
(major 2); (iii) the status of the functional equation is stated inconsistently (major 3);
(iv) the evidential weight of the result is not calibrated and its strongest piece of evidence
is omitted (major 4, 5); and (v) the paper cannot be read or refereed without three unrefereed
companion preprints, two of its companion citations carry numbers that do not match the public
companion, and the local factors at 2, 3 and infinity are not actually covered by the companion
argument they cite (major 6). All are fixable without new mathematics. Acceptance should be
conditional on the companions' refereeing.

## Process detail and disclosure check

AI assistance disclosure: present, both in the manuscript (unnumbered final section) and in
`README.md`, with identical wording.

Process detail found:

1. Manuscript: no mention of reviewers, referees, drafts, forecasts, registration timing,
   corrected mistakes or task identifiers. Mild residue only: the cutoff-10^10 "coarser
   enclosure" (ll. 551-553, 645-647) reads as a leftover of the order in which runs were made;
   "A second run regenerated the certificate byte for byte" (l. 624) and "the native record
   attributes" (l. 634) are run-log vocabulary.
2. `README.md`: clean. Build-pipeline wording ("byte-for-byte clean build of the PDF",
   `make release-check`) is acceptable in a README.
3. `verification/README.md`: "archived derivative certificates", "The archived derivative cutoff"
   (ll. 24, 92) and file names `archived-*.json/.cert`; production timings (l. 120). Chronology
   rather than mathematics; rename to "coarse" or "cutoff-1e10".
4. `verification/height-inputs.md`: "historical height supplement", "historical driver",
   "streamlined current height sources", "no new Green integration or geometric regeneration was
   performed for this guide" (ll. 146-169). This is version-history narrative and should be
   rewritten as a plain statement of where the code lives.
5. `literature-audit.md` (tracked in the paper directory): contains internal task identifiers
   (C1343, C1355), paths under `notes/`, a local cache path under `/tmp/persistent/...`, and
   read-depth bookkeeping. If this file ships with the public repository it is the main
   process-detail leak; remove it from the public tree or strip those references.
6. `claim-proof-novelty-ledger.md`: no identifiers or review history; its title and "No priority
   or literature-absence claim is made" are internal-ledger register but harmless.
7. The manuscript's `\coverage{absent}\imports{...}\evidence{...}` macros expand to nothing and
   do not appear in the PDF; they are visible in the public TeX source only.
