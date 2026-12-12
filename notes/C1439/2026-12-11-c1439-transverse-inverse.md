# C1439 · The GIT inverse across all ramified quartic contacts

11 December 2026 · Research proof over $\mathbf C$. This continues `2026-12-11-c1439-two-cusp-normalization.md` (TN), taking its §§1–6 as input along with its companions DC and MC. No independent priority claim. For the comparison see R4 of `2026-12-11-c1439-reconstruction-audit.md`.

**Proposed theorem.** The rational inverse from the normalization $\widetilde Y$ of the reduced second Voronoi cubic intermediate-Jacobian closure to cubic GIT is regular at **every** point over a TN product $E_1\times E_2\times\bar t_3(D)$. This allows both nodal elliptic tails, irreducible nodal plane quartics (including smooth ones), and two transverse smooth conics. On every marked choice its value is the plane reconstruction with those ordered contacts. A smooth contact gives an $A_2$ endpoint, a nodal one an $A_3$ endpoint, and nodes off the line persist. Two coincident contacts at a node give two $A_3$ endpoints. In particular the calculation in TN §7 holds for all transverse approaches as well.

This is a morphism to GIT in a neighborhood of the indicated fibers. It neither parametrizes all periods of $A_3$ degenerations nor proves an open immersion for a larger decorated cubic space.

## 1. Factoring the node parameter on the normalized chart

Use the line cover over the diagonal base of TN. For $i\in J$ take its coordinate $t_i$ with $t_i^2=s_i$ the node parameter, up to units. Work in the smooth ten-dimensional normalization chart of TN §5, with $u,v$ the two mixed columns, $w$ the elliptic pair block and $U,V$ their free parts in $H=\ker L$. Write $b,d$ for fixed linear coordinates on the respective free columns, nonzero on the chosen directions (that is, the linear functionals are nonzero on the direction vectors). They are normal parameters to the lifted diagonal. Indeed the two column differentials there have the prescribed nonzero contact directions separately, also in the cyclic-basis chart. Each column vanishes when its corresponding parameter does, by the local forms in TN §5 and elimination. Thus
\[
 u=bP_1,\qquad v=dP_2,\qquad w=bdW .
\]
On the lifted diagonal the $P_i$ are contact lifts, up to units. Here column indices 1 and 2 label the factors, independently of the indices for nodes.

**Divisor assertion.** For each incidence of column $k$ with a node $i$ at the center there is a smooth divisor $B_{ki}$ on the normalized chart. On $B_{1i}$,
\[
 t_i=0,\quad u\in\mathbf C m_i,\quad w=0 .
\]
On $B_{2i}$ interchange $u,v$. As divisors near the center,
\[
 \operatorname{div}(t_i)=\sum_{k\text{ contacting }i} B_{ki}.
\]
In particular if the two contacts coalesce at a node this is a sum of two distinct divisors even away from the diagonal in the sense of germs.

Here $m_i$ is the seam direction of TN §4. On $t_i=0$ it represents the corresponding node in the canonical plane. This follows directly by evaluating the dualizing frame at the node in a logarithmic generator. Its coefficients are the residues, which are the periods around the vanishing loop up to a common factor. The diagonal base is a curve chart by TN §3.

To construct $B_{1i}$ set $t_i=0$ on the line cover. Take $u$ along $m_i$ normalized by $b$. Set $w=0$. The zero-frequency property of TN §4 makes the entire normalized theta function factor there as
\[
 f(x)\,\Theta_{2D}(y,z;v).
\]
Indeed every retained term is independent of the seam variable, so the coupling with the first elliptic factor drops out. This works with other node parameters present. Solve $\Theta_{2D}(0,0;v)=0$ for the normal component of $v$ as in DC §1. This gives exactly the eliminated solution by uniqueness. All undivided gradient equations vanish. Every remaining divided row except that for $i$ vanishes too, first with all other $t_j\ne0$, then identically by continuity.

Put $V=dR$ with the chosen functional on $R$ equal to one. Divide the one remaining row by $bd$, using the bilinear presentations of TN §4. It gives one scalar equation for the affine direction of $R$. At the center its linear functional on the two-dimensional second column is nonzero. Indeed evaluation of the divided pencil on the first contact gives a one-dimensional space of linear forms, for the square pencil and also for the double-root pencil $\langle z_2^2,z_1z_2\rangle$ at $[1:0]$. The other row vanishes identically under this substitution, so it is precisely the $i$ row that is nonzero as a functional. Its kernel is the other contact. The implicit function theorem gives a unique direction near the selected one with all diagonal coordinates except $t_i$, and $b,d$, free.

