# Referee report: exceptional horizontal intersection and the full manuscript

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026, 77 pages.

**Version reviewed:** PDF SHA-256 `129a2277e63259fc5106b3c723d7a24167879b1502922dde86b68b9ac104dcdc`.

**Recommendation:** Major revision before acceptance. The manuscript contains substantial mathematics and a potentially important conditional numerical comparison. I did not find a counterexample to Propositions 5.3 or 5.4, and the factor six in the latter is justified. My principal requests concern making the all-trait argument and its prerequisites readily auditable, sharpening the separation between the arithmetic horizontal calculation and the conditional compactified comparison, and arranging independent verification of the computer-assisted inputs. These requests should not be read as a claim that the displayed horizontal degree is false.

This report is based on the complete PDF, read in bounded page ranges. I did not consult source files, the computational supplement, related literature, or other reports. Consequently I distinguish deductions that can be checked from the displayed formulas from cited theorems and computational records whose contents I have not independently verified. Elementary arithmetic checks below use only numbers printed in the PDF.

## Summary and contribution

The paper studies the absolute height pairing of two explicitly specified codimension-three cycles on the fifth power of the elliptic curve 176c2. Its main unconditional local result, Theorem 1.1, identifies the finite contribution in a prescribed rational-function normalization: the only nonzero entry is the second diagonal, with coefficient `(496/45) log 11`; the dyadic contribution vanishes. This requires both a normalization of principal functions and a tropical calculation with the marked Fano surfaces, including their positions and pushforward multiplicities.

The subsequent archimedean calculation transports normal functions on a parameter curve. The manuscript derives source derivatives, isolates the forcing polynomial using an integral denominator and a compatible monodromy system, and computes interval enclosures. Under the explicitly stated geometric hypotheses G2 and G3, it obtains the absolute determinant approximately `128422088.586074980635` and a striking agreement with the candidate `q0 = 1/(2^13 11^3)`. Proposition 6.1 separately encloses the analytic quantity without the height hypotheses; only the comparison with the named cycle heights requires those hypotheses.

The arithmetic section supplies saturation constraints, local factors, and a conditional leading-term criterion. It leaves the dyadic exponential volume and global arithmetic data undetermined. The paper does not prove rationality of the real ratio or equality with q0. The source-Jacobian construction in Section 3 offers a possible independent route, but its complex section identification and elliptic corrections remain unfinished. Section 4 provides a useful zero and scaling relation at the self-reciprocal fibre; Section 9 gives two further Selmer-independence examples.

The exceptional calculation deserves separate recognition. Propositions 5.3 and 5.4 aim to turn a degree of a primitive horizontal abscissa quotient into a signed arithmetic incidence count, including the entire exceptional curve. This is stronger than a calculation confined to its smooth open. The manuscript also explicitly separates this arithmetic statement from the pairing of translated closures on a compactified elliptic family.

## Significance and scope

A rigorously normalized numerical comparison involving a rank-two height determinant of explicit higher-codimension cycles would be significant. The finite-height result also has value independently of the conditional global comparison: the location and multiplicity of tropical cells matter, and the computation includes these data instead of using only polarization degrees.

The broader novelty claims on page 2 cannot be assessed from the PDF alone. They should remain carefully qualified and tied to the particular kind of comparison being made. The paper's strongest demonstrated scope is a local finite-height theorem, several geometric and arithmetic deductions, an independently enclosed analytic quantity, and a conditional global numerical comparison. It is not a verification of the full leading-term conjecture. The abstract and Table 1 mostly communicate this well.

## Correctness assessment of the exceptional calculation

### 1. Smooth-open lengths: Proposition 5.3, pages 37–39

The argument has a coherent structure. Smoothness of all four marked cubic families is reduced to an explicit finite-field Jacobian calculation. The claimed minor certificate is a genuine additional input: the PDF specifies its test and outcome but does not print enough data to reproduce it by hand. Once that input is accepted, the Fano families are smooth and proper over the open, and the extension of the based maps is addressed.

The four-coordinate calculation is particularly useful because it addresses separability, which cannot be inferred merely from a characteristic-zero picture. With `a = 6X`, `b = 2Y`, the coefficient of `X^2 Y^2` in the displayed determinant is

`144(62 − 2(e^T v)^2)`.

For squared inner products 16, 4, and 0 this gives 4320, 7776, and 8928, with residues 8, 10, and 7 modulo 11. I checked these arithmetic values. Thus the projected product is generically finite of degree prime to 11, and hence generically separable. The argument also retains multiplicities by working on the parametrizing product.

