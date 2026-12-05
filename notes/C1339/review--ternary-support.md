# Independent referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 109 pages.

**Version and scope.** I verified that the supplied PDF has SHA-256 `0e7f945841659b4441a8d3f15f1e88ad900084d3b00cfbf9b3ceb93d1abc501d`. This report is based on that PDF alone. I did not inspect the TeX, supplement, project notes, earlier reports, or external references. I checked the main dependency structure, examined the ternary specialization argument in detail, and performed elementary arithmetic checks on the displayed normalization factors. I have not independently replayed the large finite computations or certified numerical integrations. Statements about their correctness below concern the mathematical interpretation and verification procedure presented in the paper, rather than an independently reproduced execution.

## Summary and contribution

The paper computes the normalized finite part of the Beilinson–Bloch height pairing of two specified Fano cycles on the fifth power of the elliptic curve 176c2. Its finite matrix has only one nonzero entry, namely `(496/45) log 11` in the second diagonal. It then transports the two normal functions in a parameter family, identifies arithmetic frame corrections, and obtains a very precise determinant conditional on the full dyadic support hypothesis G3(b). The resulting real ratio is within approximately `5.08 × 10^-45` of `1/(2^13 11^3)`, with a sharper enclosure using imported central vanishing.

There is a separate arithmetic contribution: the paper computes local factors, proves a divisibility constraint `180 | I` for the cycle index under the stated realization assumptions, and formulates an exact criterion involving the remaining dyadic volume, the primal/dual lattice comparison, and finite Bloch–Kato groups. It explicitly does not prove rationality of the real ratio or its equality with the recognized rational number.

The work is substantially more than a numerical fit. Its essential contributions include the marked tropical surfaces with multiplicities, the passage from normal-function transport to absolute arithmetic frames, and the treatment of small-prime degeneration needed to control otherwise invisible rational scalars. The ternary argument is particularly important because a successful complex continuation alone cannot determine these scalars. Section 3 provides a possible independent route to the diagonal heights, but its unfinished complex-section identification and elliptic correction are appropriately separated from the principal calculation.

The proposed comparison would be significant evidence for a higher-codimension, rank-two leading-term conjecture. I cannot independently certify the priority statements from the permitted material. They are framed as qualified claims and should receive an editorial literature check.

## Correctness: the ternary argument

### 1. Fine modular chart

Lemma 5.35 works with a cyclic isogeny together with auxiliary full level four, rather than treating the coarse parameter line as regular at the supersingular point. This is the right distinction. The asserted local presentation is

`S = W(k)[[x,y]]/(xy - 3),    z = x^6 U`,

with `U` a unit. Conditional on the cited fine-moduli local-model theorem, the derivation of the exponent six is persuasive. The two displayed invariant formulas distinguish the ordinary branches by `v3(z)=0` and `v3(z)=6`, with residual parameters `z` and `h=z/729`. Between them both invariants have positive valuation. The exclusion of horizontal cusps through the good locus then permits the factorization of `z` in the regular local ring.

This is not merely a parametrization of selected radial approaches. After normalization by `v3(3)=1`, `xy=3` and `z=x^6 U` give `v3(x)+v3(y)=1` and `v3(z)=6v3(x)`. Consequently every centered trait has an edge coordinate in `(0,6)`. The converse invokes the finite flat closure of the cyclic subgroup and extension of prime-to-three level. These are the ingredients needed for the subsequent all-traits claim.

A useful revision would spell out which of `x=0` and `y=0` is assigned each ordinary branch and say explicitly that the valuations are normalized by `v3(3)=1`. This is an exposition request, not a discovered failure of the chart.

### 2. Actual kernels and the polarized special Jacobian

Proposition 5.36 does not replace the actual Jacobian by an arbitrary isogenous product. It starts with the generic axis quotient and the kernel described in Lemma 5.22. The two-primary summand extends in étale torsion; the three-primary summand extends as four copies of the actual flat cyclic line in the sum-zero embedding. Projection to the first four coordinates explains why this is a closed flat subgroup with the correct length.

The argument at the supersingular special fibre retains scheme structure. A length-three subgroup is connected, its augmentation ideal has cube zero, and it is therefore contained in the Frobenius kernel; equality follows from length. The automorphism `(X,Y) -> (X+1,Y)` on `Y^2=X^3-X` supplies the indicated order-three action and the endomorphism `1-zeta`. The matrix identity `B^dagger B=6I-11^T`, together with the two-primary rotation calculation and the three-primary sum-zero calculation, identifies the closed polarized quotient with the product. The kernel-length accounting is consistent: `2^4 3^4 = 6^4 = 1296`.