This smooth ninefold lifts into the specified normalization. Where $bd\ne0$ it is in the nonsplit solution of TN §5 and the normalization lift there is unique. At a double determinant root the cyclic parameter is the ratio of the two coordinates of the first column in the cyclic basis. Both have the factor $b$, and the denominator divided by $b$ is a unit at this contact. Hence the lift extends, including at $b=d=0$. At simple roots the two choices are distinguished by their limiting directions. Projection back to the free parameters is the identity, so the lift is a smooth embedded divisor. The construction for $B_{2i}$ is symmetric. On $B_{1i}$ the vector $P_1$ stays proportional to $m_i$ even at $b=0$, by continuation from $b\ne0$. The same holds for $P_2$ on $B_{2i}$. Since $b,d$ are free on each constructed divisor, its intersection with the lifted diagonal is smooth and reduced.

At a double contact these two divisors are distinct. On the ordered diagonal, write $q(x)=a(x-p)(x-h)$ and let $r$ be the root of $G$ at this node as in TN §2. The two divisors restrict to $p=r$ and $h=r$ respectively, since the specified seam direction is the node. These are distinct smooth reduced germs. Indeed one can vary the two ordered roots freely with the coefficients transverse to the line fixed, and $G'(r)\ne0$. The same test at a simple contact gives a single reduced factor. More explicitly, the restriction of $t_i$ is a unit times $q(r)$ by TN §2. Each constructed divisor is contained in its zero locus, and has a nonzero restriction as a local equation on the diagonal by the freely varying contacts. Thus each contributes at least its indicated factor. The product accounts for the entire diagonal restriction, so division leaves a unit already in the ambient local ring. This proves the divisor assertion, with multiplicity one. Different nodes give distinct factors by the same restriction test.

## 2. Correcting the projective frame

Let $a_k$ be a local defining equation for $B_{ki}$ if contact $k$ is nodal at the center, and one otherwise. There is at most one node per contact. The key substitution in the normalized theta function is
\[
 \mathcal T(X,Y,z)=
 \frac{\Theta(b a_1 X,d a_2 Y,z)}{bd\,a_1a_2}.
\]
All variables except the theta arguments stand for their values on the normalized chart. This quotient is holomorphic. The factors $b,d$ follow from elliptic splitting at zero column, as in DC. On $a_1=0$ the factorization of §1 gives the factor $f(0)=0$. On $a_2=0$ the other elliptic odd factor vanishes. All indicated nonunit divisors are distinct and reduced. Holomorphic divisibility follows in the smooth local ring, also with the theta arguments as variables. No pathwise comparison of orders of $t_i,b,d$ is required.

Take the homogeneous cubic part in $X,Y,z$. On the dense smooth period open it represents the inverse cubic by the ordinary theta cubic theorem used in DC. On $b=d=0$ and initially $a_1a_2\ne0$, DC §2 gives
\[
 XYL+X\,Q_2/a_2+Y\,Q_1/a_1+C/(a_1a_2),
 \quad Q_k=\partial_{P_k} h_3,\quad C=W h_3+\partial_{P_1}\partial_{P_2}h_5 .
\]
The four coefficient groups extend separately by holomorphy of $\mathcal T$. The coefficient of $XY$ stays $L\ne0$. On $H$ the binary forms $Q_1,Q_2$ are units times $G(p)\ell_h^2,G(h)\ell_p^2$ respectively by TN §4, including at coincidence. Each $G$ evaluation has exactly the corresponding $a_k$ factor on the diagonal, up to a unit, by the divisor calculation. Thus the divided binary forms are nonzero squares up to units. The quartic discriminant is proportional to the plane equation on the dense ordinary locus by DC. Proportionality extends by the closed condition of linear dependence, and the scalar is a unit since the product of the binary squares is nonzero on the line as a polynomial. Translating $X,Y$ and absorbing units gives exactly the plane construction. TN §7 now gives the claimed singularities, including the nonzero quartic residual coefficient at coincident nodal contacts. Its only singularities are among $A_1,A_2,A_3$, within the stable range $A_1$ through $A_4$ of the criterion cited in MC (audit H2, Theorem 1.1(1)).