The adapted probe then adds the missing transverse direction. On the residue source fivefold its universal incidence is parametrized by `(y, a)`, with

`b_j = x_j(y)/((z − 5)r^2) − r^4 a_j`.

The four independent vertical derivatives and the variation `−4r^3 a` in the base direction make the projection to the ten independent coefficients generically étale. The bad locus has dimension at most nine and therefore misses their generic point. The separate omission of branch values of the abscissa map is necessary and is included. At the surviving points, the arithmetic Jacobian criterion gives étale branches over the Gauss trait, not merely reduced geometric points. This supports the asserted local length one.

I found no missing multiplicity factor here. Length one belongs to each geometric source-pair branch after the stated covers; coincident image branches must still be added, closed points must be weighted by residue degree, and auxiliary traces must be divided by their degrees. The proposition says all three things. Its conclusion does not by itself handle the four missing fibres, and the proof appropriately says so.

### 2. The four all-trait exclusions: Proposition 5.4, pages 39–40

The use of independent residual probe coordinates is valid only after establishing a fixed proper support bound for every incident trait. A finite list of endpoint calculations would not suffice. The manuscript supplies different arguments at the four points.

**At z = 5:** The proof invokes the arithmetic chordal construction on pages 49–50. The key feature is divisibility of the normalized secant equations before restriction to a trait, followed by an invertible reduced Jacobian. This is what permits arbitrary contact with the chordal divisor. The fixed based translation, the degree-192 root isogeny, and the full degree-240 image of W2 are used to exhaust the effective limit by positivity. The reciprocal normalized transport is by a unit at the junction. The probe coordinates in `X/(z − 5)` have independent residues. This is an all-trait support argument, not just a calculation along the coordinate trait. I found no counterexample in this step, assuming the displayed secant identities and imported polarization calibration.

**At z = −27:** The proof does not simply assert that every nearby Albanese is a product. It extends the actual polarized Albanese over the two-dimensional base by the prime-to-11 isogeny construction, and identifies only its closed polarized fibre as a product. This distinction matters. On every incident trait the effective limit has the minimal class, hence projection degree one to each coordinate pair. The extended affine A5 action and fixed translations allow Lemma 5.11 to give a finite list of possible graph supports. The based support contains zero. Pairwise sums therefore remain at most four-dimensional. The probe residues in `X/r^2` are `−32 b_j`, independently generic. This supplies the required exclusion for all markings individually.

Lemma 5.11 is plausible and its proof addresses a possible positive-characteristic pitfall: degree one gives a birational projection even in that characteristic, and the inverse extends as an abelian-variety map. The other projection degrees force every nonzero graph entry to be an automorphism, leaving finitely many possibilities. The group transitivity then bounds the translates of every component, rather than just the component through zero.

**At z = 0:** The two source types have six and ten nodes, with transverse smoothings on the marking base. The mixed pair is treated by Lemma 5.14, not by assuming both source tropical cycles have the same inversion symmetry. The proper node charts and the extension of the addition map over the entire punctured arithmetic base are essential. The probe is generically in the identity torus, so that lemma gives avoidance.

**At z = infinity:** The same node-chart argument applies with thickness two on the marking model. The normalized probe satisfies

`Z_j/z^2 = (1 − 5/z)(1 + 27/z)(a_j + b_j h^4) → a_j`,

where `h = 1/r`. Thus it again probes the generic identity torus. The relation `s = h^3` times a unit explains why the sixth-root cover introduces ramification here without introducing a new incidence. I found no omitted factor of three in this exclusion.

The central technical pressure point is Lemma 5.14. Its conclusion is stronger than avoidance for a generic one-parameter degeneration: it controls traits with arbitrary contact in both arithmetic parameters. The proof offers the right mechanism—logarithmic extension, finitely many period lifts, monoid modifications, and a four-dimensional special-image bound. I recommend expanding this part as described below. Within the argument as presented, I did not identify an actual trait escaping the finite list.

### 3. Chart divisors and the root-cover factor: pages 40–41

The cancellation of chart fibres is treated separately from incidence avoidance. This is necessary: a substituted polynomial can acquire a whole parameter fibre even when the normalized geometric incidence misses it.

The deck argument works at rational closed places, before geometric splitting. At the two chordal chart points the parameter is fixed by the deck map. At `r = 0` the two u-values form the closed point `u^2 = 27`; at infinity they form `u^2 = 5`. At `z = 0`, adjoining a root of `r^6 = 27` does not adjoin `sqrt(5)`, so the relevant u-conjugates are again in one deck-stable closed place. Independent probe coefficients do not alter this conclusion. Since the function is inverted by deck, the valuation at each such stable place is zero. Pulling back a divisor of coefficient zero preserves zero, even when the place later splits. Thus the proof does not incorrectly infer individual geometric cancellation from a mere cancellation of a trace.

