# Independent referee report

**Manuscript:** *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, Tavis Rudd, December 2026, 96 pages.

**Reviewed PDF SHA-256:** `478e7b4225c03d57efeaf4b2e5f0a3e9607817a1fbd5832e7047e3c630ba06f9`.

**Editorial recommendation: accept subject to minor revisions, with the stated diagonal hypothesis G3 retained.** I find no decisive mathematical error in the mixed-entry argument. On the manuscript’s stated imported results and finite computer-assisted checks, the complete mixed arithmetic correction is established; I do not find an additional unacknowledged mixed-prime hypothesis. This assessment does not upgrade the determinant or leading-term comparison to an unconditional theorem.

## Scope and abstract of the report

I read the complete manuscript, including Sections 1–9 and the references, using only the supplied PDF. I did not consult the source files, supplementary records, prior reports, or cited works, and did not replay the computational certificates. Consequently this is a mathematical assessment of the proof and verification specification in the paper, not a separate certification that every retained computational output regenerates successfully.

The paper computes the normalized finite height matrix of two projected Fano cycles on the fifth power of an elliptic curve, constructs and continues their normal functions, proves the mixed frame correction, and gives a conditional numerical regulator and leading-term comparison. Its principal finite contribution is the second diagonal term `(496/45) log 11`. Its mixed construction combines an arithmetic exceptional intersection, compactly supported rigid cohomology, a normalized rational family frame, and arithmetic support arguments at the exceptional primes. Separately, it obtains an analytic enclosure for the central derivative and analyzes the integral lattices and local factors entering a conditional Bloch–Kato identity.

The substantial geometric distinction is between a primitive family potential and the target arithmetic frame. The manuscript addresses that distinction at the mixed entry rather than using numerical agreement to choose the scalar. The resulting correction is `144 log 11`, with no contribution from 2, 3, or 7. The diagonal arguments remain under G3, and the final rationality and exact leading-term equality remain open. These distinctions are mathematically appropriate.

## Evaluation of the whole manuscript

The work is substantial and potentially valuable. Section 2 gives a genuine local intersection calculation, with source charts, slopes, offsets, multiplicities, an explicit crossing, and conversion factors. The separate counters are presented as sharing their geometric inputs; they are not portrayed as independent proofs of those inputs. Section 3 carefully distinguishes the algebraic theta section from fitted complex coefficients and leaves the unevaluated elliptic correction visible. This section supplies a possible independent route, not an illicit verification of the main determinant.

The source argument in Section 5 also distinguishes existence from numerical fitting. An actual filtered cycle class supplies the exact monodromy compatibility before the interval solve isolates the coefficients using an integral denominator. A small residual is expressly not used as an existence theorem. The normalization of the elliptic cup, the two trace markings, and the third Tate twist are carried into the continuation. This is important because a very accurate computation in the wrong frame would not establish the stated heights.

Sections 6–8 distinguish analytic enclosure, conditional height enclosure, integral arithmetic constraints, and rational recognition. I see no inference from interval proximity to exact equality. The search’s log-uniform coverage is explicitly a model of accidental coverage, not a probability that the conjecture is true. Section 9 similarly labels its central-value computations as observations without certified total errors.

The present exposition is unusually long and technically demanding. The proposed minor revisions below concern navigability, precision of theorem statements, and rendering. They are not a demand that the declared diagonal hypotheses be proved before a conditional result can be published. The editor should nonetheless arrange the ordinary computational verification appropriate to a computer-assisted paper, since a PDF-only referee report does not perform it.

## Detailed assessment of the complete mixed argument

### 1. Exceptional model and boundary intersection: Propositions 5.3–5.8, pages 37–48

The argument does not stop at computing an ordinary class on the exceptional open. Proposition 5.3 gives an étale incidence calculation with independent probe coefficients, so the arithmetic length is the sum of the actual source branches with their multiplicities. Proposition 5.4 excludes horizontal incidence at the four missing fibres and relates the horizontal intersection to the exceptional order. The sixth-root cover has residue degree six at the exceptional generic point, and the calculation uses its self-intersection and normalized descent consistently.

