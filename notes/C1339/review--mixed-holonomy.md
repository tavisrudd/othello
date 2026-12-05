# Referee report

**Manuscript:** *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, Tavis Rudd, December 2026, 98 pages.

**Reviewed PDF SHA-256:** `2a49936d8837a49ec0257db78f15e4ccfe09f5c25c12df2a2b02953dd731885c`.

**Scope:** I read the entire supplied PDF. This is an independent manuscript-only review: I did not inspect the supplement, companion papers, source code, previous reports, or external references. Statements imported from those sources and the reported outputs of finite computations are therefore assessed for their role and mathematical plausibility, not independently certified here. Page references below are the printed PDF pages.

**Recommendation:** Major revision before acceptance. The manuscript contains substantial and potentially publishable mathematics. I did not find a decisive mathematical contradiction in the exceptional gluing/cup argument, the primitive mixed potential and its additive periods, or the strict dyadic-disc argument. Those arguments contain real proofs, not merely numerical tests. My recommendation concerns the presentation and verification of an unusually large theorem package, the need to make its conditional diagonal component independently usable, and several proof details identified below. It should not be interpreted as a finding that the mixed correction is false or that G3 has been proved.

## Summary and contribution

The main unconditional geometric calculation, relative to the explicitly imported marked maps and height formalism, is the finite height matrix in Theorem 1.1: the only nonzero finite term is `(496/45) log 11` in the second diagonal entry. The manuscript also identifies the mixed archimedean entry through transport of normal functions and an arithmetic frame correction of `144 log 11`. The two diagonal archimedean entries, and therefore the displayed determinant and comparison with the central second derivative, remain conditional on G3. The analytic enclosure of the normalized derivative is independent of those diagonal assumptions. The arithmetic discussion does not identify the real quotient with a rational number: it establishes a conditional determinant-line criterion, proves divisibility of the cycle index by 180, and isolates unresolved dyadic and global arithmetic factors.

This distinction is fundamental. The manuscript is not a proof of the Beilinson–Bloch leading-term identity for this motive. It is a finite height computation, a mixed height computation, a conditional full regulator computation, and a detailed arithmetic analysis of what an exact identity would require. In this form the contribution is interesting. The precision of the numerical agreement is striking, but the mathematical content is the normalization and geometric comparison that precede interval division.

## Strengths

1. **Normalization is treated as mathematics.** Proposition 2.1 tracks the projector, inversion, polarization, field degree, and Haar mass. Lemma 2.4 and equation (4) address the dyadic scalar instead of assuming that primitive integer coefficients automatically normalize a potentially good Gauss point. The distinction between one marking and a full trace is also explicit.

2. **The tropical count has geometric support.** Sections 2.3–2.5 give a local degree argument, chart coverage, a slope calibration, actual offsets, and a worked crossing. The two counters share geometric inputs, and the text says so. Their agreement is consequently described as a check of enumeration, not a second proof of the input geometry.

3. **The source isolation does not infer exactness from a small residual.** Pages 32–35 construct a polynomial degree bound and an integral denominator; pages 78–79 derive existence of a solution from the geometric Betti class before the interval fit isolates its coefficients. This is the correct logical order. The separate fixed-source residual is explicitly not used to prove exact compatibility.

4. **The mixed argument includes global steps often omitted in such a calculation.** There is a common proper model, a boundary comparison, a normalization of auxiliary traces, a primitive rational frame, a growth argument for its Haar mean, and a separate additive-period argument for the continued potential. The final mixed correction is not obtained by guessing a logarithm from the target numerical value.

5. **The arithmetic limitations are unusually explicit.** Table 1, Proposition 5.28, Proposition 7.3, and Problem 8.1 distinguish G3, realization assumptions, finiteness, rationality, exact equality, and the unknown dyadic volume. Section 8 also distinguishes a finite search from rational reconstruction and its coverage model from a probability that the conjecture is true.

## Major points requiring revision or focused verification

### 1. Make the theorem dependency structure shorter and formally closed

Locations: Table 1, pp. 3 and 25; Comparison 3, pp. 67–77; Proposition 5.28, p. 82; Table 3, p. 93.

