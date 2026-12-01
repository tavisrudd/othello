# Independent cold referee report on C1308 (symmetric fifth of 176c2)

**Date:** 2026-12-01 · **Reviewer:** Fable, cold read · **Object reviewed:** `notes/C1308/` at
commit `ed24203ed` (dated summary `2026-12-01-research-summary.md`, the `report--*.org` files and
the certificate bundles).

**Reading protocol.** This report was drafted and written to disk before opening
`2026-12-01-cold-referee-report.md` or `2026-12-01-referee-response.md`. The comparison section at
the end was appended afterwards and does not alter the body. The folder was treated as read-only.
I read in full the reports that carry the two headline claims (basis reader, unconditional basis,
rational pair at 97, seven-adic descent, conditional basis, relative class number, Hecke value
estimate, Selmer and central value, central vanishing base change, order two at 29, joint Frobenius
and period, localized comparison, analytic-rank referee, the calibration and arithmetic-diagonal
sections of the C1307 Frobenius-intersection report, and most of the inertia and Fricke reports).
The mirror-field, Heegner, Miller and polarization reports were sampled, not audited. Statements
below about those are about status and exposition only.

## Summary and contribution

The work makes two headline claims about the elliptic curve 176c2,
`E: y^2 = x^3 - x^2 - 77x + 289`, and the motive `Sym^5 h^1(E)(3)`.

1. **Selmer basis theorem (claimed unconditional).** Two explicit codimension-three cycles `A`, `B`
   on `E^5`, defined over the rationals and built from the Fano surfaces of lines of two reciprocal
   members of Hartlieb's icosahedral pencil of cubic threefolds, have étale Abel–Jacobi classes that
   form a `Z_7`-basis of the saturated Bloch–Kato Selmer lattice of `T = Sym^5 T_7(E)(-2)`.
   - Lower bound: Frobenius-graph evaluations of the reduced cycles at 23 and 97 give a
     `2 x 2` matrix with unit determinant modulo seven.
   - Upper bound: the residual representation `T/7` sits inside the representation induced from a
     character of the octic line field `K` of `E[7]` (this uses `5 = 7 - 2`). Shapiro and Kummer
     theory turn `H^1(Q, T/7)` into a character component of `M^x / M^x7` for a degree-48 field
     `M`. That component is units (dimension four) plus a class-group term `delta`. One ordinary
     condition at 7 and one moment condition measured at 65731 cut the units to dimension two. The
     class-group term is removed by a relative class-number formula together with a certified
     enclosure of `|L_K(1, psi)|^2` for an order-six Hecke character, which isolates a single
     rational value by a lattice-packing bound on the unit index.
2. **Analytic order (claimed as a working proof only).** The functional equation and a certified
   enclosure `40.146611 < L''(3) < 40.146971` give `ord_{s=3} L(Sym^5 E, s) in {0, 2}`
   rigorously. To exclude zero, a nonzero 29-adic Fano class is carried to
   `F = Q(sqrt 3, sqrt -11)`, and a rank-zero implication of Bloch–Kato type from Peng's preprint
   is invoked in contrapositive form. Because that preprint defers a cohomological hypothesis to an
   unwritten sequel, the notes supply their own proof of the needed case in ranks six and seven
   (inertia at 349, a reconstruction lemma, an integral singular-boundary lemma, a joint Chebotarev
   construction). Three companion twist values are certified nonzero to descend the vanishing to
   the rationals.

Around these sit a large number of secondary results and work in progress: density-one persistence
of the two classes in the reciprocal family, a Fricke-type operator with `(T/9)^2 = 3` making
Selmer groups over `Q(sqrt 94)` into `Q_7(sqrt 3)`-vector spaces, parity predictions on three
fibres, polarization and nonbirationality statements for the reciprocal cubics, an isogeny/trace
obstruction on the minus-nineteen twist of 324c2, and a long mirror-field/Heegner/Miller programme
at the supersingular seed.

## Significance and scope

If the Selmer basis theorem stands, it is a striking result. Complete determinations of a
Bloch–Kato Selmer group for a six-dimensional, weight-five, non-CM motive, with an integral basis
given by explicit algebraic cycles, are to my knowledge very rare. The closest classical precedent
is the numerical study of cycles on `E^3` against `L(Sym^3 E, s)` by Buhler, Schoen and Top, which
is cited in C1305 but never positioned against the present theorem. The two technical ideas that
make it possible are worth publishing in their own right:

- the observation that `Sym^{p-2}` of the mod-`p` representation is the kernel of a moment map on
  the Borel-induced module, which converts a six-dimensional descent into a Kummer problem with
  exactly four unit directions; and
