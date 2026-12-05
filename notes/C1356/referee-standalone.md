# Referee report

**Manuscript:** *Two independent Selmer classes in the reciprocal Fano family*, dated 5 December 2026, four pages.

**Recommendation:** Minor revision, suitable in principle as a short specialist note or as a corollary appended to the underlying geometric paper. I found no internal mathematical defect in the argument as presented. The recommendation assumes the correctness and applicability of the explicitly imported results and computations; this review does not independently certify those sources or establish priority.

**Inspected PDF:** `/home/tavis/src/othello/notes/C1356/report.pdf`.

**SHA-256:** `199794ebf791999b4ae71d7124ec4787a26543d235d00804b57f8507c38c5572`.

I read the entire PDF, including its bibliography. The PDF was the sole mathematical source for this review. I did not consult the cited papers, other project documents, earlier reviews, manuscript sources, or the web. Arithmetic checks below were performed directly from the displayed formulas. Consequently, a distinction is necessary between an internally sound deduction from stated inputs and independent verification of those inputs.

## Summary and significance

The note starts with two marked Fano-surface cycles whose residual Abel–Jacobi measurements are known at one rational parameter. It spreads the named cycles over an open subset of a rational pencil and obtains two consequences: independence throughout prescribed residue disks at three primes, and independence for all but at most $O(H^{3/2}\log H)$ rational parameters of height at most $H$. A useful additional calculation proves good reduction at seven for every rational parameter in the open set, including parameters whose reduced denominator is divisible by seven. This supplies the local finite condition uniformly.

The main specialization mechanism is sound and worth making explicit. The finite affine action records both residual cohomology classes together with their linear representation. A specialization with the full finite image preserves independence of the two classes and absence of invariant vectors. The latter condition is then used to pass from integral residual independence to independence over $\mathbf Q_7$. Recording only the elliptic torsion representation would not by itself provide the first of these conclusions; the manuscript does record the necessary cocycle data.

Within the claimed scope this is a modest but useful extension from a named fibre to an arithmetic family. It gives a lower bound, not an exact Selmer dimension, and the text does not overclaim otherwise. The nonconstant $j$-invariant ensures that the progression yields infinitely many distinct elliptic isomorphism classes over an algebraic closure. The density statement concerns rational parameters of this particular pencil and its chosen height; it is not a density statement about all elliptic curves. The manuscript states that scope correctly.

The general Hilbert-irreducibility step is an application of an established method, not a new quantitative theorem. The principal geometric construction and seed computations are imported. Moreover, reference [2] is described as already containing the rational-pencil persistence and density-one consequence. The note's status as a separate publication therefore needs a clearer explanation of what is newly supplied here, what is a complete exposition of earlier work, and how it relates to [1] and [2]. I cannot determine independent novelty or the appropriate journal's threshold from the permitted material.

## Mathematical assessment

### 1. Geometry, projector, and coefficient normalization

Input 2 identifies the two cycles by their markings, based incidence maps, half-traces, and transports. The denominators $2$ and $120$ are invertible at seven, so the displayed operations do not themselves introduce a seven-adic denominator. The description of the half-trace as half the finite pushforward is valuable, particularly at split fibres: it prevents the construction from being mistaken for a choice of one marking.

The projector calculation has the correct sign and twist. On the tensor product of five degree-one cohomology groups, geometric permutations introduce the Koszul signs, so the signed correspondence average induces the ordinary symmetric projector. Using $H^1_{\mathrm{ét}}(E,\mathbf Z_7)=T_7(E)(-1)$, the twist by three produces $\operatorname{Sym}^5T_7(E)(-2)$. The degree-six geometric cycle class is killed by the projector, leaving the degree-one arithmetic cohomology class with that coefficient module.

The spread argument is concise but mathematically intelligible given the imported geometry: smooth models over the marking curve, extension of maps to good abelian schemes, extension of the transports, and compatibility of pushforward and trace supply the relative cycles. The nonempty open containing the seed is essential. Its existence is asserted through the smooth marked reductions and incidence charts, rather than established by equations in this note. That is a dependency on the named input, not an internal contradiction.

