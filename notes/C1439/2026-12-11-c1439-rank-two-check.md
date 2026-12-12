# C1439 · Two checks on the rank-two boundary

11 December 2026 · Research discrepancy note. Two apparent issues in the printed formulas require separate treatment from the extension theorem. No external communication. One complete preprint read in the accompanying C1439 audit by the assigned reader. The published comparison here is partial.

**Source.** Casalaina-Martin, Grushevsky, Hulek and Laza (CGHL), [journal PDF](https://repo.uni-hannover.de/bitstream/123456789/15131/1/Complete-moduli-of-cubic-threefolds.pdf), partial, rank-two coordinate conventions pp. 305–308, Theorem 7.2, Lemma 7.4 and Case A11 pp. 308–312, plus the nodal-tail example by Figure 5. Cache `10.1112/plms.12375` SHA-256 `a05ff788f6f648daab07a76a62b7c452f9462d2ec4219c314c29de0b6a1934bb`. [Preprint v2](https://arxiv.org/pdf/1510.08891v2), full text via the C1439 audit, especially pp. 28 and 48–52, cache `arXiv:1510.08891` SHA-256 `d5b3c69094eee70d5486542952f394308e3aa4bdbc5762a85588ebae4b2d7753`. The statements checked occur in both versions. What follows is our analysis.

## 1. Smooth versus nodal elliptic tail

Lemma 7.4 states rank one for the image of a point over a cubic with exactly one node and one cusp. In the proof the tail is smooth. With that restriction the rank agrees with the one node of the projected canonical cone curve. The full exceptional fiber also has a nodal elliptic tail. The product formula in `2026-12-11-c1439-mixed-reconstruction.md` then gives torus rank **two**. This conclusion only needs continuity on the split locus. Smooth the core node on a fixed cone, use the ordinary one-cusp product with smooth elliptic tail, and let both the curve parameter and the elliptic parameter degenerate independently. One loop identifies the branches of the core node. The other identifies the branches of the rational nodal tail. Their seam vectors belong to different direct summands. Properness of the wonderful model over GIT realizes the limit over the given cubic. Equivalently a nodal tail pair in the discriminant cover contributes an additional anti-invariant loop. The one-node/one-cusp configuration with the elliptic modulus specialized to infinity has dimension seven, so this observation alone does not produce an extra eight-dimensional component.

## 2. The two extension rows are generally different

For the two-ray cone $\sigma_{1+1}$ the two Jacobian coordinates can be exchanged and negated. In the chart they are the two extension rows $b,z$ of the rank-two period, with a further multiplicative coordinate. Projecting along a ray drops its row. In Theorem 7.2 the displayed A11b locus imposes $b=-z$. Even allowing signs and permutation, this forces the **same Kummer point** in both projections. The relation is closed on the two-ray stratum.

Here is a test using the two projections of a single cubic. Take a general smooth plane quartic $D$ with trivial automorphism group and a transverse line $L=0$ meeting it at four distinct points $p,q,r,s$. Factor its binary restriction into the quadratic with zeros $p,q$ and that with zeros $r,s$. Lift to $Q_1,Q_2$ and write
\[
 D:\ Q_1Q_2-LC=0,\qquad V:\ XYL+XQ_1+YQ_2+C=0 ,
\]
where $X,Y$ in the polynomial denote the first two homogeneous coordinates. The two coordinate points are ordinary nodes by the distinct roots. Away from $L=0$ completing the product excludes other singularities by smoothness of $D$. On $L=0$ a singularity off the joining line would require a common root. On the joining line only the endpoints are singular.

Projecting from the first endpoint gives a genus-four canonical curve
\[
 YL+Q_1=YQ_2+C=0 .
\]
Its normalization is $D$, via projection from the second endpoint. Indeed on $L\ne0$ eliminate $Y$. Over $r,s$ it has the two branches at the second endpoint since $Y=-Q_1/L$ has simple poles there, and over $p,q$ it is regular by $Y=-C/Q_2$. The opposite projection interchanges the pairs. Thus the two extension rows are
\[
 \boxed{\quad \pm[p-q],\qquad \pm[r-s]\quad}
\]
up to exchange. This uses the one-node projection to the Jacobian on the open of the boundary and continuity of its lower period block, as in the ray projection lemma of `2026-12-11-c1439-nodal-reconstruction.md` §6. For a nodal curve the gluing torus has class the difference of the two branch points by restriction of the Poincaré bundle. There is no appeal to the rank-two classification. Equality up to sign would give two distinct equivalent effective divisors of degree two on the nonhyperelliptic $D$. This is impossible. The base $J(D)$ is indecomposable and nonhyperelliptic and can be chosen general, so the other three displayed families with hyperelliptic or decomposable base cannot supply these generic points.

The issue can also be seen in the Case A11 Gauss calculation. To impose $b=[p-q]$ use the two divisors $q+r$ and $p+r$ sharing one point, with the same canonical line. In the convention $\theta(u)+x\theta(u+b)=0$ with symmetric theta divisor, the involution exchanging the two sections covers $u\mapsto-u-b$ (exchange the two summands by inversion of the fiber coordinate, up to a constant sign). For $u=q+r-\kappa$, $2\kappa=K_D$, subtracting its image gives $2u+b=2(q+r)+(p-q)-K_D=r-s$ because the four points are collinear. Taking complementary pairs instead generally fails the required difference condition. We make no claim here of a full corrected formula for the multiplicative coordinate or all components.

## 3. A second source for the equality

[Havasi, 2016](https://math.colorado.edu/~casa/teaching/mentoring/havasithesis.pdf), full text via the audit, §4.1.11 (4.1.49–51), distinguishes the curves from the two projections, with common normalization and potentially different branch pairs. Cache `HAVASI:2016` SHA-256 `e61987505a626878ab07e98f04d8bc7d026105ac005d179cfdf7283155943b1a`. [Frinak, 2018](https://math.colorado.edu/~casa/teaching/mentoring/frinakthesis.pdf), partial, §13.6 (13.6.7–8) and the paragraph before Corollary 13.6.1, goes further and identifies the two pairs pointwise. Cache `FRINAK:thesis` SHA-256 `689d04dcc8a4de08021142c9679559a8a9e3830e3a2661ea23911722e5e1677d`. With those pairs interpreted as the gluing points on the common normalization this is incompatible with §2. Changing the basis of the torus cannot rescue equality in general either. For a very general line section the two differences are integrally independent. Indeed, vary a general ordered line section of a fixed general quartic. The ordering cover is connected by full symmetric monodromy (a general projection is connected and simply branched, hence its transpositions generate the full symmetric group). An integral relation holding very generally is an identity for one fixed nonzero coefficient pair by countability. Interchanging just $p,q$ and subtracting would make a fixed multiple of $p-q$ zero if its coefficient were nonzero. This contradicts variation with $p$ fixed and $q$ moving on the curve. Interchanging $r,s$ gives the other coefficient zero as well.

## Dependency check

The nodal and mixed proofs use the extension, the divisorial list and the generic one-node period formula. Neither disputed rank-two formula is an input. The citation to Lemma 7.4 in the mixed note is restricted to the smooth-tail comparison. In the limited check of bibliography and reference files under `papers/cubic-*`, `papers/blown-up-theta-lattice` and `papers/sym5-*`, the matched use in `papers/sym5-fano-heights/sections/marked-source-proof.tex` cites §5 on the chordal divisor. That citation is unaffected. No portfolio-wide clearance is implied.

## Mystery ledger

The ej + tt check identifies the missing shared-point choice using the two independent projections, and isolates the rank jump at infinity. An independent referee read checked both discrepancies against the published PDF. The origin calculation above incorporates its requested clarification. The thesis comparison and independence argument are subsequent additions. The bounded correction search is recorded in `2026-12-11-c1439-reconstruction-audit.md`. A full parametrization with the Poincaré fiber coordinate remains open. These are proposed discrepancies, without a claim about author awareness.