- the removal of GRH from a degree-48 class-group question by certifying one octic Hecke `L`-value
  to eight digits on the line `Re w = 7` and using a packing bound to make eight digits enough.

The analytic statement, if proved, would be an explicit instance of rank equality in
Beilinson–Bloch–Kato at order two with a geometric basis. In its present form it is conditional on
unrefereed and partly unwritten automorphic input, and the notes say so.

The scope of C1308 has outgrown its card. The card title concerns quadratic twists and independent
cycles; the folder now holds sixty-odd reports written in three days, and most of the volume is the
mirror-descent programme, which has no theorem yet. The headline theorem is a small, clean part of
a large pile. That is a risk to the theorem: a reader cannot easily tell which reports are
load-bearing.

## Correctness, claim by claim

### C1. Lower bound: `A`, `B` independent modulo seven (credible; one fragile point)

*Logic.* For a good prime `p` with distinct Frobenius eigenvalues modulo seven, intersecting the
reduced cycle with two Frobenius graphs and pushing to the fifth factor gives a degree-zero
zero-cycle on `E` over `F_p`, whose Kummer class is a linear functional of the unramified
restriction of the global class. This is sound in principle: it is a cup product with two divisor
classes followed by proper pushforward, and it only needs compatibility of cycle classes with
specialization on the smooth proper model.

*How the functional is computed.* Not by direct intersection. The reports compute it through an
"arithmetic diagonal" identity on the Fano surface (C1307, transferred in the rational-pair
report, steps 1 to 4): the projected diagonal of `S x S` is lifted to arithmetic cohomology using
the inverse cup matrix, the ambiguity in `H^1(F_p, H^3)` is killed by an `A_5` isotypic argument,
and pulling back by twisted Frobenii turns cup products into weighted fixed-line sums. I followed
the argument and found no error. The isotypic step is right (after applying
`c = 1 - e_1 - e_W` only bidegree `(1,2)` survives, and `W` cannot pair invariantly with what is
retained), `60` is a unit at seven, and fixed points of twisted Frobenius have multiplicity one.
The calibration (degree sixteen for two disjoint edge maps, pairing scale four) is argued
geometrically and checked through the five transversals on a cubic surface.

*Concerns.*

1. **The determinant rests on an exact zero.** The matrix is `((0,1),(3,*))`. Its determinant is
   independent of `*` only because the entry `A` at 23 is exactly zero. That zero is the outcome of
   a nontrivial computation (raw coordinates `(3,4,5,4,4)` and `(1,4,3,2,4)` combine to zero), it
   is the same local computation as the `z = 81` test on the minus-nineteen twist (since
   `81 = -11 mod 23`), so it has no independent confirmation from a second fibre, and the
   rational-pair report itself remarks that at 23 "one invariant cup coordinate is lost". If the
   true entry were nonzero, one value of `*` in seven would kill the determinant. A null output
   should not be the load-bearing entry of the main theorem when the missing entry `B` at 97 (or a
   full row at a third prime) can be computed.
2. **Proof distribution.** The method is new and its proof is spread across two task folders in
   compressed numbered steps. Step 3 uses that `H^2` of the Fano surface with `F_7` coefficients is
   the exterior square of `H^1` after good reduction (index-two Albanese inclusion, torsion-free
   `H_1`); step 1 uses Néron extension plus separatedness to specialise the edge maps and the
   degree sixteen. These are plausible, but they need a self-contained write-up with the
   coefficient ring made explicit at each step.
3. **No direct control.** I did not find a check in which the same number is obtained by directly
   intersecting `f_*[S]` with the two graphs at a small prime, without cohomology. The two
   verifiers described as independent share the line enumerator and the cup-product translation.

*Geometric Griffiths independence.* The Hodge-level argument (algebraically trivial cycles come
from curves, whose `H^1` cannot map to the irreducible level-five summand; corestriction) is
standard and fine for non-CM `E`.

*Local conditions.* Vanishing of `H^1(Q_p, V)` for `p` not seven by weights and Tate duality, and
the crystalline condition at seven via good reduction and Nizioł, are correctly argued.

### C2. Upper bound: Selmer dimension at most two (credible; architecture checked)

I checked the following by hand and found them correct.

- The exact sequence `0 -> T/7 -> Ind chi -> W eps^3 -> 0` and its proof by dimension.
- Surjectivity of the mod-seven image (Frobenius at 3, transvection at 11).
- Local analysis: zero residual cohomology at 2 via the wild `-I`; at 11 the integral local group
  is cyclic of order seven and unramified (`v_7(11^3 - 1) = 1`); at 7 the theta-part of the
  permutation module on primes above 7 vanishes, so valuations need no separate treatment.