For the intersection factor, the original exceptional curve has self-intersection −1. In the normalization with `r^6 = z + 27`, there is a single prime over its generic point, with ramification index one and residue degree six. Irreducibility follows by Eisenstein at the residual place `z = −27`. Consequently the pullback exceptional curve has square −6 by the projection formula. Its generic vertical order remains m because the substituted abscissae are algebraically independent over the residual function field. The adjacent strict-transform components have order zero by deck invariance; the other exceptional curve is disjoint. Intersecting the principal divisor therefore gives

`D_h · E_tilde = 6m`.

This is the correct direction of the factor. The root-cover count must be divided by six to descend. Neither the sixfold residue extension nor ramification at individual points justifies multiplying the descended answer by a further six. The manuscript's convention is consistent.

### 4. What this does and does not prove

Proposition 5.4 gives a full arithmetic horizontal degree, assuming its cited and computer-assisted prerequisites, without assuming G2.1–G2.2. It does not identify that degree with an arbitrary intersection of closures in a compactification. New intersections in toric strata are a different issue from a characteristic-zero incidence trait specializing to the generic identity torus.

For that next comparison, G2.1 supplies the common smooth total model, suitable Tate compactifications, and the required multiplicities. G2.2 supplies extensions of translation and inversion and the dimension bound on orbit intersections. Under those conditions, for a k-cell orbit the residual-translation incidence has dimension at most `4 − 2k`, strictly below the orbit dimension `5 − k`. Generic translation then excludes the boundary intersections. Proposition 5.5 and Lemmas 5.6–5.8 address the separate cohomological step: the appropriate restriction vanishes on each boundary fibre, and the weight argument singles out the compact lift. It is appropriate that the paper keeps these model hypotheses visible.

Only after these identifications does equation (18) give `m = 32 N c+`. The displayed residue congruence and independent degree bound then isolate `m = 17,694,720`. The count 32 comes from the five abscissa sheets; the projector contributes N once; the two sign changes are explained on page 44. I checked the subsequent arithmetic: division by 16 gives `v_11(lambda_AB) = 1,105,920`, and division by `2N = 7680` gives the correction `144 log 11`.

There is still a distinct normalization issue. Lemma 5.10 gives

`32 v_11(lambda_AB) = 2m + v_11(h_base(7))`.

The zero order of h_base at smooth parameters and the prime support of lambda_AB are assumptions in G2.3. They do not follow from the horizontal divisor calculation. The manuscript itself supplies the obstruction: replacing the family frame by `b(u)/b(−u)` times that frame preserves its generic divisor and deck norm-one property while changing the base norm. The deck-stable puncture argument forces h_base to be ±1 only after its support has been restricted as stated. Likewise, an 11-adic valuation alone cannot determine a real scalar correction if other prime valuations are unknown. These limitations are mathematically substantive and correctly acknowledged.

The diagonal hypotheses G3 also remain separate. In particular, the PDF does not claim to have completed the uniform identification of the marked polarized quotients, translations, and maps on every good trait of the dyadic disk or through the ternary node, including their stated anchor and ordinary limits. The proved chordal order and Tate-profile comparison at eleven do not resolve those other arithmetic support requirements. The numerical determinant therefore remains conditional even if the mixed compactification and frame questions are settled.

## Major comments and requested revisions

1. **Make the dependency chain around Proposition 5.4 explicit.** Its proof currently depends on the lengthy chordal argument on pages 49–50 and Lemmas 5.11 and 5.14 appearing later. Place the all-trait support lemmas before the proposition, or give a short dependency table naming the precise conclusions used. The table should distinguish support on arithmetic traits, toric-orbit intersections on the common compactification, and cohomological boundary restrictions. These are three different assertions.

2. **Expand the finite-chart step in Lemma 5.14.** State the exact logarithmic mapping property being applied, its base-change compatibility, and why it applies to the source products and the nodal elliptic model of thickness two or six. Explain the boundedness of the integers k_j directly in the listed monoids: after normalizing the valuation of s to one, every nodal coordinate lies in [0,1], so a fixed character has bounded value. Also state explicitly why adjoining both signs of the adjusted characters makes the map land in the ordinary degree-zero Picard group and why saturation preserves the dimension bound. The proof contains the outline of these points, but this is the decisive all-trait step and should not depend on compressed terminology. I regard this as a verification and presentation requirement, not an exhibited counterexample.