I could not independently reproduce the Fano-surface construction, incidence maps, or the four graph values from the PDF alone. The note does not supply the equations or finite computations necessary for that task. Such reliance on a properly accessible earlier paper is acceptable, but must remain explicit.

### 2. Good reduction and local conditions

Lemma 4's arithmetic is correct. For coprime integers $a,b$ with $b>0$, the three expressions

$$D=a^2-5b^2,\qquad N=5a^2-729b^2,\qquad P=a^2-27b^2$$

are seven-adic units. When $b$ is a unit, their vanishing would require one of $5,3,6$ to be a square modulo seven. When $7\mid b$, coprimality makes $a$ a unit and all three expressions remain units. The identities

$$z=N/D,\qquad z+27=32P/D,\qquad z-5=b^2(-704/D)$$

are correct. Substituting $x=b^2X$, $y=b^3Y$ gives an integral equation with the factor $d=-704/D$ in place of $e$. This is a legitimate change over $\mathbf Q_7$ even when $b$ is not a unit. The resulting discriminant is a unit, so the denominator case is genuinely covered.

The application of the smooth-projective regulator input is plausible and uses the right target twist. Closing the cycles on the good fifth-power model and applying the extended projector is the correct way to obtain model cycles with the desired generic restriction. The conclusion at other finite primes is explicitly delegated to [1, Proposition 4.1(1)], including bad-reduction primes; there is no unnoticed assumption that those primes are good. The real-place assertion is correct because the cohomology is seven-adic.

For readability, Input 3 should state the regulator hypothesis in the exact form used: a cycle on the smooth proper model whose geometric generic class is zero after projection. The present phrase “a homologically trivial ... cycle on that model” leaves the relevant fibre implicit, while the proof checks the generic geometric class. I regard this as a precision improvement, not evidence that the regulator theorem fails to apply. Its exact external statement was not checked in this review.

### 3. Arithmetic checks and fixed-prime independence

The following checks agree with the printed claims:

| Item | Independent calculation from the PDF |
|---|---|
| Seed parameters | $z=-11$, $w=-729/11$, $c=-21/11$ |
| Seed short equation | $A=-25657344$, $B=50309627904$ |
| Discriminant | The displayed expression agrees with $-16(4A^3+27B^2)$ at the seed; the general identity also follows by expansion |
| Elliptic point counts | $\#E(\mathbf F_5)=9$, $\#E(\mathbf F_{23})=21$, $\#E(\mathbf F_{97})=105$ |
| Frobenius at five | Trace $-3$ and determinant $5$ give $\det(1-F_5\mid\operatorname{Sym}^5E[7](-2))=1$ in $\mathbf F_7$ |
| Marked roots at 23 | $z=12$, with roots $\pm9$; $w=9$, with roots $\pm3$ |
| Marked roots at 97 | $z=86$, with roots $\pm38$; $w=66$, with roots $\pm39$ |
| Measurement matrix | The imported rows $(0,1)$ and $(3,0)$ have determinant $-3=4\pmod7$ |
| Progression modulus | $5\cdot23\cdot97=11155$ |

The point counts verify that seven divides each of the two relevant elliptic group orders exactly once. Both measurement primes are different from one modulo seven. The isogeny transformation factor $(\deg\phi)^2\phi$ is explicitly included, as are the half-traces and reciprocal coordinate scaling. I found no missing normalization factor within the stated deduction. The graph entries themselves remain imported computations, and should not be described as independently verified by the point-count checks.

The residue-disk argument is sound given compatibility of the imported graph functional with these smooth specializations. The multiplication-by-seven sequence does give an injection $H^1(\mathbf Q,T_u)/7\hookrightarrow H^1(\mathbf Q,M_u)$. The auxiliary prime five supplies the separate invariant-vector condition. From $M_u^{G_{\mathbf Q}}=0$, any putative invariant in $V_u/T_u$ would yield one of order seven, so $H^1(\mathbf Q,T_u)$ injects into $H^1(\mathbf Q,V_u)$. Clearing the seven-adic valuations of coefficients in a rational relation then contradicts residual independence. This last step is necessary and is correctly supplied.

