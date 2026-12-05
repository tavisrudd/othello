# Referee report

**Manuscript:** *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, Tavis Rudd, December 2026 draft.

**Version reviewed:** the complete 77-page PDF with SHA-256 `e6190f9c7bb55faeca1c1952ad6d62fdbdf8d2dfd93786d27ac1d8644abdfbab`.

**Recommendation:** revise and resubmit, with a favorable assessment of the mathematical potential. I did not find a contradiction in the exceptional-line arithmetic or a missing puncture in its stated proof. My recommendation concerns the inspectability of several central geometric arguments, the substantial computer-assisted verification still required, and the organization of an unusually extensive conditional calculation. It should not be read as a claim that the numerical result has been disproved.

## 1. Scope of this review

I read the entire PDF in successive bounded page ranges, including its references. This report uses only that PDF. I did not consult the companion articles, the verification directory, earlier reports, source programs, external literature, or supplementary geometric arguments. Accordingly, references below describe what the manuscript invokes; they do not certify that the cited results have precisely the asserted hypotheses. Likewise, I checked displayed arithmetic consequences but did not independently reproduce the large finite enumerations or interval computations.

This distinction matters here. The manuscript contains both mathematical proofs and reports of computer-assisted results whose certificates are elsewhere. A favorable reading of the arguments is not an independent execution of those certificates.

## 2. Contribution and significance

The main unconditional contribution, relative to the expressly imported inputs, is the normalized finite height matrix of Theorem 1.1. All finite entries vanish except the second diagonal contribution `(496/45) log 11`; the dyadic contribution is zero. The calculation combines a precise rational-function normalization, local models of degenerating Fano surfaces, a fixed-radius analytic degree argument, and a signed tropical enumeration.

A second contribution is the transport of the two normal functions and the resulting conditional enclosure of the full height determinant. Under G2 and G3, the determinant and the independently enclosed analytic leading coefficient agree with the proposed rational factor to approximately 45 decimal places, or approximately 49 using the imported central vanishing. The paper explicitly leaves rationality and equality open. A third contribution is the arithmetic analysis of saturation, dual lattices, and local factors, yielding an exact conditional criterion for the normalized leading-term formula.

The combination is potentially important: it concerns explicit higher-codimension cycles, a rank-two height determinant, and a symmetric-fifth motive. The nonarchimedean calculation has value independently of completion of the archimedean geometric comparisons. I cannot verify the priority claims from the PDF alone, but the manuscript appropriately qualifies them. These claims should receive a separate literature check before publication.

The scope is excessive for the current presentation. The source-Jacobian alternative in Section 3, the CM anchor discussion, the large transport proof, the global arithmetic, the recognition experiment, and the additional fibres all compete with the finite theorem for attention. These are related contributions, but the reader needs a clearer hierarchy of indispensable arguments and independent developments.

## 3. Main mathematical assessment

### The finite theorem

Sections 2.1–2.5 make substantial efforts to fix factors that are often left ambiguous in numerical height computations: full traces, signed projectors, inversion symmetrization, absolute field normalization, probability Haar measure, and the abscissa norm. The distinction in Lemma 2.3 between a global height identity and a placewise frame comparison is particularly useful.

The fixed-radius degree lemma supplies a coherent explanation of why determinant indices count scheme-theoretic multiplicity, including inseparable reduction and coincident sheets. The application to formal tubes explains how lower-dimensional strata are excluded in a generic degree or wall calculation. The local equations account separately for lines containing zero, one, and two nodes.

I checked the displayed final numerical conversion. The weighted anchor sum is `329121792`; division by `4·243` gives `1015808/3`. The trace/norm factor and division by `7680` then give exactly `496/45`. Thus the displayed table and the claimed finite coefficient are arithmetically consistent. This check does not verify the anchor table itself or the marked offsets underlying it.

### Filtered source and continuation

Comparison 1 and Section 5.2 distinguish three things that must remain distinct: the geometric first Leray class, its forcing polynomial, and a choice of primitive modulo flat sections. The polynomial isolation is presented as an application of an existing geometric class and an integral denominator bound, rather than as an inference of exact compatibility from a small residual. The explanation around equation (19) is a significant strength.

