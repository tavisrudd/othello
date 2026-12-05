# Referee report: the family Selmer argument in §9

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 120 pages.

**Inspected PDF SHA-256:** `48684c2745a7041e335f12d45744d6188a25aad07e4177c38f7dec608c897ca9`.

**Recommendation:** Minor revision for the family argument in §9. I found no substantive mathematical defect in the deduction of the progression or rational-parameter-height lower bounds from the stated inputs. The principal qualification is the dependence on the companion paper [46], whose geometric and finite-field inputs are not independently established in this PDF. This is a limitation of the present review, not evidence that those inputs are false. This recommendation does not constitute a referee certification of the manuscript's separate height computation or its numerical error bounds.

**Severity:** Low for the identified exposition issues. The imported geometric and computational premises are substantive dependencies whose correctness remains unverified in this PDF-only review; no counterexample or missing logical step is identified here.

## Scope and method

This is an independent reading with the PDF as the only mathematical source. I examined §9 in full, the introductory account of the main results and their status, the opening construction and normalization of the cycles in §2, the family setup in §4, the relevant discussion of the supplement, and the bibliography. I did not consult the companion paper, a supplement, source code, earlier reviews, project notes, or internet sources. The report concentrates on Propositions 9.1–9.3, particularly Proposition 9.3 on printed pages 115–116. It distinguishes verification of deductions within this PDF from acceptance of explicitly cited inputs. I have not audited the lengthy geometric and computer-assisted proof of the main height theorem.

## Summary, contribution, and significance

The manuscript's central subject is the absolute height pairing of two Fano cycles associated with the fifth symmetric power of the elliptic curve 176c2. It reports a finite height matrix, an enclosed global determinant, and a very close numerical agreement with a proposed rational leading-term ratio. The introduction accurately distinguishes this numerical agreement from a proof of rationality or exact equality and distinguishes the height calculation from the additional arithmetic hypotheses used in the leading-term criterion.

Section 9 develops a separate consequence of the same geometric construction. The reciprocal family has parameter

\[
z=\frac{5u^2-729}{u^2-5},\qquad w=\frac{729}{z},
\]

and carries two named homologically trivial cycles. Proposition 9.1 detects independent seven-adic Abel–Jacobi classes at two additional rational fibres. Proposition 9.3 establishes independence throughout an explicit congruence neighbourhood of the seed fibre, hence on the integer progression \(u=7+11155n\), apart from the finitely many excluded parameters. It then strengthens this to a density-one statement among rational parameters ordered by \(H(a/b)=\max(|a|,b)\), with at most \(O(H^{3/2}\log H)\) exceptions.

This family assertion is a substantial and useful extension of a result about one elliptic curve. Its content is the persistence of two specified geometric classes, not merely the existence of an abstract lower bound. The proof combines explicit residual detection at the seed with a finite cover recording both classes. The constant in the exceptional-set estimate depends on that cover and is not made effective. The theorem gives a lower bound of two, not an exact Selmer dimension or an exact analytic rank. It is a statement about parameters; no density assertion by elliptic-curve conductor or by distinct isomorphism classes follows as stated. The final assertion of infinitely many distinct j-invariants is appropriately weaker.

The PDF does not permit an independent assessment of the novelty of this family result relative to the literature. Its mathematical contribution within the manuscript, however, is explicit and does not depend on accepting the proposed exact leading-term identity.

## Correctness of the progression argument

The proof of Proposition 9.3 has the necessary three components: finite local conditions, residual independence, and an exclusion of integral torsion that could otherwise prevent residual independence from implying rational independence.

First, the good-reduction calculation at seven treats all rational parameters, including those whose reduced denominator is divisible by seven. For coprime \(a,b\), the quantities

\[
D=a^2-5b^2,\quad N=5a^2-729b^2,\quad P=a^2-27b^2
\]