The manuscript labels G2 as proved and G3 as assumed, but the corresponding proof occupies more than fifty pages with substantial forward references. In particular Proposition 5.4 uses the chordal calculation embedded in Comparison 3, as well as Lemmas 5.24 and 5.27. A reader must establish that the invoked portions are proved independently of the surrounding G3 discussion. On my reading this can be done: the chordal argument at eleven is separately proved, and the product-support and node-chart lemmas are genuine lemmas. Nevertheless, the current organization makes the distinction needlessly difficult.

I recommend a standalone theorem for the mixed arithmetic-frame identification, listing precisely the imported inputs and finite computations, and a separate conditional theorem for the diagonals with numbered G3 clauses. Give a compact dependency diagram or table showing which propositions use each clause. Move the proved chordal-at-eleven and node-chart results out of the conditional comparison, or explicitly mark them as independent lemmas there. This is an exposition requirement, not an allegation of a circular proof.

The diagonal assumptions must remain assumptions. In particular the strict mixed discs in Lemma 5.22 do not establish the uniform diagonal assertions on the entire closed disc `v2(z+27) >= 4`, nor do they establish the ternary node comparison. The present text recognizes this; the revised theorem structure should make the separation immediate.

### 2. State the analytic endpoint estimate used at multiplicative cusps as a lemma

Locations: Lemma 5.18, p. 57; Proposition 5.19, p. 59; the paragraph following the mixed residue calculation, p. 80.

The additive-period proof has the right structure. At a multiplicative cusp, regular source coefficients and logarithmic period growth imply integrable derivatives and finite sectorial limits. The affine relation then gives `c_i = (I-M)b_i`; since the jumps and monodromy are real, a real shift removes the affine part. The endpoint returns by symplectic invariance, and the Chen integral around a shrinking circle tends to zero. At good punctures the regular gauges give zero period upstairs, while a purely imaginary residue of the gauge differential gives a real circle integral and hence zero change in the real potential. This addresses additive holonomy, rather than just curvature invariance.

The separate growth argument in Proposition 5.19 invokes an “affine-split endpoint estimate” whose printed justification on p. 80 is only the assertion that the constant term lies in the nilpotent kernel and the endpoint is `O((Im tau)^(-5))`. This estimate is credible for the single symmetric-fifth unipotent block, but it is one of the inputs excluding an additional harmonic logarithm. It deserves a short explicit calculation in a unipotent elliptic basis: display the real projection of a kernel vector modulo `F^0`, the resulting cup estimate, and the treatment of the positive-order logarithmic terms. The reader should not have to reconstruct that estimate from the implementation.

I classify this as a missing printed derivation of a plausible local estimate, not evidence of a nonzero period. In particular I found no basis for claiming that Lemma 5.18 leaves arbitrary real periods unaddressed.

### 3. Tighten the global model and compact-cup presentation

Locations: Lemma 5.6 and Propositions 5.7–5.8, pp. 43–48; Lemmas 5.9–5.11 and Proposition 5.12, pp. 48–51.

The global argument appears substantially complete. The ample bundle issue is handled correctly: equality of Néron–Severi classes alone would not suffice, and p. 47 explicitly symmetrizes the local ample line bundle to identify its generic restriction with a power of the fixed product polarization. Common powers and section modules are then glued, and the closure in the projective bundle supplies the prescribed completions. The graph argument extends inversion and the relevant translations. This is more than a collection of incompatible local models.

The boundary comparison also has a defensible chain. Weighted tropical cancellation is converted into refined restrictions on toric components; component detection uses weights to eliminate the remaining kernel on the reduced normal-crossings fibre; the source with zero restriction may vary between boundary fibres. The compact lift is selected by its Frobenius eigenvalue, not by an arbitrary choice of local primitives. The arithmetic incidence is moved to a finite-field probe before applying the cohomological pairing.

For a journal version, isolate two technical assertions that currently pass very quickly: (a) the precise flat-completion statement ensuring that the scheme-theoretic closure in the glued projective bundle has exactly the prescribed completed models, and (b) the supported-cohomology projection formula used in Lemma 5.10 for a normal-crossings boundary. A brief algebraic proof of (a) and a precise formulation of (b) would prevent readers from mistaking these for unjustified gluing or smooth-boundary assumptions.