## 3. Descent

Stability is open, so the cubic jet defines a local holomorphic map to stable GIT. Chart changes and stabilizers give the same map by agreement on the dense smooth cubic open and separatedness. It descends to the normalized coarse chart. Take the reduced algebraic graph closure of the rational inverse in the product with projective cubic GIT. Analytically over these germs its fiber consists of the single value just obtained, since the open graph is analytically dense in its closure. The projection is proper and birational and hence finite near each such fiber by quasi-finiteness there. Normality of $\widetilde Y$ makes it an isomorphism there. This proves regularity in the algebraic sense.

## 4. All GIT limits and the unnormalized graph

Let $\Gamma\subset Y\times\mathrm{GIT}$ be the reduced graph closure from smooth cubics. Its projection to $Y$ is finite near each product in the theorem. The set of values over such a product is exactly
\[
 \{\text{theta-lines of }D\}/\operatorname{Aut}_{\mathbf P^2}(D)
\]
via plane reconstruction. In particular over a general one-node quartic there are exactly **22 stable cubic values**, 16 of type $2A_2+A_1$ and six of type $A_2+A_3$. These exhaust limits of arbitrary smooth cubic periods approaching that product.

Indeed finiteness of normalization allows shrinking the base so the morphism of §3 is defined on its whole preimage. Its graph maps finitely to the product with GIT by base change of normalization and a closed embedding. The reduced image is exactly $\Gamma$ by density and properness. Thus every limit occurs on a normalized chart, and every chart gives a limit. TN §5 enumerates the preimages using any one marked lift, with chart stabilizers allowed to permute them. Interchanging the contacts interchanges the endpoints without changing the unlabelled cubic. The two endpoints are intrinsically the only singularities worse than nodes. A projectivity of cubics therefore preserves their joining line and induces a projectivity on the plane quotient, preserving the discriminant and taking the indicated line to the indicated line. Conversely DC §2's translations and scalings lift such an equivalence. That calculation requires only nonzero binary squares with the same zeros up to order and proportional plane discriminants. It works for singular quartics as well. TN §7 supplies the count and trivial automorphism assertion in the general one-node case.

**Scheme check on the smooth-core open.** Suppose $D$ is smooth with trivial automorphism group and the elliptics are smooth, distinct and have no extra automorphisms. Then the fiber of $\Gamma\to Y$ has **28 reduced points**, even with hyperflexes. Locally at a given graph point its projection identifies the graph germ with the reduced part of $Y$ for the corresponding single bitangent. In contrast, the normalization records the ordered contact, with degree two on the product for each line.

For distinct contacts the two branches of that bitangent meet scheme-theoretically in the product locus $Z$ by DC §1, also in coarse coordinates. The two GIT maps agree there by endpoint exchange, so they descend to the reduced union by the fiber product description of its local ring. For a hyperflex the coarse ring in DC §1 is
\[
 R\oplus\lambda(B,D')R,\qquad
 R=\mathbf C\{s,\delta,B,D'\},\quad \lambda^2=\delta,
\]
where $B,D'$ are the squared column parameters. A holomorphic function on the normalization belongs to this ring exactly when its restriction at $B=D'=0$ is even in $\lambda$. The GIT map satisfies that condition in every local target coordinate since exchanging the contacts preserves the cubic class on $Z$. This proves descent in both cases. Projection to $Y$ is consequently a closed immersion on each such graph germ. Different lines give distinct graph points and all local branches were accounted for above. This gives the scheme fiber statement. The graph remains nonnormal at these points.

## Mystery ledger

An independent cold referee checked §§1–3 conditional on TN, DC and MC and recommended minor revision. The continuation and reduced-intersection details above incorporate that feedback. The §4 graph calculation was added separately and was outside that read.

The ej + tt check targeted the double nodal contact where division by a single node root in either one column would be wrong. The root itself factors on the normalized chart, and the two factors belong in different columns. This also gives the full transverse result when both contacts hit different nodes. Section 4 uses finiteness to exhaust all stable limits and separates the 28 reduced graph points over the smooth-core open from the 56 choices counted with multiplicities in normalization. The scheme lengths in the nodal-core graph have not been computed. The individual tail parameters are forgotten by the GIT value on the diagonal. Identifying the modification over an $A_3$ deformation, including nonsplit tail extension data, remains open. This proof does not address three cusps or the five-factor normalization.