The matrix identities are finite claims that require replay, but the paper gives a mathematical reason that checking them identifies the actual quotient and its principal polarization. Checking only geometric points of the three-primary kernel would not have sufficed; that is not what the present proof does.

### 3. Marked translations and all trait limits

The calculation of the actual base-line ordinates is a substantive part of the proof. Set `t=v3(z)` and `q=v3(z+27)`. For `0<t<6`, the two good-model ordinate orders are `(t-2q)/4` and `-(t+2q)/4`. They are negative in all three cases `t<3`, `t=3`, and `t>3`, including arbitrary extra cancellation in `z+27` at the midpoint. Thus both raw points reduce to the origin for either marking.

Together with the two-torsion triangle constants, this places the affine translations over a finite set under the closed star isogeny. The observation that this map is an isogeny remains valid in characteristic three: its composite with the five inclusions is multiplication by six, which is a nonzero isogeny even though it is inseparable. This is enough to make its geometric fibres finite. The proof consequently controls translations, not just the linear action.

Lemma 5.27 then gives an efficient support argument. Positivity forces every effective component to dominate some coordinate pair. Total pair degree one forces multiplicity one and birationality onto that pair. The inverse map extends to an abelian graph, whose nonzero entries have degree one. Pair transitivity carries a component through zero to every other component. With the translations already controlled, the resulting list is finite over the algebraic constant residue field. Proper pushforward retains inseparable degrees and possible coincident images.

This last qualification is important: the argument establishes finite support for each actual marked cycle before taking signed sums. It does not assume that cancellations in the projected cohomology control the underlying horizontal support. It also covers traits with residue extensions, which is necessary for excluding a divisor through the generic point of the closed fivefold.

### 4. Type-II specialization and the ordinary endpoints

The Chow-form argument supplies the bridge between limits on arbitrary smooth generic traits and successive specialization through the type-II divisor. A finite list of possible special Chow forms makes the graph closure quasi-finite over the normal base; properness and birationality then give an isomorphism. The incidence interpretation in Proposition 5.30 explains why this comparison carries cycle multiplicities. Proposition 5.30 is used for the geometric characteristic-zero type-II value; its separate arithmetic assertion for primes at least five is not being silently applied at three. This distinction should be made explicit in one sentence, because the current forward and backward references obscure it.

The two ordinary endpoints receive separate arguments. Near `z=-11`, the first smooth cubic models are used; near `h=-1/11`, the reciprocal transformed cubics and a separately displayed good root equation are used. The latter step is necessary because the original reciprocal scaling is not a unit at three. The four sextic rank tests include both markings, and the cubic itself is included in the singular ideal in characteristic three. Proper smooth Fano surfaces and extension of their actual transported coordinates then give the required four-dimensional support bound. I found no substitution of a generic ordinary-branch computation for the endpoint argument.

### 5. From support to absolute orders

Proposition 5.37 uses the preceding geometry in a precise way. At the generic point of the closed target fivefold the regular local ring has parameters `x,y`. The all-traits support statement excludes horizontal image primes there; zero finite geometric orders exclude horizontal base primes. The inversion norm is consequently a unit times a monomial in `x,y`. Dividing the norm factor gives an affine order function

`a + (b-a) v3(z)/6`.

The chordal argument sets `a=0`; the type-II value at `v3(z)=3` sets `b=2v3(c)`. This produces the entire edge order and both ordinary endpoint orders. The final reciprocal norm has degree `3^5=243`, including under inseparable reduction. With `v3(c)=537477120`, the stated second diagonal exponent is indeed

`2 × 537477120 / 243 = 4423680`.

I did not identify an actual proof defect in this ternary chain. Its most delicate assertions are the imported fine-moduli local model and the finite matrix/smoothness checks. These warrant independent verification, but their needing verification is different from a missing specialization argument. In particular, the paper now supplies arguments for the actual kernels, marked translations, arbitrary contacts, the type-II midpoint, and both ordinary targets.

## Other correctness checks and remaining hypotheses

The displayed scalar conversions pass elementary consistency checks. The local valuation mean `253952/3`, divided by `7680`, gives `496/45`. The compact cup normalization gives `32 × 3840 × 144 = 17694720`, hence mixed scalar exponent `1105920` and correction `144 log 11`. The reciprocal eleven-adic correction is

`-7680(82080/243 + 496/45) = -2678784`.

These checks do not validate the underlying geometry or large enumeration, but they do test several places where an omitted trace or norm factor would alter the conclusion.

The arithmetic criterion is also algebraically consistent. Substituting `q0=1/(2^13 11^3)` and `I=180N` into Proposition 7.3 gives

`N^2/s = 2^(10+k2+j2) 5^(j5-1)`.