### 4. The density-one argument

The projected Leray calculation is consistent: only relative cohomological degree five survives, so total degree six identifies with $H^1(U,M)$. No additional degeneration assertion is needed after this projection. Compatibility with specialization gives the reductions of the particular named integral classes, rather than merely some classes on each fibre.

The cocycle law makes the displayed affine map a homomorphism with finite image $G$. A dependence in $H^1(G,M_*)$ would restrict to the forbidden seed dependence. Similarly, the seed representation provides the absence of fixed vectors. At a full-image specialization, the elementary inflation argument preserves the cohomology classes, and the linear representation has the same invariant space. Changes of paths only conjugate the data. These are the correct ingredients for the conclusion.

Passing to a primitive element of the finite Galois extension is also legitimate. Away from the excluded collisions and poles, the action on its distinct conjugates is faithful, so the specialized splitting group detects exactly the specialization image. The stated quantitative Hilbert irreducibility input then gives the claimed exceptional-set size. Deleting finitely many rational points affects this count by a bounded amount, and the total number of rational parameters of the specified height is of order $H^2$. The additional positive-integer assertion follows from the separately stated integer version of the input. I found no confusion between integer height counting and rational height counting.

## Defects ranked by severity

### Essential changes before publication — editorial and attribution issues

1. **Make reference [2] usable or remove its role as an external dependency.** As printed, it has a title, internal card identifier, date, and revision, but no author or public location. A journal reader cannot reliably identify or retrieve it. Where the present note reproduces an argument completely, say so without requiring that inaccessible item for verification. Where the relative spread or other geometric facts still depend on it, provide an accessible reference or include the necessary argument. This is the most important presentational issue because the existence of the relative cycles is an actual hypothesis of Section 3.

2. **Explain the contribution relative to [1] and [2].** The note calls the result proved while attributing substantial geometry, seed measurements, and an earlier density-one consequence elsewhere. A brief introduction should identify the original contribution, the material re-proved here, and the intended relationship to those works. The current text supports correctness more clearly than it establishes a case for a separate publication.

3. **Prepare a conventional bibliography and front matter.** Supply author information; remove the internal “C1356 research note” designation from a journal submission; give author and retrievable publication information for [2] if retained; and complete the bibliographic details of [4], including year and version or final publication details as applicable. The DOI in [1] and exact theorem citations are useful and should be retained. No assertion about their external accuracy is made here because those sources were not inspected.

These are remediable issues and do not require a new mathematical method or a replacement proof. I found no defect warranting a major-revision recommendation on mathematical grounds.

### Suggestions, not conditions of mathematical acceptance

- Replace “Theorem (Proved)” and “Lemma (Proved)” with ordinary theorem and lemma headings. “Input” headings can be retained if their status as quoted results or computational data is explained once.
- State the regulator input with the exact generic-fibre homological-triviality hypothesis used in Lemma 4, and give the relevant map or specialization in one sentence.
- Include the seed trace at five, $a_5=-3$, beside the determinant assertion. It makes that small but important arithmetic condition easy to check.
- Add one sentence explaining that the finite affine quotient, rather than just the torsion representation, is what preserves both named classes. This is the central idea for readers outside the immediate project.
- Explicitly note that the density is by parameter height on this pencil. The theorem already defines this correctly; repeating it in the final discussion would help prevent an overly broad reading.
- The open set need not be given by a complete polynomial list for the proof to work. If practical enumeration of the progression is an intended application, an explicit admissibility criterion would be helpful.

## Final assessment

The manuscript gives a coherent deduction of two independent rational seven-adic Bloch–Kato classes throughout an explicit congruence family and for density one of the rational parameters. Its arithmetic and local normalization checks are consistent, and its affine specialization argument is complete relative to the imported geometric, regulator, computational, and Hilbert-irreducibility inputs. I recommend **minor revision**, with particular attention to the accessibility of reference [2] and a precise account of the note's incremental contribution. Whether that contribution merits a separate article, rather than incorporation into [1], is an editorial judgment that the four-page manuscript alone does not settle.
