# C1439 · Two checks on the rank-two boundary

11 December 2026 · Research discrepancy note. Two apparent issues in the printed formulas require separate treatment from the extension theorem. No external communication. One complete preprint read in the accompanying C1439 audit by the assigned reader. The published comparison here is partial.

**Source.** Casalaina-Martin, Grushevsky, Hulek and Laza (CGHL), [journal PDF](https://repo.uni-hannover.de/bitstream/123456789/15131/1/Complete-moduli-of-cubic-threefolds.pdf), partial, rank-two coordinate conventions pp. 305–308, Theorem 7.2, Lemma 7.4 and Case A11 pp. 308–312, plus the nodal-tail example by Figure 5. Cache `10.1112/plms.12375` SHA-256 `a05ff788f6f648daab07a76a62b7c452f9462d2ec4219c314c29de0b6a1934bb`. [Preprint v2](https://arxiv.org/pdf/1510.08891v2), full text via the C1439 audit, especially pp. 28 and 48–52, cache `arXiv:1510.08891` SHA-256 `d5b3c69094eee70d5486542952f394308e3aa4bdbc5762a85588ebae4b2d7753`. The statements checked occur in both versions. What follows is our analysis.

## 1. Smooth versus nodal elliptic tail

Lemma 7.4 states rank one for the image of a point over a cubic with exactly one node and one cusp. In the proof the tail is smooth. With that restriction the rank agrees with the one node of the projected canonical cone curve. The full exceptional fiber also has a nodal elliptic tail. The product formula in `2026-12-11-c1439-mixed-reconstruction.md` then gives torus rank **two**. This conclusion only needs continuity on the split locus. Smooth the core node on a fixed cone, use the ordinary one-cusp product with smooth elliptic tail, and let both the curve parameter and the elliptic parameter degenerate independently. The two nonzero seam vectors belong to different direct summands. Properness of the wonderful model over GIT realizes the limit over the given cubic. Equivalently a nodal tail pair in the discriminant cover contributes an additional anti-invariant loop. The one-node/one-cusp configuration with the elliptic modulus specialized to infinity has dimension seven, so this observation alone does not produce an extra eight-dimensional component.

## 2. The two extension rows are generally different

For the two-ray cone $\sigma_{1+1}$ the two Jacobian coordinates can be exchanged and negated. In the chart they are the two extension rows $b,z$ of the rank-two period, with a further multiplicative coordinate. Projecting along a ray drops its row. In Theorem 7.2 the displayed A11b locus imposes $b=-z$. Even allowing signs and permutation, this forces the **same Kummer point** in both projections. The relation is closed on the two-ray stratum.

Here is a test using the two projections of a single cubic. Take a smooth plane quartic $D$ and a transverse line $L=0$ meeting it at four distinct points $p,q,r,s$. Factor its binary restriction into the quadratic with zeros $p,q$ and that with zeros $r,s$. Lift to $Q_1,Q_2$ and write
\[
 D:\ Q_1Q_2-LC=0,\qquad X:\ XYL+XQ_1+YQ_2+C=0 ,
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

The issue can also be seen in the Case A11 Gauss calculation. To impose $b=[p-q]$ use the two divisors $q+r$ and $p+r$ sharing one point, with the same canonical line. In the rank-one semiabelian group, doubling the first degree-two point would give abelian class $2(q+r)-K_D$. To compare with the extension coordinate one must also account for the choice of origin of the involution exchanging the two sections. The combination $2(q+r)+b-K_D$ gives $r-s$. Taking complementary pairs instead generally fails the required difference condition. We make no claim here of a full corrected formula for the multiplicative coordinate or all components.

## Dependency check

The nodal and mixed proofs use the extension, the divisorial list and the generic one-node period formula. Neither disputed rank-two formula is an input. The citation to Lemma 7.4 in the mixed note is restricted to the smooth-tail comparison. In the limited check of bibliography and reference files under `papers/cubic-*`, `papers/blown-up-theta-lattice` and `papers/sym5-*`, the matched use in `papers/sym5-fano-heights/sections/marked-source-proof.tex` cites §5 on the chordal divisor. That citation is unaffected. No portfolio-wide clearance is implied.

## Mystery ledger

The ej + tt check identifies the missing shared-point choice using the two independent projections, and isolates the rank jump at infinity. A full parametrization with the Poincaré fiber coordinate, and comparison against any erratum, remain separate tasks. These are proposed discrepancies, without a claim about author awareness.