3. **Print a chart-order table for Proposition 5.4.** Give the normalized abscissa, limiting probe, possible chart fibre, deck action on its closed place, and signed order at each puncture. Include the strict-transform component at the chordal junction and the e = 1, f = 6 exceptional valuation. The current prose appears correct, but a table would make it much harder to overlook a vertical component or confuse a closed place with its geometric points.

4. **Keep conditional arithmetic conclusions attached to their hypotheses.** The sentence isolating m after Lemma 5.9 should explicitly repeat “under G2.1 and G2.2.” The following scalar and real correction should explicitly repeat G2.3. These qualifications occur nearby, but they should be inseparable from the numerical conclusions. Likewise, the full height enclosure should always be cited as Proposition 5.15 under G2 and G3.

5. **Provide a targeted independent computational audit.** The two wall counters share the marked cells and therefore do not independently verify the geometric atlas or offsets. The paper acknowledges this. For journal verification, the retained smooth-open minors, singular-locus rank witness, marked offsets, source contractions, residue recurrence, and interval continuation should each have a clearly identified mathematical specification and checked output. The PDF-only review cannot certify these records. This limitation is especially relevant to the hypotheses of Proposition 5.3 and the coverage of the node charts used by Proposition 5.4; it should not be hidden behind an aggregate replay success.

6. **Reduce the load imposed by the unfinished alternative route.** Section 3 contains an extensive height argument and a recovered algebraic theta section, but the complex identification and elliptic corrections are not yet evaluated and do not enter the conditional transport. Preserve the result if it is independently valuable, but state its role at the beginning and consider moving technical material to an appendix. The principal narrative should make the finite theorem and the conditional height transport easier to follow.

## Other correctness and exposition comments

- The fixed-radius degree lemma is a valuable part of the paper. Its finite-free argument and determinant description explain why inseparable lengths and coincident images are counted. This is stronger than merely attaching Euclidean volumes to tropical cells.
- I checked the printed anchor aggregate: the five U-values give `329,121,792`; division by `4 · 243` gives `1,015,808/3`; the trace/norm conversion and the factor `−1/(2N)` give `496/45`. This verifies the displayed scalar arithmetic, not the exhaustive enumeration itself.
- The source-polynomial argument distinguishes existence of a geometric solution from a small numerical residual. That distinction is essential. The integral denominator and two branch values make the proposed coefficient isolation logically meaningful; a fitted polynomial alone would not suffice.
- The finite arithmetic criterion is consistent at the displayed scalar level: substituting q0 and `I = 180N` leaves the factor `2^10/5` before the unknown dyadic and dual-index factors. This agrees with the stated criterion. It gives no proof of q = q0.
- Section 8 appropriately distinguishes interval proximity, rational recognition within a bounded list, and exact equality. Its logarithmic-coverage model is not a probability of the conjecture. Retain this distinction in the abstract and any shortened account.
- Several definitions compete for the same letters, notably X, S, N, r, and s. The narrative warns about some collisions, but local notation tables in Section 5 would help. In particular, marking covers, the sixth-root probe cover, and valuation normalizations should be visible at each use.
- “Eisenstein at z = −27” on page 41 concerns the residual function-field polynomial. Specify that field in the sentence so it cannot be mistaken for ramification index six along the exceptional divisor itself.
- The normalizations of probability Haar measure, the full marking trace, the abscissa norm, the signed projector, and descent from the root cover should be collected in one table. They are presently correct-looking but distributed over many pages.
- The references to external marked-map constructions and recent comparison theorems are integral to the proof. A final version should provide stable, precise statement identifiers, especially where an imported theorem is used in positive characteristic or on a logarithmic arithmetic base.

## Editorial conclusion

The exceptional-horizontal argument withstands the main elementary consistency tests. I found no demonstrated counterexample to the smooth-open length-one assertion, no lost root-cover factor, and no uncancelled chart fibre among the cases discussed in Proposition 5.4. The all-trait exclusions are materially stronger than endpoint checks, and the paper supplies mechanisms for each of the four punctures.

I would nevertheless request a substantial focused revision and a computational verification report before acceptance. The decisive logarithmic finiteness argument needs a more explicit statement of its tools, the exceptional calculation needs a clearer dependency structure, and the transition to the compactified cup and mixed scalar must remain visibly conditional. Subject to those revisions and successful verification of the finite certificates, the paper appears suitable for serious consideration as a contribution on explicit finite heights and a conditional higher-cycle leading-term comparison.