The potentially good boundary arguments require uniformity over incident traits, and the paper provides this in the portions used by the mixed construction. At the chordal junction, divided secant equations and the full polarization degree exhaust the effective limit. At the five-cusp boundary, the extension of the actual marked polarized Albanese and the product-special-fibre support lemma give a finite list of supports independent of the trait. At the nodal boundaries, the logarithmic chart argument treats contacts rather than merely evaluating one preferred specialization.

Proposition 5.7 supplies the needed boundary-disjointness statement on an adapted Tate model. The orbit dimension comparison is effective: each surface meets a `k`-cell orbit in dimension at most `2-k`, so its pairwise difference has dimension at most `4-2k`, strictly smaller than the orbit dimension `5-k`. The point probe is chosen generically only after the relevant models and supports have been fixed. This prevents the generic-translation argument from being circular.

Proposition 5.8 gives a global model with the specified local models. In particular, it does not identify line bundles solely from their Néron–Severi classes: symmetrizing the local ample bundle removes the algebraically trivial discrepancy, and powers give a common generic polarization. Gluing sections and taking the flat schematic closure then identifies the completed models. The graph argument extends the required automorphisms. I find no missing global compactification assumption here.

### 2. Compact cup and arithmetic order: Propositions 5.2 and 5.12, Lemmas 5.9–5.11

The distinction between ordinary Leray classes and compact lifts is handled explicitly. The local weight bounds exclude the eigenvalue of an algebraic codimension-three class from both obstruction terms, giving the unique Frobenius eigenlift. The boundary comparison requires a vanishing restriction from at least one of the two cycles at every missing fibre. Proposition 5.5 establishes precisely that asymmetric statement at the two Tate cusps, and both restrictions vanish at the good fibres.

The component argument uses the weight-six condition, rather than assuming that restriction to components is injective on all cohomology. This is the correct restriction on the assertion. The proof then identifies the compact pairing with the arithmetic intersection and records the signs from inversion and commuting a base form past relative degree five.

The factors in equation (18) are explained: one signed projector contributes `N=3840`, and the abscissa probe has 32 sheets. Thus `m=32 N c_+`. The residue congruence alone would not determine a rational or 11-adic number, but the separately bounded integer `m` does; the horizontal degree bound is what makes the exact conclusion possible. This yields `c_+=144` and `m=17,694,720`. I do not find a circular use of the desired integer in the residue normalization.

### 3. Rational family frame and archimedean identification: Propositions 5.15–5.18

The primitive frame is characterized on the whole smooth rational parameter line. The omitted rational closed points are fixed by deck involution. Consequently the ratio of two normalized frames has no remaining divisor and is a sign, and the corresponding argument removes a possible base factor from the abscissa norm. The positivity argument fixes that norm’s sign. These steps are necessary: deck norm one alone would allow nonconstant base factors.

Lemma 5.14 separately checks the target section’s identity-vertex offset. Therefore the exceptional order really evaluates to the target scalar order, rather than being merely a nearby divisorial valuation. Together with the norm, this gives `v_11(lambda_0)=m/16=1,105,920`.

The comparison with the continued mixed potential uses both curvature and boundary growth. Lemma 5.17’s approximation by duplication pullbacks controls the Haar mean after division by the logarithm of the parameter, while Proposition 5.18 regularizes the continued expression. Their difference is a harmonic function with removable punctures, hence constant; the smooth CM anchor fixes the constant. The vanishing on a real arc by itself is not used as analytic continuation of an arbitrary real potential. This resolves the family-frame identification at the level needed for the mixed theorem.

### 4. The prime 3: Lemma 5.19, pages 58–59