The exponent at eleven cancels as stated. The assertion about `j5=1` still needs the additional square-order assumption at five, exact equality with `q0`, and the leading-term formula. Section 8 appropriately avoids using a parity restriction at two or five in its bounded search.

The paper distinguishes three logically different results: the normalized finite height theorem, the analytic enclosure, and the conditional absolute height determinant. The first two do not acquire G3(b) merely because the final comparison needs it. Conversely, proving the ternary support statement does not remove the full dyadic disk hypothesis. The mixed dyadic argument on two strict discs is not a replacement for that diagonal hypothesis. Table 1 and Proposition 5.24 correctly retain this boundary.

The source-fit argument also distinguishes existence from a small residual: the geometric Betti class supplies exact monodromy compatibility before the interval fit and denominator isolation. This is the appropriate logical order. Likewise, Lemma 5.34 identifies a rational cusp constant only after prime support and exponent bounds have been supplied; numerical proximity by itself is not its proof.

## Major comments and verification requests

1. **Make the dependency structure of Comparison 3 easier to audit.** It contains several different statements: geometric good limits, arithmetic all-traits support, absolute Haar normalization, rational exponent isolation, and target orders. A compact dependency diagram or table, with proposition numbers and the exact remaining hypothesis at each stage, would materially improve the paper. Table 1 is helpful but too compressed to perform this function within the long proof.

2. **Give the ternary argument a short, self-contained roadmap.** The sequence “actual flat kernel, polarized product, actual translations, finite cycle list, Chow specialization, local factorization, endpoint orders” should appear before Proposition 5.36. Explicitly distinguish finite lists of supports from claims that every trait has the same cycle. The stronger agreement statement uses the Chow graph argument and should not appear to follow from the dimension bound alone. The current proof does contain this distinction, but readers must reconstruct it.

3. **Require a targeted independent computational audit before final acceptance.** For this part of the manuscript, the useful targets are the generic kernel-module identities, the matrix `B`, both transformed ternary cubic identities, all four smoothness ranks, and the cusp exponent separation certificate. The audit should verify regeneration from the displayed marked input, not merely reaggregate retained output. The finite wall calculation and ball continuation deserve their own checks. This request concerns reproducibility of computer-assisted theorems; I have not found a numerical counterexample or a contradiction in their stated specifications.

4. **Preserve the conditional status in every short presentation of the result.** The abstract and tables mostly do this well. A concluding statement should repeat that the absolute determinant depends on G3(b), whereas the arithmetic criterion has separate realization and finiteness assumptions. Neither the numerical match nor the ternary theorem settles the dyadic volume, global saturation, or exact rationality.

None of these four comments is a claim that the ternary proof has a demonstrated mathematical gap. The first two are substantial exposition requests; the third is an outstanding independent verification task; the fourth protects the scope of the result.

## Exposition, organization, and minor comments

The manuscript is unusually long for a numerical comparison because the absolute normalization requires substantial geometry. Much of that length is justified. Nevertheless, Section 5 contains most of the paper's difficulty and would benefit from more internal structure. In particular, central arithmetic deductions are separated from their geometric inputs by many pages and several forward references.

- State explicitly in Lemma 5.35 that the strict residue field is algebraically closed and that orders on traits are divided by their ramification index to use `v3(3)=1`.
- In Proposition 5.36, explain immediately that `6I` is used to prove finiteness of the star map, not étaleness. This prevents a predictable characteristic-three misreading.
- At the type-II Chow comparison, identify the characteristic-zero portion of Proposition 5.30 being invoked.
- Display the two ordinary endpoints and their good target models in a small table. The reciprocal endpoint is sufficiently different to merit visual separation.
- Distinguish the rational ordinary function `FA` from the norm-compatible rational-tensor frame `FB` whenever a statement about integral orders is made. The paragraph following Proposition 5.24 makes this distinction, but it is easy to lose later.
- The section on unreplayed integration pilots near the end is not evidence for the determinant enclosure. Its current qualification is correct; shortening it or moving it to a discussion of future independent checks would sharpen the main presentation.
- Keep the incomplete source-Jacobian calculation in Section 3 clearly labeled as an alternative route. It is valuable context but should not interrupt the reader's understanding of which results support the final determinant.

## Recommendation

**Revision before acceptance, with a favorable assessment of the mathematical contribution.** I do not recommend rejection on the basis of the ternary specialization argument. Within the PDF, that argument addresses the main geometric and arithmetic obstacles and I found no actual defect in it. I would support publication of the explicitly conditional comparison after the exposition improvements and an independent audit of the essential computer-assisted inputs. This report alone should not be treated as completion of that computational audit or verification of every imported theorem.