The analytic enclosure also has an explicit error architecture: coefficient truncation, quadrature, finite-grid tail, and binning errors. The sharper enclosure's dependence on central vanishing is stated. I found no internal arithmetic conflict in the resulting comparison. The large numerical computations and the integral filtered construction still warrant specialist verification beyond this PDF-only review.

### Global arithmetic and recognition

Sections 7–8 appropriately separate the exact arithmetic criterion from numerical recognition. In particular, a small real discrepancy does not determine the rationality, denominator, or seven-adic valuation of the real ratio. The unknown dyadic volume and global indices are not hidden.

The cancellation in Proposition 7.3 checks: substituting the proposed ratio and writing `I=180N` gives `N²/s = 2^(10+k2+j2)·5^(j5−1)`. The asserted five-primary consequence requires the additional square-order and leading-term assumptions, as stated. The search argument also explains why its coverage does not require a parity assumption at two or five. Its accidental-coverage estimate is explicitly model-dependent and is not promoted to a probability of the conjecture.

## 4. Detailed audit of the positive exceptional line at eleven

### 4.1 Ordinary classes and open local lengths

Proposition 5.2 works on the smooth open `U = E+ \ {0,5,−27,∞}`. The positive branch, the finite covers, and the normalization of their traces are specified. Its ordinary class calculation does not itself identify an arithmetic intersection with a compactified cup product. The paper correctly postpones that step.

Proposition 5.3 has a reasonably complete mechanism for the length-one assertion. The computer-assisted Jacobian calculation excludes singular cubics on U. The four-coordinate projection degrees are `4320`, `7776`, and `8928`, all prime to eleven. This establishes generic separability of the relevant projections. Introducing independent `a_j,b_j` supplies a fifth transverse direction through variation of the root parameter. The resulting bad locus has smaller dimension than the ten-dimensional parameter space, so the independent probe avoids it. An invertible relative Jacobian at a residue solution gives an étale local branch over the Gauss trait and hence special length one.

This is stronger than merely observing reduced points on one residue fibre. It also explains why coincident image branches must be added with their proper pushforward multiplicities. The argument appears internally consistent. Its computational smoothness premise remains an unverified finite claim in this review.

For clarity, I recommend adding a compact diagram displaying the universal source, the ten-parameter probe space, and the Gauss localization. The dimensions and the passage from source branches to the abscissa pushforward currently have to be reconstructed across three pages.

### 4.2 The four punctures in Proposition 5.4

I find an argument for each puncture, with materially different reasons for avoidance.

| Puncture | Mechanism supplied in the PDF | Assessment |
|---|---|---|
| `z=5` | The arithmetic chordal secant construction supplies a fixed based `W2(C)` image of full polarization degree 240. Effective specialization and positivity exclude additional components, including on traits with arbitrary contact. The reciprocal transport has unit normalized scale. The probe has five independent normalized residues. | The proof is not restricted to the residue-open family. Its explicit arbitrary-contact argument is essential and is present. |
| `z=−27` | A prime-to-eleven kernel extends the polarized Fano Albanese over the two-dimensional good base. Its closed polarized fibre is a product of five elliptic curves. Minimal-class pair degrees and Lemma 5.11 give finitely many possible based supports, uniformly in the trait. Their pair sums have dimension at most four; the residual probe is `−32b`. | This addresses the necessary uniformity in arithmetic traits, rather than relying only on the complex degeneration. The extension of the polarized quotient is an important proof step that deserves a separately numbered statement. |
| `z=0` | Six- and ten-node source charts and logarithmic extension reduce identity-torus limits to finitely many charts of special dimension at most four. The probe has five independent finite short abscissae. | The proof covers smooth, one-node, and two-node strata and does not merely count the top-dimensional annuli. The key logarithmic chart argument is discussed further below. |
| `z=∞` | The same node-chart argument applies with the exchanged markings and Tate thickness two. After normalization, `Z_j/z²` tends to `a_j`. The root-cover ramification is explicitly related to the marking parameter. | The proof identifies the correct normalized probe and explains why the extra ramification does not create incidence. |