This argument concerns the actual transformed reciprocal cubic, not its unsuitable raw reduction. The substitution `c=a-b`, `b=Z/3` produces the integral cubic displayed in the paper. In characteristic three the smoothness ideal includes the cubic as well as its derivatives; the manuscript expressly includes it in the rank test. The target good model is also written explicitly.

Once these smooth proper Fano sources and good target exist over a neighborhood of the arithmetic point, the coordinate-extension argument gives proper addition images of dimension at most four. This is stronger than agreement along one trait and excludes a horizontal divisor at the generic closed target fibre. Deck symmetry removes the arithmetic vertical order. I find this sufficient for `v_3(lambda_0)=0`, subject to the stated finite rank and identity checks.

### 5. The prime 7: Lemma 5.20, pages 59–61

The reciprocal trace meets the chordal degeneration, so treating it as a smooth raw source would be insufficient. The proof instead uses the parameter `epsilon=u sqrt(delta)` and checks that the reciprocal transport has unit scale relative to this normalization. It verifies the relevant binary frame, branch divisor, incidence cubic, and endpoint Jacobian at seven.

The divided equations are formed over the two-dimensional base before restricting to a trait. Their lifting statement therefore allows arbitrary contact with the chordal divisor. The based translations extend and have a fixed limit. The central `W_2` image has the full degree 240; positivity excludes additional surface components. The resulting fixed support gives the required generic-point avoidance. This proves the seven-adic unit assertion without importing G3’s general diagonal support hypothesis.

### 6. The prime 2: Lemma 5.21, pages 61–65

This is the most delicate local argument. I find its three stages materially present.

First, the cover is constructed on the two strict discs `v_2(u-7)>1` and `v_2(u+7)>1`, not asserted on an unsupported larger disc. The square is recentered using `h_*=h_0+q_0^2`. The congruence `R(v)=19+q_0^4 mod 2` then makes `(R-h_*^2)/(2v)` integral, and its constant term is a unit. The equation in `w` consequently gives a regular cover on which the good elliptic model is defined. The argument does not require division by two to preserve integrality without this recentering.

Second, the generic elliptic axes are obtained from the actual marked Albanese. Their common polarization degree is forced to be five. The comparison with the calibrated edge maps and the division-polynomial tests identify the axis curve with the named quotient over the marking field. Thus the subsequent kernel calculation is applied to the actual generic Jacobian, rather than to an abstract isogenous candidate.

The two-primary kernel is then treated as a finite flat scheme. The parameter algebra for the full two-torsion, the root-rotation interpolation estimates, and flatness extend the generic automorphism across characteristic two. The idempotent decomposition supplies the two possible finite flat kernels, and the matrix `B` identifies their polarized closed quotients. The three-primary line is finite étale and identified separately; the reciprocal construction carries both comparisons through the actual degree-three quotient. Counting geometric points alone would fail here, but that is not the manuscript’s argument.

Third, the product-polarized limit and the fixed affine group action give finite lists of surface supports on every incident trait. This implies constant Gauss order on each strict disc. The final comparison between the two discs uses the same abscissa coordinates and the continuous Gauss norm of the rational polynomial quotient at their common Berkovich boundary. The distance between the two centers has valuation one, so these are indeed branches with the same boundary. Equality of the two limiting constants, followed by their opposite deck signs, forces both to vanish. I find no missing inference from separate disc constancy to their common value.

Accordingly the dyadic scalar is a unit. This proves the mixed assertion needed here; it does not prove G3 on its larger dyadic region or at its separate diagonal anchors.

### 7. Resulting mixed entry

The prime-support result and the three local unit lemmas leave precisely `|lambda_0|=11^1,105,920`. Dividing its logarithm by `2N=7680` gives `144 log 11`, with the positive sign stated in Proposition 5.22. The finite mixed contribution is zero by Section 2. Thus the mixed numerical entry in Proposition 5.27 is independent of G3, on the manuscript’s imported inputs and computer-assisted checks.

## Major mathematical issues