The final normalization should remain explicit. Equation (18) has two distinct signs—the inversion on relative degree five and the sign from commuting the base one-form—and distinct factors `N`, 32, and the normalized cover trace. I checked the numerical consequence: `32 * 3840 * 144 = 17,694,720`, and division by 16 gives the claimed target scalar order. These factors should not be compressed into a generic appeal to functoriality.

### 4. Give the strict dyadic-disc proof a separate statement of its geometric and analytic inputs

Locations: Proposition 5.16, pp. 54–55; Lemmas 5.20–5.22, pp. 60–67.

The finite-support argument is considerably stronger than a content check on a single specialization. Away from `{2,3,7,11}`, smooth source models and extension of the based maps exclude horizontal support through the generic closed target fibre. At three the transformed reciprocal cubic is checked using the cubic itself together with its derivatives, appropriately for characteristic three. At seven the reciprocal chordal limit is treated with a fixed support and a degree-exhaustion argument. These are the geometric ingredients needed to turn a rational frame normalization into a prime-support assertion.

At two, the use of the strict discs `v2(u-7)>1` and `v2(u+7)>1` is essential. The square-root recentering, the regular cover, the interpolation of a rotation on the full finite flat two-torsion scheme, and the identification of both possible kernel schemes are material steps. The proof does not simply identify characteristic-two geometric points and infer the kernel scheme. Likewise, the common boundary argument does not assume that either strict disc contains the other or that their constants agree merely because their closures meet. It uses the rational abscissa norm and continuity of its Gauss norm at the common Berkovich boundary point; deck norm one then forces the common constant to vanish.

I found no definite mathematical failure in that chain. For readability and verification, state explicitly a lemma that the good Gauss valuation is constant on each strict disc once the uniform support statement on the regular cover is proved, followed by a lemma comparing the two constants through a rational norm in common abscissa coordinates. Also state explicitly which coefficient extension is fixed throughout and why every point of each disc lifts to the chosen cover. These facts are present in the proof but scattered among the kernel calculations.

This result must not be advertised as the full diagonal dyadic comparison. The quantifiers and parameter domain differ, as the manuscript itself notes.

### 5. Independent computational audit remains necessary for acceptance

Locations: Proposition 2.7, pp. 14–16; Proposition 3.1, pp. 17–19; pp. 35–37 and 51–53; Lemma 5.22, pp. 63–66; pp. 71–72 and 79–84; Table 3, p. 93.

The PDF reports many exact ranks, determinant gcds, orbit computations, rational recurrences, interval solves, and tail bounds. It supplies algorithms and selected witnesses, but the actual retained matrices, complete tables, and interval records are in the supplement. That is an acceptable computer-assisted format, provided the journal obtains an independent replay and archives the exact evidence. The printed manifest hash is useful.

This review has not performed that audit. In particular, my assessment of the dyadic kernel proof accepts the reported finite module computations as inputs, and my assessment of the exceptional cup accepts the recurrence output modulo `11^90` and the degree ledger as inputs. The distinction should remain visible in any editorial decision. A successful lightweight replay would validate aggregation and arithmetic on retained inputs; it would not independently establish their geometric provenance. The regeneration checks and the geometric arguments require separate attention, as Table 3 already indicates.

## Comments on the remaining sections

**Section 2.** The finite theorem is the most self-contained part of the paper. The fixed-radius degree lemma counts scheme-theoretic lengths and addresses coincident sheets, and the worked wall crossing is useful. The scalar normalization is part of the result, not cosmetic. I found no numerical inconsistency in the final conversion from the signed wall sum to `(496/45) log 11`. The imported marked-map calibration remains indispensable.

**Section 3.** The source-Jacobian formula is an interesting alternative route, and the distinction between the algebraic section and the fitted complex theta section is properly stated. It is not an independent numerical validation of the transported diagonals: the common scale and elliptic correction remain unevaluated. Because this section does not enter the transport, it could be shortened or moved to an appendix. Lemma 3.3 and the admissibility argument are substantial enough that their hypotheses and interpretation of the limiting arithmetic Chern functional deserve a specialist check; nothing in the main mixed computation should silently depend on them.