Thus I do not find an omitted puncture or an argument that establishes avoidance only for a single convenient approach to one puncture. In particular, it would be inaccurate to describe the boundary treatment as consisting solely of Proposition 5.3 on U.

### 4.3 Chart factors and the equality with 6m

Proposition 5.4 also treats a separate issue: substitution into an affine abscissa equation can create chart factors that are not actual source-pair incidence. The argument works over the characteristic-zero parameter function field, removes primitive base content, and lists the exceptional chart places. Their deck stability forces zero signed order because H is sent to its inverse. This reasoning concerns the signed divisor; it does not say that each effective numerator and denominator has no such factor individually.

The final intersection calculation is consistent. On the original blowup the positive exceptional curve has self-intersection `−1`. On the sixth-root normalization, the prime above its generic point has ramification index one and residue degree six. Its Cartier pullback therefore has self-intersection `−6`. Algebraic independence of the substituted abscissae preserves the generic exceptional order m. The strict-transform vertical component has zero signed order by deck invariance, and the other exceptional curve is disjoint. Consequently intersection of the principal divisor with the proper lifted exceptional curve gives

`0 = Dh·Ẽ+ − 6m`,

so `Dh·Ẽ+ = 6m`. The four exclusions then identify that horizontal intersection with the signed open lengths, with residue degrees. Descent divides by six.

I found neither a sign reversal nor a missing factor six in this argument. The local lengths, cover degrees, and proper pushforward multiplicities must all remain in the statement; replacing them by unweighted point counts would invalidate it.

### 4.4 What this arithmetic equality does not prove

The manuscript correctly retains two further boundaries.

First, the arithmetic horizontal degree is not automatically the cup product of the compact lifts. G2.1 supplies the common compactification. Proposition 5.5 and Lemmas 5.6–5.8 address restrictions and cohomological boundary terms. G2.2 then supplies the orbit action and generic-translation conditions needed to exclude extra intersections of translated closures on Tate strata. These are genuinely additional inputs. The arithmetic avoidance of the generic identity probe should not be substituted for them.

Second, even identification of m does not determine the scalar of the continued family frame. Lemma 5.10 gives

`32 v11(λAB) = 2m + v11(hbase(7))`.

G2.3 separately controls the base factor and the scalar's prime support. The example of multiplication by `b(u)/b(−u)` demonstrates why a divisor computation and the deck norm-one condition alone cannot remove this ambiguity.

Under the full stated assumptions, the arithmetic checks are consistent:

- `m = 32·3840·144 = 17694720`;
- `v11(λAB) = m/16 = 1105920`;
- the resulting correction is `144 log 11`.

The residue calculation by itself yields a congruence for a cohomological quantity. Turning it into the exact integer m uses G2.1–G2.2 and the independent degree bound; turning m into the real frame correction uses G2.3. The PDF substantially respects these distinctions.

## 5. Revisions of greatest importance

### A. Make the logarithmic avoidance lemma independently inspectable

Lemma 5.14 carries much of the arithmetic boundary argument at zero and infinity and is reused in Lemma 5.10 and the Tate-profile comparison. Its proof is plausible but very compressed at its most consequential point. The revised paper should explicitly state:

1. the precise logarithmic mapping property being used, including the target functor and the hypotheses on the test source;
2. how a chosen tropical section is represented on a finite strict étale atlas and why only finitely many period representatives are relevant;
3. the algebraic chart represented by adjoining both signs of the character differences, its map to the original chart, and the factorization of every trait with an identity-torus limit;
4. the dimension count after specialization of both arithmetic and nodal parameters, including the smooth variables.

The current proof gestures at all four. I am not asserting a counterexample to the lemma. I am asking that this central bridge be written as a complete reusable argument, so the reader can verify that no properness or flatness of an auxiliary monoid chart has been silently assumed.

### B. Consolidate the exceptional-line dependency chain