are seven-adic units: when \(b\) is a unit, a zero would require one of \(5,3,6\) to be a square modulo seven, and when \(7\mid b\), \(a\) is a unit. Thus the displayed rescaled Weierstrass equation has unit discriminant. This addresses a potential denominator problem that would be missed by checking only integral parameters. The use of closures of cycles on the smooth proper fifth power, followed by the relative projector and the cited regulator theorem [44, Theorem 3.2], supplies the stated finite condition at seven, subject to that imported theorem.

At other finite primes, the proof explains why the relevant rational local cohomology vanishes. Potential good reduction gives nontrivial Frobenius absolute values after the twist; potential split multiplicative reduction gives the stated nontrivial eigenvalue on the inertia-invariant line. Together with self-duality, local Tate duality, and the local Euler characteristic, this gives the asserted vanishing. This argument is stronger than a mere assertion that the classes are unramified and accommodates bad reduction of the elliptic curve. At the real place, seven-primary cohomology presents no additional obstruction.

Second, congruence to the seed at 23 and 97 preserves the specified marked geometric data and gives the residual rows \((0,1)\) and \((3,0)\). Their determinant is \(-3=4\) modulo seven. The factor arising from the degree-three transport and the conventions for the half-traces matter here; the manuscript identifies the companion results used for them. The numerical row values and the underlying graph formula remain imported inputs in this review. Conditional on them, the independence deduction is correct.

Third, the congruence at five serves a distinct purpose. The seed trace \(-3\) and determinant \(5\) on the elliptic Tate module give \(\det(1-F_5\mid M_u)=1\) modulo seven after the fifth symmetric power and twist, as stated. I checked this elementary determinant from those inputs. Consequently \(M_u^{G_{\mathbf Q}}=0\), and an invariant in \(V_u/T_u\) would produce an invariant of order seven. The resulting injection from integral into rational cohomology justifies scaling a hypothetical rational dependence to a primitive integral dependence and reducing modulo seven. The proof does not assume this injection without explanation.

Finally, \(5\cdot23\cdot97=11155\). The Chinese remainder implication for the displayed progression is therefore correct. Since a nonempty Zariski-open subset of the parameter line has finite complement, the open-set restriction removes only finitely many members of the progression.

## Correctness of the rational-height argument

The density assertion requires more than the progression, since an integer progression has density zero among rational parameters of bounded height. The manuscript supplies the additional argument rather than inferring density from the local congruences.

The spread-out cycles and the relative projector give two classes in \(H^1(U,\mathcal M)\). The projector selects the fifth cohomology row, and its denominators are units modulo seven. The Leray edge construction and its compatibility with specialization are the right mechanism for identifying the fibre classes with the reductions of the named integral classes. The construction relies on the stated extension and compatibility of the marked maps; the PDF explains where those facts come from and how finite presentation supplies an open neighbourhood of the seed.

The simultaneous cocycle construction is appropriate. Choosing cocycles \(\alpha,\beta\) and the linear representation \(\rho\), their joint finite image in

\[
(M_*\oplus M_*)\rtimes\operatorname{GL}(M_*)
\]

records both classes and the coefficient action in a single finite étale cover. A coboundary relation between the two classes on this image would restrict to a relation at the seed; the seed calculation excludes it. The image also contains a linear element with no fixed vector, supplied by Frobenius at five at the seed.

If a rational specialization has the full finite image, inflation is injective in degree one and the coefficient module has no global invariants. Thus both residual independence and the exclusion of integral torsion hold at that specialization. The earlier local-condition calculation then places the resulting independent rational classes in the finite Selmer group. This chain uses full arithmetic specialization image. It does not require an unstated assumption that the cover is geometrically connected or has no constant-field extension.

The final passage to quantitative Hilbert irreducibility is logically consistent. A primitive element for the finite Galois extension has conjugates with the faithful regular action of the finite group. Away from finitely many bad specializations, the specialized splitting group identifies with the specialization image. The rational-point bound attributed to [64, §1.1, Theorem 1.2] then gives the stated \(O(H^{3/2}\log H)\) exceptional set. Since the total number of reduced rational parameters of height at most \(H\) has order \(H^2\), this is density one. Finite deletions from the open set do not affect the conclusion.