- The ordinary condition is a genuine necessary condition: evaluation at the unique stable line
  factors through the top graded piece, which is killed by the rank-three `T^+`; the Bloch–Kato
  finite part is the image of `H^1(Q_7, V^+)` with three positive weights; the congruence
  `u^342 = 1 mod P^3` is the correct test because `e = 2 < 6`.
- The moment condition at 65731 is the localization of a global condition (zero image in
  `H^1(Q, W eps^3)`), hence necessary. A strong internal sanity check is recorded: one moment
  coordinate vanishes identically on the four units, which matches the prediction that the relaxed
  seven-Selmer group of `E^(-7)` is at most one-dimensional. A convention error that broke
  equivariance would be unlikely to reproduce that.
- Unit rank four in the character component (equivariant Dirichlet with archimedean orbits
  `6,6,6,6,3`), and absence of `mu_7`.
- The exact sequence `0 -> ker(B|U) -> ker(B|H) -> Cl(M)[7]_theta -> 0` given that the two rows
  are onto on units.
- The class-number step. `R = N / [C:G']` with `N` a positive integer; an enclosure inside
  `(1 - 1/H, 1 + 1/H)` with `[C:G'] <= H` forces `R = 1`; then `v_7(N) = 0` because `[C:G']`
  divides an index prime to seven, so both faithful seven-class components vanish. The
  cancellation of denominators at 2 and 3 by `12^4` via `H^1` of units is a correct capitulation
  argument. The covolume identity (`|det Z|^2` in `(a,b)` coordinates) and the packing bound
  (convex symmetric body, half-body translates disjoint, `2^8 covol / vol`) are right, and the
  arithmetic `P_0 / 22776299 > 3.77e-8` matches the stated isolation interval.
- The analytic formula for `L(1, psi)`: the contour identity, the entire weight `g_c`, the
  reduction of the absolute gamma weight to a rational function of `t^2`, the tail bound
  `8 zeta(s)^8 sum_{p>B} p^{-s}` on `Re w = 7`, and the trapezoid error by strip shifting are all
  correctly set up. The gamma factor `Gamma(w)^4` and `D = sqrt(A)/(2 pi)^4` are consistent with
  signature `(2,3)` and opposite parities at the two real places. The closing identity
  `D^2 |L(1)|^2 = 256 |det Z|^2 / 290709` checks.

*Concerns.*

1. **Single shared intermediate.** The two quadratures (weights 10 and 11) differ in mesh and
   truncation but share the prime stream, the moment table, PARI and Arb. An error in the Euler
   factors at a positive proportion of primes would pass both. The recorded protections are
   comparisons of oriented factors with the ray character for primes up to 199 and at 65731,
   sampled traces, and a small product at three arguments. That is reasonable but thin for the one
   number that removes GRH. An independent evaluation of `L(1, psi)` to eight or nine digits by a
   different code path (for example PARI's `lfun` on the ray-class character, non-rigorous but
   independent) would close this cheaply, since the neighbouring admissible values are separated
   by `3.8e-8`.
2. **No positive control joining the two halves.** The lower bound (cycles, graph functionals) and
   the upper bound (units, Kummer theory) are never tested against each other. Now that the
   theorem asserts that the reductions of `A`, `B` are exactly the two-dimensional unit kernel,
   this is testable; see the first suggestion below. Until it is done, a convention error on
   either side would be invisible.
3. **Proof assembly.** The single-document reader is an include list. It is a good idea, but the
   proof still reads as a chain of dated working reports with superseded framing ("conditional",
   "candidate", "would prove"). The class-number argument in particular must be read across three
   reports in the opposite order to the one in which they were written.

*Verdict on C1 and C2 together.* I found no mathematical error. I regard the Selmer basis theorem
as probably correct and as a computer-assisted theorem whose weakest links are (a) the exact zero
at 23, (b) the unreplayed-by-anyone-independent octic value, and (c) the absence of a cross-check
between cycles and descent. "Unconditional" is accurate in the sense of "no GRH"; it should always
be accompanied by "computer-assisted".

### C3. `ord_{s=3} L(Sym^5 E, s) in {0, 2}` (accepted)

Entireness via Newton–Thorne, even functional equation, the contour formula for the Taylor
coefficients, and explicit tail, mesh and truncation bounds are standard and correctly stated. I
replayed the certificate (byte-identical). The three companion twist values over `F` are bounded
away from zero by the same method.