The arithmetic proof, the compact-support comparison, and the scalar normalization are logically different results but are distributed through Comparisons 2 and 3. A short theorem should state exactly the unconditional arithmetic conclusion of Propositions 5.3–5.4, followed by two separate conditional corollaries: the compact-cup identity under G2.1–G2.2 and the mixed frame correction under G2.3. Include the puncture table and the principal-divisor intersection formula there.

This is a presentation revision, not a request to reclassify all of Proposition 5.4 as conjectural. Conversely, the revisions must not advertise its arithmetic degree as discharging G2.2 or G2.3.

### C. Provide a focused verification specification for the computer-assisted assertions

The PDF identifies a supplement version and distinguishes replay from regeneration, which is good practice. However, a journal decision on the computer-assisted theorems needs independent checking of the actual certificates. Priority items are the marked offsets and wall sums, the exceptional-open smoothness minors, the source coefficient enclosure, the Laurent residue, and the final continuation and analytic enclosures.

For each, add a concise input/output specification with its exact mathematical assertion and the geometric premises that the computation does not check. A digest identifies bytes; it does not establish the mathematical meaning of the retained data. Table 3 is useful but too broad to serve this purpose by itself.

This review has not performed that verification. Its absence here is a limitation of the review, not evidence that the certificates fail.

### D. Keep the conditional result prominent throughout

Table 1 and the start of Section 5 are commendably explicit. The abstract should nevertheless separate the finite theorem from the conditional determinant in its opening sentences. Readers should not need to infer that the phrase “under the geometric hypotheses” applies to R while the finite height matrix is asserted independently.

G3 also contains substantial uniform arithmetic specialization requirements, particularly on the dyadic disk and the ternary node. These are not routine numerical error terms. They are legitimate hypotheses for a conditional theorem, but the paper's significance and conclusions must continue to be described accordingly. Completing them would considerably strengthen the work; their current openness is not, by itself, a logical defect in Proposition 5.15.

## 6. Minor issues and exposition

- Number the fixed-radius degree lemma and the major unnamed intermediate results. They are cited repeatedly and carry more weight than several numbered remarks.
- Several different quantities are called G, P, R, W, or s. Local reminders help, but distinct notation for the primitive horizontal quotient, the star Gram matrix, and the analytic regulator would reduce the burden substantially.
- State near Proposition 5.4 that the four punctures are points in the residue exceptional line, whereas the deck-stable chart places are characteristic-zero places. Confusing these two lists would lead to an incorrect objection or an incorrect proof.
- At the final intersection calculation, explicitly write the pullback relation for the exceptional Cartier divisor before applying its self-intersection. This would make the factor six transparent.
- Separate “proved on the stated hypotheses,” “verified by an external certificate,” and “not yet established” in summary tables. Currently these distinctions are available but require following several cross-references.
- Section 3's substantial independent diagonal approach is not used in Section 5. Consider moving some of its construction to an appendix, while preserving the explanation of what is needed for an independent check.
- The empirical integration pilots and the additional-fibre numerics are appropriately qualified. They should remain visibly separate from certified enclosures and should not occupy the same narrative level as the main theorem.
- Complete the unconventional bibliographic entries and replace the placeholder-like citation “Proposition The three rows” on page 74 with a stable reference.

## 7. Editorial conclusion

This is an ambitious manuscript with a potentially significant unconditional finite-height calculation and a striking, carefully qualified conditional leading-term comparison. The exceptional arithmetic arguments now present in the PDF cover the smooth open and all four punctures, and the displayed `6m` equality survives the checks described above. I found no internal arithmetic contradiction in that chain.

The outstanding geometric hypotheses are real limitations of the full-height claim, especially the compactified incidence conditions and scalar support in G2 and the uniform arithmetic specializations in G3. The manuscript does not prove the leading-term identity, and its numerical evidence should continue to be presented as evidence.

I recommend revision followed by targeted specialist and computational verification. A revised version should make the logarithmic boundary argument and the arithmetic/cup/scalar dependency chain substantially easier to audit. If those clarifications and the independent certificate checks succeed, the paper would have a credible case for publication as an unconditional finite-height theorem accompanied by a conditional regulator comparison and arithmetic criterion.