**Section 4.** The global mixed-height zero follows from conjugation, whereas the local Haar zero requires the deck-normalized frame. Both are supplied. The statement that an arc of zeros does not determine the target potential is appropriate. The CM decomposition does not determine the diagonal anchor height, and the manuscript correctly avoids using it that way.

**Section 5.1 and Comparison 1.** The source computation carefully separates a derivative from a flat lift. The singular-sweep argument gives a reason why no extra contribution comes from the contracted point or component intersections; it is not merely an integration over a convenient open subset. The integral denominator construction is ambitious and should receive specialist verification along with the cited filtered comparison. In particular the normalization of `c3(O_Z)=2[Z]`, the symmetric quotient, and the three gauge denominators are consequential, even though the final denominator is deliberately generous.

**Section 6.** The analytic calculation states its continuation and Euler-factor imports, distinguishes the sharper bound using central vanishing, and supplies separate coefficient-tail, discretization, truncation, and binning errors. The primitive anti-real period is explicitly distinguished from the imaginary part of a tilted basis vector. These are strengths. Acceptance of the decimal enclosures still requires the computational audit above.

**Section 7.** This section contains significant arithmetic beyond recognition of a numerical rational. The primal/dual distinction and `I'=I/J` are essential; the factors at two and five cannot be treated as if the monomial lattice were self-dual. The deduction `180 | I` is logically independent of the numerical agreement, subject to its stated finite-realization assumptions. The unresolved dyadic absolute volume is not fixed by knowing a relative primal/dual index. The criterion in Proposition 7.3 has the appropriate conditional form. The arguments importing the rank-one elliptic five-primary result and the rank-one exponential determinant comparison require verification against those sources, which were outside this review.

**Section 8.** The finite search is explicitly bounded, and the parity-free treatment of two and five is welcome. The coverage fraction is only a measure under a stipulated logarithmic null model. It is not an additional 45-digit proof of arithmetic rationality, and the manuscript says this. I would reduce the discussion of unreplayed integration pilots, which contributes little to the certified theorem.

**Section 9.** The residual independence arguments provide useful examples beyond the principal fibre. The unbounded numerical central sums are properly described as observations without certified total errors. They should remain separated from the proved lower bounds.

## Minor and editorial points

- The label “G2 (proved)” beside “G3” suggests a missing G1. Rename the proved mixed theorem and the remaining diagonal hypothesis in the final organization.
- Give the explicit numerical mixed height in the introduction as a separate established consequence, while retaining the G3 qualification on the determinant. Currently the opening foregrounds the conditional determinant more strongly than this additional proved result.
- Many symbols are reused: `G` for a group and a rational quotient, `P` for several polynomials and points, `R` for a determinant and local rings, and `W` for cycles and coordinates. The introductory warning helps, but local notation tables at the long comparisons would help more.
- The source-Jacobian pilots and their sampled uncertainties, pp. 23 and 92, could be moved to a clearly secondary computational note. They do not bear on the certified intervals.
- The novelty claims on p. 2 are qualified and carefully delimited. They still require a literature check beyond this PDF-only report.
- Specify consistently whether “proved here” means proved relative to the named companion results and certified computations. Table 1 mostly does this already; the abstract and theorems should use the same scope.
- Retain the distinction between exact rational or integer output, an interval enclosure, and an approximate diagnostic such as the midpoint singular value on p. 79. This distinction is currently correct.

## Editorial conclusion

The manuscript has a coherent mathematical program and several substantial safeguards against normalization errors. In the three areas specifically audited here, I see explicit mechanisms for global compatibility, zero real additive periods, and finite prime support, including the strict dyadic boundary comparison. I do not recommend reopening those points merely by asserting that local computations cannot determine a global constant: the manuscript provides additional global arguments directed precisely at that issue.

Before publication, the paper needs a clearer separation of its unconditional and conditional theorems, a printed derivation of the multiplicative endpoint estimate, tighter statements of the gluing and boundary-cohomology steps, and independent computational verification. The remaining G3 assertions are genuine assumptions and limit the full regulator claim. Subject to those revisions and successful verification, the work would merit serious consideration as a substantial computer-assisted arithmetic geometry paper, rather than as a proof of the complete leading-term conjecture.