### C4. Exact order two (not established; correctly labelled a working proof, with exceptions)

The chain is: nonzero 29-adic class over `F` (C1-type computation at 71; fine) plus a rank-zero
implication over `F` at an admissible prime. The second ingredient is where the claim stands or
falls.

1. **Dependence on an unrefereed preprint whose key hypothesis is deferred.** Peng's Theorem 5.1.8
   is used through its proof, not its statement, because Hypothesis 3.2.3 is not available in ranks
   six and seven. Everything downstream inherits the status of that preprint's Sections 3.4 to 3.9
   and 5.1 and of the Liu–Tian–Xiao–Zhang–Zhu machinery it adapts.
2. **The in-house replacement for the hypothesis is a research-level theorem in a notes file.**
   Its individual lemmas hold up as far as I checked them:
   - the weak-eigencharacter lemma (a degree-at-most-`d` polynomial with more than `d` roots, then
     the invariant functional on the orbit span) is correct;
   - the reconstruction lemma on the connected component (spectral containment is Zariski closed,
     torus weights of `W` lie among those of `D`, the Hodge–Tate cocharacter separates them) is
     correct; the component-group part is plausible but written tersely enough that I could not
     certify it;
   - the "span" argument for `z(K)` (reductive Lie algebra, central element with nonzero
     determinant differential acting by a scalar) is correct, including `det V = eps^3`;
   - the integral boundary lemma is correct as an abstract statement given that Frobenius is the
     identity on the whole summand reducing to one, and the notes correctly observe that this needs
     exact characteristic-zero eigenvalues, which in turn needs the comparison theorem.

   What I could not verify, and what a specialist must: (i) that Lee's partial-Frobenius relation
   applies to exactly this datum, level and normalization, and the determinant-twist argument that
   fixes the choice between a place and its conjugate; (ii) that the multiplicity spaces have the
   asserted dimensions and Hodge–Tate multisets for every congruent constituent at every level
   used, which rests on the endoscopic classification for non-quasi-split unitary groups (the
   notes cite Kaletha–Mínguez–Shin–White and, through Peng, Chen–Zou; the status of the cited
   multiplicity formula for the inner forms in question must be stated explicitly, since it is
   itself not fully in print); (iii) the simultaneous prescription at both places above 349 inside
   Peng's globalization; (iv) the transfer of Peng's explicit reciprocity to the modified setting.