I can verify this reduction to the cited quantitative theorem from the PDF. I cannot verify the exact statement, conventions, or version of [64] without consulting that source. In particular, the rational-height formulation, rather than an integer-only formulation, is essential. The manuscript explicitly cites the rational version; it does not silently transfer an integer estimate to rational parameters.

The final infinitude assertion is also correct: the displayed j-invariant is a nonconstant rational function of the parameter, so it has finite fibres and cannot take only finitely many values on the infinite progression.

## Other claims in §9 and imported inputs

For Proposition 9.1, the displayed determinants are correct: \(20=6\) modulo seven at \(u=3/2\), and \(3\) modulo seven at \(u=78/25\). The sign change in the reciprocal column under \(u\mapsto -u\) agrees with the odd projection and the family convention in §4. The distinct torsion-excluding Frobenius calculation is again necessary. The PDF supplies the numerical inputs but not enough of the finite-field graph calculation to reproduce all of them independently. I therefore regard the row values, model identifications, and the quoted determinant values at eleven as stated computational or companion inputs, not as independently verified results of this report.

Proposition 9.2 is explicitly an enclosure using specified local analytic data. Its interval contains zero and cannot establish exact central vanishing. The text states that limitation accurately. I have not replayed its coefficient calculations, kernel estimates, or tail bound; the PDF does not itself provide all data required for that replay. The analytic enclosure is not needed for Proposition 9.3 and should not be used as evidence replacing its geometric proof.

The most consequential external dependency of the family argument is [46]. It supplies the marked maps, the integral projected realizations, the graph functional and its transport normalization, the seed rows, and several specialization facts. These are mathematical premises with different roles, not merely a reference for terminology. The numerical independence tests are compelling only once their identification with the named Abel–Jacobi classes is accepted. The citations are reasonably specific, but a full publication review must also verify those cited results. The same qualification applies to the regulator theorem [44] and the quantitative Hilbert theorem [64], though those are general imported theorems rather than this family's specific computations.

## Comments for revision

1. **Principal verification issue; not an identified mathematical defect.** Add a short inventory of the exact companion inputs to Proposition 9.3, separating the two residual rows, the normalization and specialization of the graph functional, and the integral cycle-class realization. This would make the dependency on [46] precise without reproducing that paper. The editor should ensure that the cited December 2026 version is available and that these items receive an independent mathematical check.

2. **Minor exposition.** State the rational-height form of the quantitative Hilbert irreducibility theorem used here, including its applicability to the arithmetic finite Galois cover and the dependence of the implied constant on the cover. The present application is coherent, but a short statement would let the reader verify the exponent and height convention without reconstructing them from a citation.

3. **Minor exposition.** Explicitly say that the three congruence conditions have two different purposes: 23 and 97 detect independence, while five excludes integral torsion. This is already visible in the proof but deserves a sentence before the calculations.

4. **Minor organization.** Give the family result a short mention in the introduction or the status table. A density-one lower bound for two named cycles is a meaningful additional theorem and currently appears only near the end of a long manuscript.

5. **Minor precision.** State once that further shrinking of the smooth parameter open changes only finitely many rational parameters, and keep the distinction between density by parameter height, infinitely many j-invariants, and any possible density by elliptic-curve arithmetic height explicit.

## Editorial assessment

For §9, the manuscript provides a coherent mathematical proof rather than a numerical extrapolation from isolated fibres. The two potential points of failure—the passage from residual to rational independence and the passage from a progression to density one—are both addressed by explicit arguments. The local calculation at seven also handles rational parameters with seven-divisible denominators. I found no reason in the PDF to reject either lower-bound claim.

The remaining issues in this focused reading are predominantly exposition and verification of imports. I recommend minor revision of §9, with the specific companion inputs checked as part of the publication process. I reserve judgment on the separate main height theorem, its numerical certification, and the broad novelty assertions, which require a different and substantially larger review.
