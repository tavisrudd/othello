# C1439 referee report and prior-art comparison

**11 December 2026 · cubic-threefolds · reviewed snapshot 204898f83**

**Recommendation.** Major revision. The explicit marked construction has A− specialist-paper significance, with A potential if the modular argument and descent to the quotient are completed. A fresh Astra referee examined the proof. The full bundle replay regenerated all 16 certificates byte-for-byte. The literature review used targeted passages and citation screening, with zero external papers read end to end. Priority remains open.

## Contribution and closest predecessor

Engel, de Gaay Fortman, and Schreieder already give the universal ten-parameter Segre deformation as a transverse slice of the fifteen-dimensional toroidal chart, with five multiplicative twist parameters and an extension of the intermediate-Jacobian family. Their companion paper gives the same signed five-by-ten ray matrix, column for column. Example 4.14 leaves the five holomorphic twist functions of the Segre slice implicit. [Mumford survey, Example 4.14](https://arxiv.org/html/2507.15695v3) · [Integral ray matrix, Proposition 9.3](https://arxiv.org/pdf/2507.15704v4)

**C1439 gives a prescription for those five functions in a specified marking.** Let the rows of the period correction be expressed using the chosen symmetric complement, with coordinates $\alpha(s)$. On the punctured chart the regular factor of each multiplicative period entry is

$$
\frac{e^{2\pi i\Omega_{ij}(s)}}{\prod_{k=1}^{10}s_k^{v_{ki}v_{kj}}}
= (-1)^{(D_\triangle)_{ij}}\exp\!\left(\tfrac12 P(\alpha(s))_{ij}\right).
$$

The right side extends as a unit to the origin. Five normalized odd-theta gradient equations determine the five coordinates of $\alpha(s)$ uniquely as analytic germs. The cubic Taylor term of the same theta function recovers the marked cubic. On $s_k=0$, every surviving Fourier term satisfies $(v_k\cdot w)^2=1$. Thus the derivative of the cubic at the marked node is proportional to the vanishing theta gradient. Together with the invertible node-smoothing differential, this identifies the persistence divisor of each node to all orders. The units depend on both the marking and the smoothing parameters. Comparing two descriptions requires accounting for changes of parameters by units.

## Correctness and scope

1. **Marked complex chart.** The Gaussian estimate gives normal convergence and Siegel positivity. The phase Jacobian is invertible, the cubic has ten ordinary double points at the central fibre, and the deformation has full Kodaira–Spencer rank. The smooth-fibre identification is convincing given the cited genus-five classification and tangent-cone reconstruction. State the inverse on the intermediate-Jacobian image germ.

2. **Full stabilizer descent.** The six-cycle in the certificate satisfies $M^T\mathbf1=\mathbf1\pmod 2$, while $M\mathbf1=(0,1,0,1,1)^T\pmod 2$. The assertion that the plain lattice action preserves both halves of the characteristic therefore fails. The quadratic-phase check on the six shortest vectors follows from their permutation and does not control higher shells. Exhibit the compensating period translations, their action on all ten smoothing and five transverse coordinates, and equivariance of the gradient equation before invoking uniqueness of the lift. The signed action on the tangent space and the pentagon-phase calculation for the $A_5$ subgroup retain their value.

3. **Theta normalization.** With the printed exponential $e^{w\cdot x}$ the cubic Taylor term uses $1/6$ in the full sum. The script uses $1/48$. The corresponding derivative on $s_k=0$ is one half of the linear-term derivative. With the printed transverse coordinates the phase Jacobian is one eighth of the script Jacobian, giving absolute determinant $1$ in the proof and $2^{15}$ in the script. Both normalizations give the required invertibility. Specify the conversion before quoting numerical smoothing coefficients or Fricke constants.

4. **Fricke transformation.** The symplectic matrix, period transformation, characteristic calculation, and two cubic basis changes pass exact checks. The final numerical test compares eta products on both sides and does not evaluate a transformed genus-five theta cubic. On the branch positive along the imaginary axis the displayed cubic law requires an additional phase $i$. The cold referee found it consistent with the shear factorization. A short proof can retain the common multiplier, apply the exact cubic basis conversion factors $-24$ and $8$, and fix the scalar with the leading coefficient $\widetilde A(0)=1$. Section 3 must also prove the all-orders identity for $f_B$ or explicitly import the proved quotient identity with its hypotheses. Give the harmonic polynomial and coset character used for the valence argument.

5. **Six-ray overlap.** On the four-dimensional boundary face, exactly ten opposite pairs survive. Four residual weights have the form $s_r$ times a unit. Ratios to a nonzero surviving weight have diagonal differential with entries $(-1,1,1,1)$ in the recorded ordering. This supplies a boundary transition to all orders. A transition on a ten-dimensional neighborhood would also have to identify the six transverse smoothing parameters.

6. **Arithmetic scope.** The foregoing chart review concerns complex analytic germs. The odd-prime analytic extension and the claimed five-adic identification with a geometric intermediate-Jacobian limit require separate arguments. A unit determinant proves the Jacobian condition. The five-adic pairing, involution, and finite-precision Tate calculation on explicit data do not by themselves identify the polarized geometric object with descent.

## Portfolio implications

**blown-up-theta-lattice.** The saturation map is defined by the divided square of the polarization and commutes with integral symplectic automorphisms. Hence the node loops act on the Lefschetz saturation quotient by the specified transvections. Their ten rank-one matrices are independent modulo two. The integral local monodromy has image $(\mathbb Z/2)^{10}$ on the quotient and kernel $2\mathbb Z^{10}$ in winding-number coordinates. Applying each transvection minus identity to the distinguished class gives the corresponding distinct vanishing vector. This proves detection of every individual node loop. Source checked at partial depth, Theorem 3.1 and its proof in sections/03-lattice.tex.

**cubic-gluing-resolvent.** The computed matrix identity on an eight-dimensional subquotient of the target $J[2]$ stands. The published five-sheet packet classifies maximal isotropic halves of the two-primary discriminant of the *source* polarization. Its monodromy preserves the rational triple and golden pair. On five projective points over $\mathbb F_4$, translations by $\omega$ and $\omega^2$ mix these subsets. Identifying the computed shears with the published packet monodromy is therefore untenable as stated. Any weaker correspondence must specify the map between the two objects and the markings it transports. Source checked at partial depth, cubic_gluing_resolvent.tex, lines 79–103, 119–137 and 160–201.

## Literature coverage and limits

The following are positive comparisons with the passages consulted. They do not establish priority for the marked period-unit formula.

| Source and depth | Passages used and bearing |
|---|---|
| [Engel–de Gaay Fortman–Schreieder, Mumford survey v3](https://arxiv.org/html/2507.15695v3), partial, PDF and HTML | Definition 2.8, Theorem 2.9, Example 2.16, Proposition 3.7, Constructions 3.11 and 6.6 (excerpt), Examples 4.7 and 4.14, Definition 4.12, Remark 4.15. The regular period term, multiplicative twists and transverse Segre slice are explicit parts of the prior framework. PDF SHA-256 a341ca773e7f20a607fece5e01f7e7d00c614b09632209202617b141919aa3a4. |
| [Same authors, matroids and the integral Hodge conjecture v4](https://arxiv.org/pdf/2507.15704v4), partial, cached arXiv:2507.15704v4 | Introduction, Theorems 1.3 and 1.6 statements, Proposition 2.19, §9.2 Proposition 9.3 and proof of Theorem 1.3. Supplies the integral ray marking. SHA-256 0b22fe30fa822e27c5baaa1b6573ee2647fc453fc2cf412d3e512bc9b48eb478. |
| [Casalaina-Martin–Grushevsky–Hulek–Laza](https://doi.org/10.1112/plms.12375), partial, published PDF | Introduction, Theorem 0.1, Corollary 0.2, Segre passages and Remark 5.7. Establishes the extended period map and matroidal image. Published PDF SHA-256 a05ff788f6f648daab07a76a62b7c452f9462d2ec4219c314c29de0b6a1934bb. |
| [Gwena v2](https://arxiv.org/abs/math/0204041v2), partial, PDF | §§1.2, 3.2 and 4, especially Theorem 6. Segre Prym dicing and lattice computation. SHA-256 bd551372a8f3fd22baf3cf4e57949a349691e516b086d48afdd751cbaa9f5065. The [journal version](https://doi.org/10.1090/S0002-9939-04-07689-0) was checked only in indexed excerpts from pp. 1317 and 1319. The [dissertation](https://openscholar.uga.edu/record/8953/files/gwena_tawanda_200408_phd.pdf) was read at partial depth in §7.1.10, including the identification with the matroid. Thesis SHA-256 93104b15b4898a907dbed39cf9e2bac8bba0d9db9f7e6775692a38282caab9dd. |
| [Grushevsky–Hulek, class calculation v2](https://arxiv.org/abs/1103.1857) and [semi-abelic degenerations v2](https://arxiv.org/abs/1103.1858), partial, browser text | Abstract and selected boundary/class passages in the first, introduction and selected torus-rank passages in the second. Coverage does not settle a rank-five priority claim. |
| [Grushevsky–Salvati Manni v2](https://arxiv.org/abs/2307.05238), partial, cached arXiv:2307.05238 | Introduction, Theorem 5, §5 proof. Any claim about a Hafnian tangent cone at the diagonal must specify the marked branch and reconcile the theorem's component-level smoothness statement. SHA-256 07c4aa2ae8865a8468629444ec8f7539fb1f46cb1bd53a44809c69aa1c17dad6. |
| [van Geemen–Yamauchi v3](https://arxiv.org/abs/1506.05346), partial, cached arXiv:1506.05346 | Introduction and §§1.2–1.4, including Proposition 1.5. Their order-five family and isogeny decomposition are relevant precedents for the arithmetic claims. SHA-256 f263d78728391fc9c1ff836293a484e5caec66b3178ecab3aa1d54b14855baed. |

### One-hop citation screen

| Pinned seed | OpenAlex ID | OpenAlex count / returned | Crossref count | Semantic Scholar count |
|---|---|---:|---:|---:|
| 10.1007/s00222-012-0377-4 | W2054872449 | 16 / 15 | 6 | 0 on DOI record, arXiv lookup rate-limited |
| 10.4310/pamq.2011.v7.n4.a11 | W1966072663 | 12 / 12 | 5 | 11 |
| 10.4310/pamq.2016.v12.n1.a5 | W2963929032 | 5 / 4 | 2 | 4 |
| 10.1112/plms.12375 | W1918161788 | 21 / 20 | 6 | 17 |

OpenAlex returned 51 edges and 44 distinct titles, including 37 abstracts. The screen also covered the 17 Semantic Scholar rows for the last seed, including 14 abstracts. Screening sought the individual modular forms, integral splitting, five-adic uniformization or descent, and explicit marked six- or ten-node charts. The relevant [Frinak dissertation](https://math.colorado.edu/~casa/teaching/mentoring/frinakthesis.pdf#page=131) was checked at partial depth in §13.1, which treats two nodes. Havasi's dissertation was available at abstract/metadata depth through the [CU Boulder listing](https://www.colorado.edu/math/graduate-program/cu-boulder-mathematics-theses); its text required institutional access.

Queries used the pinned identifiers above with OpenAlex works?filter=cites:{W}&per_page=100, Crossref works/{DOI}, and Semantic Scholar graph/v1/paper/DOI:{DOI}?fields=title,externalIds,citationCount. For CGHL the citation list used /citations?limit=100&fields=title,abstract,externalIds. Successful list responses were checked against pagination. A missing row or HTTP 429 was recorded as a coverage gap. Two targeted discovery queries were “Segre cubic intermediate Jacobian period \"regular part\" toroidal Mumford degeneration” and “Segre cubic \"period units\" Mumford R10 theta tangent cone local inverse”. The PDF comparison searched for Segre, the matroid name, period matrices and unit factors, theta gradients, and monodromy cones. The audit did not cover MathSciNet, zbMATH Open or Google Scholar. No matching marked prescription was identified in the passages examined.

## Editorial disposition

Lead with the five period units, the all-orders node-persistence calculation, and the Fricke comparison. Present the six-ray transition with its boundary domain explicit. Retain the saturation-lattice corollary with its exact kernel. The largest open geometric step is an equivariant lift of the full stabilizer action. The priority question concerns the explicit marked theta prescription. Neither the general existence of the Segre slice nor the identification of its matroid needs a new proof of priority here.

Replay used at the reviewed snapshot:

```bash
PYTHONDONTWRITEBYTECODE=1 uv run --with sympy==1.14.0 python3 notes/C1439/run_bundle.py --check
```