3. **Wording.** The dated summary is careful ("working proof", "pending independent
   verification"). Three places are not: the index card's scope paragraph ("The working proof on
   176c2 identifies the analytic order with the Selmer dimension"), the displayed equality opening
   the joint-Frobenius report, and the order-two-at-29 report, whose statement displays
   `L(Sym^5 E, 3) = 0` before the qualification. Each should be a conditional theorem with a named
   hypothesis.

*Verdict on C4.* Unproved. I found no error. The status label "working proof" is right; the
result must not enter a manuscript as a theorem without the specialist check the notes ask for.

### C5. Secondary claims (sampled)

- **Fricke operator.** `lambda_u lambda_v = [3]` from the differential, `T^2 = 3^5` on the
  symmetric fifth, hence `(T/9)^2 = 3` and a `Q_7(sqrt 3)`-structure on Selmer groups over
  `Q(sqrt 94)`. Correct and elegant. The good-reduction check at the inert prime seven is fine.
- **Density-one persistence.** The Hilbert-irreducibility argument through a finite quotient
  carrying the two cocycles is sound in outline; the exceptional-set bound is quoted from
  Cohen–Serre via Zywina.
- **Supercuspidal obstruction** (no symmetric power of degree at least four of a two-dimensional
  local parameter is supercuspidal): correct.
- **Parity table over `Q(sqrt 94)`** is conditional on a coefficient-field parity statement and is
  labelled so.
- **Mirror descent, Heegner point, Miller chain.** These are progress reports. Negative results
  are stated with their searched domains (multipliers 1 to 256; six-coordinate box of radius
  twelve), as required. No theorem about the symmetric fifth currently depends on them.
- **Family-level Griffiths statements (C1306)** are described as working arguments and were not
  reviewed.

## Reproducibility of the certificate bundles

Measured against `notes/research-reproducibility-conventions.md`.

*What is in good order.*

- Every file in the folder is tracked; `git status` on the folder was clean throughout.
- All checksum manifests in the folder verify, and every script, C and C++ source is named in at
  least one manifest with byte counts.
- Reports with computations carry a replay section with tool versions (Sage 10.9, PARI 2.17.3),
  the comparison target, and a statement of what the two verifiers share.
- I replayed, single-threaded, `admissibility_29.py`, `selmer_descent_fields.py`,
  `selmer_unit_basis.py`, `hecke_ray_character.py`, `selmer_relative_regulator.py` and
  `central_derivative.py`. All six reproduced their tracked JSON byte for byte, each in under a
  minute. (`selmer_class_bound.py` was still running when this was written; see the note at the
  end of the comparison section.)
- `/tmp` appears only as a scratch location for regenerated binaries and prime tables, never as
  evidence.

*Gaps.*

1. **The decisive number was not independently replayed.** `hecke_value_integral.json` needs two
   native programs and a stream of about twenty-one million primes. The stream and the moment
   table are recorded only as hashes. That is permitted for large intermediates, but the report
   should then name the durable location or state that they are regenerate-only, and should give
   the expected wall time. I did not run it.
2. **Evidence outside the repository.** Several Miller/modular-section reports cite files under
   `../../../ergodis-private/analysis/miller-grid/` and "native Ergodis" certifications. These are
   not git-visible here and are not pinned by hash in this folder. They support exploratory
   statements only, but as written they breach the bundle rule.
3. **Cross-task inputs.** The pairing scale four and the degree sixteen come from C1307 code
   (`calibration()`), and the nonvanishing of the infinitesimal invariant from C1305. The C1308
   manifests pin "earlier input manifests", which is good; the basis reader should list these
   cross-folder inputs explicitly in its certificate paragraph.
4. **Literature inputs are URLs.** Peng's preprint is pinned by arXiv version in most links, but I
   did not find it in the shared literature cache, and Lee's and Watkins's papers are linked on
   personal pages. For a result whose status depends on exact theorem numbers in a preprint, the
   bytes should be cached and hashed.
5. **Independence statements are candid but show real sharing.** Nearly every "second verifier"
   shares the field arithmetic or the line enumerator with the first. That is disclosed. It means
   that the bundle has reproducibility (same answer again) more than independent confirmation.

## Exposition and organization

- The dated summary is well written at the top (the first three sections give a reader the
  theorem, the two bounds and the status of the analytic claim in a page). It then degrades. The
  first item of the forward agenda is a single paragraph of several hundred words listing a dozen
  unexplained integers; no reader outside the session can use it.
- The reports are individually dense but candid about status, and nearly all carry a mystery
  ledger. Their titles and openings often preserve the order of discovery rather than the logic of
  the proof.
- Notation collides badly across reports: `A`, `B` are the cycles, two test inputs, a pair of
  rows, an elliptic curve `B = E^(-7)`, root curves `B_z`, and a prime bound; `K` is the octic
  field, `Q(sqrt 94)`, a kernel subgroup and a coefficient field; `L` is an `L`-function, a unit
  lattice and `Q(sqrt 94)`; `T` is a lattice, an operator and a cutoff; `H` is a bound, a Kummer
  space, a subgroup and a multiplicity space. A manuscript needs one table.
- "Two independent equations at 7 and 65,731" invites the misreading that 65731 carries a local
  Selmer condition. It is the place where a global moment condition is measured.
- The sprawl is itself an exposition problem: the folder mixes one finished theorem, one
  conditional theorem, several correct side results and a long unfinished programme.

## Major comments

1. **Remove the dependence on an exact zero.** Compute the missing entry `B` at 97, or a complete
   row at a further prime where both sources split, so that the determinant is a product of
   measured nonzero quantities or at least is over-determined.
2. **Cross-validate cycles against descent.** See suggestion 1. This is the single most valuable
   check available and it is cheap relative to what has been done.
3. **Independently confirm `|L_K(1, psi)|^2`** by a different code path to nine digits.
4. **Write the arithmetic-diagonal method as a theorem with a complete proof** in one place, with
   coefficient rings, the integrality of each projector and the specialization steps explicit, and
   add one direct-intersection control at a small prime.
5. **State the analytic result as a conditional theorem** with an explicitly named hypothesis
   (the localized comparison for the two unitary groups, plus the cited results of Peng and Lee as
   used), and fix the three places where the equality is displayed unconditionally. Record the
   publication status of every automorphic input, including the endoscopic classification for the
   inner forms.
6. **Split the task and the eventual manuscript.** One paper for the Selmer basis theorem and the
   cycle construction; a second, conditional, for the analytic order; the Fricke family and the
   mirror descent as separate work. Close or re-card the mirror programme so that C1308's gate is
   the theorem and its checks.
7. **Position the result in the literature** before any priority language is drafted: Buhler,
   Schoen and Top on `Sym^3`; Collino, Naranjo and Pirola on the Fano cycle; known Bloch–Kato
   results for symmetric powers. No priority sentence appears in the notes now, which is correct;
   one will be wanted, and it needs an audit under the literature conventions.
8. **Bring the private-repository evidence inside the bundle or mark those statements
   unreproducible here.**

## Minor comments

1. The basis theorem should say "computer-assisted" next to "unconditional", and list trusted
   software (PARI class group and unit certification of the octic, Arb, GMP).
2. In the Hecke-value report the section on recent GRH announcements is not used by the proof and
   makes extraordinary literature claims in passing. Move it out of proof-bearing documents or
   record it under the literature-audit conventions.
3. State once, in the theorem, which lattice is meant and that the integral statement depends on
   it; this is mentioned in the descent report but not in the reader.
4. The phrase "unit minor at 23 and 97 gives both the lower bound and the integral basis" hides
   that Nakayama is applied to the saturated lattice after the upper bound; the reader's last
   paragraph has it right.
5. The row at 23 measures one functional on a two-dimensional unramified quotient (indices 2 and
   5); say explicitly that the second functional is not used.
6. In the order-two-at-29 report the consequence `40.146790 < L''(3) < 40.146793` is conditional
   and should be displayed as such.
7. Replace links to personal web pages by stable identifiers.
8. The reader's export command is fine; a checked-in exported copy, regenerated by a script, would
   serve referees better than an instruction to run Emacs.
9. Several reports open with a sentence that the result "now" supersedes something. Move history
   to a final section.
10. The summary's sentence "The Selmer result is unconditional" is followed two sentences later by
    the analytic working proof; a one-line status table (proved / proved computer-assisted /
    conditional / open) at the top would prevent misreading.

## Suggestions, mysteries, and extensions

1. **A positive control that tests both halves at once.** With the theorem, the reductions of
   `A` and `B` span exactly the kernel of the two rows on the four units. For any good prime `p`
   whose Frobenius has the index-two eigenline, the graph functional restricted to that kernel is
   computable purely by Kummer theory (seventh-power residue symbols of the two kernel units at
   primes of `M` above `p`). Each prime where both `A` and `B` are measured then gives a point of
   the projective line over `F_7` on each side, and the two sides must agree up to one fixed
   projective change of basis. Four primes fix the change of basis; every further prime is a
   one-in-eight test of the arithmetic-diagonal method, the scale four, the half-traces, the
   isogeny transport and the descent conventions simultaneously. Eight primes would give
   overwhelming confirmation.
2. **Free corollary: the seven-part of the Bloch–Kato Tate–Shafarevich group vanishes.** The
   residual bound is on a space that contains the mod-seven Selmer group of `V/T`; dimension two
   with rank two and no torsion gives trivial seven-torsion in the Tate–Shafarevich group. This
   should be stated; it is a stronger and more quotable form of "integral basis".
3. **A Tamagawa factor of seven at 11.** The notes show `H^1(Q_11, T)` is cyclic of order seven.
   Together with item 2, the Bloch–Kato formula then predicts the exact seven-adic valuation of
   `L''(3) / (2 Omega Reg(A,B))`. That is a sharp, falsifiable target for the height computation
   already listed in the forward agenda, and it would detect whether `A`, `B` have been normalized
   correctly.
4. **Unexplained: why is `A` zero at 23?** The entry is an exact zero from generic-looking raw
   data. The deck involution fixes `A` and negates `B`; is there a sign or eigenline reason for
   the vanishing at 23 (for instance the functional factoring through the minus part)? If there is
   a structural reason it turns the fragile point of C1 into a proved one; if there is none, the
   entry should not carry the determinant.
5. **Unexplained: the unit index 290,709 = 81 x 3589.** The first units found had index divisible
   by a large prime in the relative units. Is 3589 an artefact of the search or does it reflect
   capitulation or a genus-type phenomenon in `M/K`? The exact vanishing of the first moment
   coordinate on units is explained (relaxed Selmer of `E^(-7)`); record that explanation as a
   proved lemma if the Tate–Shafarevich input can be certified, since it is the cleanest internal
   check of the descent.
6. **Independence of the coefficient prime.** `A` is shown nonzero at 7, 29 and 37; `B` only at 7.
   One more graph row at a prime suited to 29 would give rank at least two 29-adically, which is
   the natural hypothesis for any future use of a rank-one or rank-two converse over `F`.
7. **The `Sym^{p-2}` descent as a method.** For `p = 5` the same exact sequence treats `Sym^3`,
   where modified diagonal and Ceresa-type cycles on `E^3` and the Buhler–Schoen–Top tables give
   many test cases with a degree-24 field instead of degree 48. That is a cheap route to a family
   of analogous theorems and to a stress test of the whole pipeline on smaller fields.
8. **Third classes.** The mystery ledger records two reciprocal fibres with numerical central
   order three. Sign minus one with only two constructed classes is the sharpest open prediction
   in the family: either the two classes become dependent there (testable by the graph rows) or a
   third source exists. Running the descent on one of those fibres would tell which.
9. **Alternative attacks on `L(3) = 0`.** (a) An integrality route: a proven denominator bound for
   `L(3) / period` combined with `|L(3)| < 8e-6` (noted in the reports; the Rankin–Selberg
   identity with `Sym^4 x E` is the natural place to look). (b) A seven-adic route: the Selmer
   rank is now known at seven, so any proven parity or converse statement at seven for this
   motive would finish; Peng's theorem excludes seven only through the size hypothesis, and it is
   worth asking exactly which step needs `ell >= 14`. (c) A height route: positivity of the
   Beilinson–Bloch regulator proves nothing about `L`, but a Gross–Zagier-type identity for Fano
   cycles in this pencil would.
10. **What Terence Tao might ask.**
    - What is the smallest statement here that is certainly true, and can it be isolated in ten
      pages with one certificate? (Probably: rank at least two, and rank at most two given one
      eight-digit number.)
    - The upper and lower bounds agree at two. Is that a coincidence of this curve or is there a
      structural reason, such as the deck and Fricke involutions pairing the classes, that would
      make "rank exactly two" generic in the reciprocal family when the sign is plus one? What is
      the distribution of `delta` and of the unit-kernel dimension as `u` varies?
    - The eight-digit isolation succeeded because the index bound was about `2.3e7`. How does that
      bound scale with the regulator, and is there a regime in the family where it fails, forcing
      a different idea?
    - The exact sequence for `Sym^{p-2}` has cokernel `E[p]` twisted. Does the connecting map
      relate the symmetric-fifth Selmer group to the `p`-Selmer group of the twist `E^(-7)` in a
      way that gives a parity relation for free?
    - Can the two-row test be replaced by the full local condition at seven (three conditions, of
      which one is used), giving an a priori bound without the moment condition and thereby an
      independent proof?
    - Is the zero at 23 telling us that the Frobenius-graph functional sees only one of the two
      eigenlines of a hidden involution?

## Editorial recommendation

**Major revision**, with the two headline claims treated separately.

- *Selmer basis theorem:* likely correct and important. Acceptable after major comments 1 to 4
  (measured determinant, cross-validation against the descent, independent confirmation of the
  octic value, and a self-contained proof of the graph-evaluation method). None of these asks for
  new ideas; they convert a convincing computer-assisted argument into one a referee can sign.
- *Exact analytic order two:* not acceptable as a theorem. It should be presented as a conditional
  result with a named hypothesis until the localized comparison and the transferred reciprocity
  argument have been checked by a specialist in the cohomology of unitary Shimura varieties. The
  unconditional content (order zero or two, with certified curvature and three nonzero companion
  values) is sound and should be stated on its own.
- *Everything else in the folder* should be separated from the theorem before submission.

The reproducibility discipline is well above the usual standard for this kind of work and is the
main reason the first recommendation is as positive as it is.

## Comparison with the prior cold referee report

Written after the body above was on disk, and after then reading
`2026-12-01-cold-referee-report.md` (the Neon cold read) and `2026-12-01-referee-response.md`.
Nothing above was changed in response.

### Where we agree

- The Selmer basis theorem and the analytic order-two argument must be separated, and the analytic
  half is conditional on unrefereed input and needs specialist checking. Both reports recommend
  major revision for it.
- The architecture of the descent (exact sequence, local analysis at 2, 7, 11, the two rows, the
  `12^4` cancellation, the packing bound, the contour identity) checks line by line. The prior
  report and I verified largely the same steps and found no error in them.
- The reconstruction lemma, the supercuspidal obstruction, the cocycle identity in the joint
  Frobenius construction, the abstract boundary lemma and the Fricke identity `(T/9)^2 = 3` are
  correct.
- The exposition is fragmented and must be consolidated; the mirror/Miller programme should stay
  out of a first paper.

### Where we disagree

1. **Status of the Selmer basis theorem.** The prior report grades it "solid / unconditional",
   recommends acceptance subject to consolidation, and calls every step "unconditional, deeply
   original, and computationally certified". I recommend major revision for this half as well. My
   reasons are not errors found but verification gaps that the prior report does not raise: the
   determinant depends on an exact zero at 23; the graph-evaluation method is a new theorem with a
   proof spread across task folders and no direct-intersection control; the octic `L`-value rests
   on one prime stream shared by both quadratures; and the cycle side and the descent side have
   never been tested against each other. A referee who "verifies" a computer-assisted theorem by
   reading the prose and checking hashes has confirmed artifact identity, not correctness. The
   response document makes the same distinction ("This checks artifact identity"), which I think
   is the right reading.
2. **Venue language.** The prior report assigns the theorem to the very top journals and calls it
   "a genuine landmark". I agree that it is striking and rare. I would not make venue claims before
   a literature audit and before the checks above; the prior report offers no comparison with
   earlier work on cycles and `L(Sym^3 E, s)`.
3. **Breadth of "solid" verdicts.** The prior report marks the polarization theorem, the Guéré
   audit, the 324c2 census, the isogeny obstruction, the adelic-inversion result and the elliptic
   rank-two theorem as "completely rigorous" or "airtight". I did not audit those reports and make
   no claim about them either way. I note only that a single cold pass certifying that many
   independent theorems in a corpus of this size should be read as "no error noticed".
4. **Where the analytic gap lies.** The prior report's two major objections (Hermitian-space
   compatibility at the second place above 349; the datum in Lee's theorem) are specific and
   useful, and the response answers both plausibly. I did not raise the first one independently.
   I had flagged Lee's applicability as something a specialist must check, and after reading the
   response I still regard it as unverified by anyone with the paper open at the theorem's
   hypotheses, though no longer as an unaddressed objection. My view is that the larger exposure is
   elsewhere: the dimension and Hodge–Tate multiset of each multiplicity space depend on the
   endoscopic classification and multiplicity formula for non-quasi-split unitary groups, whose
   publication status neither the notes nor the prior report records; and the whole of Peng's
   reciprocity argument is taken on trust. The response's own mystery ledger says the same about
   the second point.

### What the prior report found that I missed

- The Hasse-invariant question at the second place above 349 (now answered by singleton packets).
- The imprecision about the Satake root (plus or minus one versus plus one), since corrected in
  the text I read.
- Detailed reading of the polarization, census, adelic-inversion and Heegner reports, with seven
  concrete minor corrections, all accepted in the response.
- It verified the manifests it describes as "all 15"; the response and I both count 62 in the
  folder, all passing. This is a discrepancy in the prior report's count, not in the artifacts.

### What I found that the prior report does not mention

- The load-bearing zero entry at 23 and its lack of independent confirmation.
- The absence of any positive control linking the graph functionals to the Kummer-theoretic
  description of the same classes, and the concrete multi-prime test that would supply one.
- The shared prime stream behind both `L`-value enclosures, and a cheap independent check.
- Free corollaries: vanishing of the seven-part of the Bloch–Kato Tate–Shafarevich group, and a
  Tamagawa factor of seven at 11 giving a sharp seven-adic prediction for the height regulator.
- Reproducibility gaps: evidence cited from a private sibling repository; uncached preprint
  inputs; shared code between nominally independent verifiers.
- Actual replays: six core certificates regenerated byte-identically (the prior report
  spot-checked JSON and hashes; the response reran three other certificates).
- Three places where the analytic equality is displayed without its condition.
- Notation collisions, and the unused GRH-announcement section inside a proof-bearing report.
- Extensions: the `Sym^3` analogue at `p = 5`, the sign-minus-one fibres with numerical order
  three, a 29-adic second class.

### Changes of mind after reading them

One. In C4 I listed "the simultaneous prescription at both places above 349" as unverified without
saying why it might fail. The prior report's Hasse-invariant formulation is the right way to state
that risk, and the singleton-packet answer in the response and in the revised joint-Frobenius
report (which is the version I read) is, as far as I can judge, a correct resolution of that
particular point. I therefore downgrade item (iii) of C4 from "unverified" to "addressed; still
worth a specialist's confirmation". My other findings and my recommendation are unchanged.

### Note on files changing during this review

The dated summary, the basis reader and the referee response carry modification times a few
minutes before my first hash snapshot of the folder. Between that snapshot and the completion of
this report no file in the folder changed other than this report, and the folder's commit stayed at
`ed24203ed` (an unrelated C1309 commit landed on the branch meanwhile). The six replays listed in
the reproducibility section completed with byte-identical output. The seventh,
`selmer_class_bound.py` (the small-prime-ideal relation and Belabas–Diaz y Diaz–Friedman check),
finished after the body was written, in about five minutes, and also reproduced its tracked JSON
byte for byte. A final hash snapshot taken after that replay again showed no change to any other
file in the folder.