I found no major mathematical issue requiring a new hypothesis or invalidating the complete mixed entry. In particular, I do not recommend returning it to conditional status merely because the general diagonal arithmetic specialization remains conditional.

There are two essential limits on the editorial interpretation:

1. **G3 is still a hypothesis.** The full determinant and its comparison with the analytic value remain conditional. The extensive proposed diagonal arguments in Comparison 3 must not be cited later as an unconditional closure of G3.
2. **The numerical agreement is not the exact leading-term theorem.** Rationality of the ratio, equality with the candidate, the absolute dyadic volume, and the remaining global indices and group orders are not obtained by the interval calculations. The manuscript correctly leaves these open.

The PDF specifies several exact finite checks whose outputs I have not independently regenerated. My positive assessment of those computer-assisted propositions is an assessment of the mathematical reduction and stated certificates, with that explicit verification limit.

## Minor issues and pinpointed recommendations

1. **Separate the mixed numerical assertion in Proposition 5.27 (page 80).** State the unconditional mixed enclosure in its own sentence or displayed assertion, followed by the G3-dependent diagonal and determinant assertions. The current first two sentences convey this, but the unified table makes the scope unnecessarily easy to misread.

2. **Add a short dependency diagram or table before Comparison 2 (page 36).** The essential chain is ordinary classes → compact eigenlifts and boundary restrictions → arithmetic intersection → primitive rational frame → exceptional prime units → target correction. Include the later lemmas used in earlier proofs. This would substantially reduce the burden of tracking forward references through roughly thirty pages.

3. **Make the finite flat kernel length notation unmistakable (pages 63–64).** Explicitly write `6^4=1296` and `2^4·3^4` once, alongside the polarization determinant. This avoids confusing a superscript with the integer 64 and makes clear that the determinant degree of the polarization and the degree of the quotient map play different roles.

4. **Correct the displayed good equation on page 62.** The text currently renders a literal `qquad` next to the definition of the coefficient. Replace it with proper spacing and a separate definition. This is in a crucial local proof and should not remain in the published version.

5. **Name the topology and ring in the recentering paragraph (pages 61–62).** State explicitly that the expansions are in the complete local ring at `v=0`, that the reduction is coefficientwise, and that the implicit equation is solved in the maximal ideal. The proof already provides the required unit derivative; one sentence would clarify its domain and prevent an unintended claim on the closed boundary disc.

6. **Explain the boundary limit in one additional sentence (page 65).** Point out that the abscissa variables carry their independent Gauss norms throughout, so even if an individual coefficient polynomial vanishes at a parameter, the nonzero polynomial as a whole has finite nonzero seminorm at the common type-II point. This is the exact continuity statement used to compare the constants.

7. **Improve the verification table on page 92.** Add entries for the ternary transformed-cubic ranks, the seven-adic chordal unit checks, and the dyadic kernel identities. Distinguish those finite identities from the geometric extension arguments proved in the text. At present the table describes height transport rather broadly despite these local calculations being central to the completed mixed assertion.

8. **Standardize cross-references.** The reference to “Paragraph 5.1” on page 60 should be Section 5.1 or Proposition 5.1 as intended. The citation “[40, §3, Proposition The three rows]” on page 93 should use a stable proposition title or number.

9. **Retain the status qualifications in the abstract and tables.** In particular, keep the primitive analytic enclosure independent of the height hypotheses, and reserve the sharper analytic bound’s additional central-vanishing input. Do not allow the introductory claim of a numerical comparison to obscure the diagonal hypothesis.

## Final editorial verdict

**Accept after minor revision, preserving G3 and the open exact arithmetic questions.** The manuscript contains a complete mathematical route for the mixed entry, including the arithmetic prime support and the dyadic boundary comparison. I found no decisive counterexample or unfilled mixed-prime step in the PDF. Its remaining conditional status belongs to the diagonals and the subsequent determinant comparison, not to the mixed scalar correction. The usual journal verification of the identified computational artifacts remains distinct from this PDF-only report.
