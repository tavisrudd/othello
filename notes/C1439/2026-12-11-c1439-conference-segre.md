# C1439 · Ten oscillators, two Segre cubics and the switching rate

11 December 2026 · Research note · over the reals for probability, over the complex numbers for projective geometry

**Result.** The two conference eigenspaces account for both halves of the theta calculation. The binary states are the six lowest theta forms evaluated at the ten Segre nodes. The negative eigenspace parametrizes cubics singular at a six-point frame. The quadratic defect at a junction gives a birational parametrization of a second Segre cubic in that negative space. Its Euclidean norm gives the quartic energy. This identifies a constant in `papers/conference-noise-metastability` with a density for six independent normal observations.

For $X_1,\ldots,X_6$ iid standard normal put
\[
 G=\frac{6^{-1}\sum(X_i-\bar X)^3}
          {(6^{-1}\sum(X_i-\bar X)^2)^{3/2}},\qquad d=f_G(0)
\]
using the continuous density at zero, with **no** bias correction. In the paper's units,
\[
 \boxed{\displaystyle m_\star=\frac{4\pi^{9/2}}{\sqrt{15}}\,d,\qquad
 \frac{2g}{m_\star}=\frac{5\sqrt2}{64\sqrt\pi\,d}.}
\]
The second constant is the rate to each other binary state for the untilted problem. This identity uses the proven reduction to $m_\star,g$. It makes no new stochastic limit assumption.

## 1. The same signed matrix

Use the simplex, junction and mass formulas in `papers/conference-noise-metastability/body.tex`, equations labelled `eq:simplex`, `eq:quartic`, `eq:K` and the arc conductance calculation. Use §§1–2 of `proof--segre-r10-marked-chart-theorem.md` for the theta convention.

Write $B$ for the $10\times6$ matrix whose rows are all balanced sign vectors of length six modulo simultaneous sign, choosing one representative each. Then
\[
 B^tB=12I-2J,\qquad C=\tfrac12 BB^t-3I,\qquad
 E_+=\operatorname{im}B,\quad E_-=\ker B^t .
\]
Here $J$ is all ones. Changing a row sign is oscillator switching. The images $P_+ e_k$ of the ten coordinate vectors under orthogonal projection, in simplex coordinates $B^t/\sqrt{12}$, are precisely the projective nodes of
\[
 \sum_{i=1}^6 y_i=\sum_{i=1}^6 y_i^3=0.
\]
Indeed constrained criticality gives all $y_i^2$ equal, and the diagonal Hessian has just the radial kernel on the sum-zero hyperplane.

For the $R_{10}$ theta cone take the five coordinate rays and the five cyclic shifts of $(-1,1,0,0,1)$. The opposite pairs of leading Fourier covectors have coordinates $\pm1$ without isolated signs around a pentagon. They are the constant pair and the five pairs with a consecutive two-block. They span since the adjacent pair sums span in odd cycle length. Orient them as $l_1,\ldots,l_6$ by the theta phases, so $\sum l_j=0$ by the zero gradient. Up to a common sign take the five vectors with two consecutive minus signs and the all-minus constant vector. The displayed relation is unique up to scale. Every $(l_j(v_k))_{j=1}^6$ is balanced, with entries $\pm1$, and the ten rows are distinct projectively since the forms span. Thus
\[
                       B_{kj}=l_j(v_k)
\]
up to switching and ordering. The six theta cubes give the Segre equation in these coordinates. The six states label **forms**, the ten oscillators label **nodes**. The 15 unordered state pairs also index the 15 hyperplanes $y_i+y_j=0$ cutting the cubic in triples of planes. A pair agrees on four rows and disagrees on the six lying on its hyperplane. The two stochastic arcs per pair have no extra multiplicity in this hyperplane count.

## 2. The other eigenspace is the six-node linear system

Switch at a chosen state, called 6. Index rows by $ab\subset\{1,\ldots,5\}$ with positive triple $ab6$. For the unsigned edge-by-vertex matrix $M$ of $K_5$,
\[
 E_+=\operatorname{im} M,\quad E_-=\{w:M^tw=0\},\quad
 P=P_-=I-M(3I+J)^{-1}M^t .
\]
The other five columns are $2M_{\cdot a}-\mathbf1$. For the six-ray cusp take the lattice $\mathbb Z^6/\mathbb Z\mathbf1$ with rays the six coordinate classes. In the dual lattice the Fourier covectors in doubled odd coordinates have six odd entries summing to zero. After removing the six leading eighth powers the exponents are $(l_i^2-1)/8$, so precisely the balanced signs survive. Combine each opposite pair into $w_{ab}(\exp(l\cdot x)-\exp(-l\cdot x))$ with $l$ the row oriented by $ab6$. These ten weights include the phase signs and the regular Fourier coefficients. The leading gradient is $2B^tw$. We use its linear kernel, allowing the linear system to extend across zero weights. Hence the six-ray leading theta gradient $B^tw=0$ is exactly the negative eigenspace condition. In frame coordinates $[e_1],\ldots,[e_5],[\mathbf1]$ in $\mathbf P^4$ the cubics singular at those six points are
\[
 F_w(x)=\sum_{a<b}w_{ab}\prod_{c\notin\{a,b\}}x_c,\qquad w\in E_- .
\]
The coordinate points force square-free monomials, and the last point forces zero row sums by Euler's identity and differentiation. The sum of the ten weighted cubes of the row forms of $B$ on the first five coordinates is $-24F_w$ by expanding and using zero row sums. This fixes the scale here.

Let $U=\mathbf1^\perp\subset\mathbb R^5$, $b(u)_{ab}=u_a u_b$ and $q(u)=P b(u)$. The oscillator paper proves
\[
           \mathcal Q(u)=3\|q(u)\|^2 .
\]
The quadratic term of $F_w(\mathbf1+u)$ is exactly $\langle w,q(u)\rangle$. Indeed the coefficient at $u_a u_b$ is the sum on the complementary triangle, equal to $w_{ab}$. **The quartic is three times the sum of the squared quadratic tangent cones at the sixth frame point**, in any orthonormal basis of the cubic system with its edge metric.

## 3. The image of the defect

The map $[q]$ is the complete system of quadrics through the five points $[a_i]$ with $a_i=e_i-\mathbf1/5$ in $\mathbf P(U)$. Every pairing vanishes there and the five pairings are independent since their symmetric matrices have zero row sums and are determined on $U$. The five points impose independent conditions as a projective frame. On the line through $a_i,a_j$, $q(r a_i+s a_j)=rs P e_{ij}$.

Here is an explicit isometric identification of the target. On the edges of $K_5$ put $+1$ on a pentagon and $-1$ elsewhere. Use its six translates under $A_5$ as columns of $T$. Its stabilizer is the even dihedral group of order ten. Complementation exchanges the two orbits, since multiplying cyclic labels by 2 is odd. The columns lie in $E_-$. The group $A_5$ is transitive on edges, adjacent pairs of edges and disjoint pairs of edges (each corresponding $S_5$ stabilizer contains an odd permutation). Hence $TT^t$ is a combination of $I,MM^t,J$ and vanishes on $\operatorname{im}M$. Trace gives $TT^t=12P$. Also $T\mathbf1=0$ by transitivity and zero edge sum. Thus
\[
 y=Y(u)=T^t q(u)/\sqrt{12}\in H=\mathbf1^\perp\subset\mathbb R^6
\]
is an isometric change of target. The sextic $\sum y_i^3$ in $u$ is alternating under $S_5$, since odd permutations negate and permute the columns. Extending off $U$ by subtracting the mean, it must be divisible by the degree-ten Vandermonde. So it is zero.

For completeness, the base scheme consists of five reduced points. Take coordinates on $\mathbf P^3$ with four coordinate points and the all-ones point. The quadrics are all differences of distinct square-free products. Equality of all products gives exactly those five points, and the differences have differential rank three at each. Blowing up resolves the map. The top intersection of $2h-\sum E_i$ is $8-5=3$, so the image has dimension three. The Segre cubic is irreducible by its isolated singularities. Thus the resolved image is the cubic, of degree three, and the map is birational. Its ten contracted lines give the ten distinct nodes since $T$ has balanced rows and no two are proportional ($P_{ee}=1/2$, $|P_{ef}|=1/6$ for $e\ne f$).

This is the classical five-point construction. Here the source points are the five flat directions through a state and the target nodes are the ten projected oscillator axes. Undoing the switch gives the same ten projective axes in the original negative eigenspace at every junction. In fact the six pentagon axes are all the binary axes of that space, since a zero-row-sum sign pattern has precisely two positive edges at every vertex. This intrinsically identifies the second Segre cubic independently of the selected junction.

## 4. An exact normal-skewness formula

Write $f(y)=\sum y_i^3$ on $H$. The Euclidean four-dimensional Jacobian satisfies
\[
 J_4Y(u)=\frac{\sqrt{30}}9\,|\nabla_H f(Y(u))|.
\]
Indeed the signed maximal-minor vector of $DY$ and this gradient vector (before taking norms) are parallel on the dense regular locus. Both have degree four. The gradient entries have no common factor. To see this directly, outside the five base lines the zero-gradient locus maps to the ten nodes. For $[Y]=[T^t e_{ij}]$, every quadric from an edge weight with $w_{ij}=0$ vanishes. In particular, on the four indices omitting $i$, all mixed differences $(u_a-u_b)(u_c-u_d)$ vanish for distinct indices. Hence three of those four coordinates agree, which already cuts out a union of codimension-two subspaces. This proves primitivity and makes the proportionality constant independent of $u$.

Evaluate at $u=(1,1,-1,-1,0)$. For $r\in U$,
\[
 |DY(u)r|^2=|u|^2|r|^2+\tfrac76(u\cdot r)^2-\tfrac{10}3\sum u_i^2 r_i^2
\]
by projecting the derivative of $b$ ($M^t Db(u)r=-2u\circ r$). The eigenvalues are $2/3,2/3,16/3,10/3$ on the two within-pair differences, $u$, and $(1,1,1,1,-4)$. Thus $J_4Y=8\sqrt{10}/9$. Here $|Y|^2=16/3$ by homogeneity and $T^t b$ has entries $0,\pm4$ by deleting the fifth vertex of a pentagon and counting the signs on the resulting path. Four entries are nonzero. Projecting $3(y_i^2)_i$ to $H$ gives length $8/\sqrt3$, proving the constant.

Let $Z=\{f=0\}\subset H$ and $L=Z\cap S(H)$. The real projective birational map is one-to-one on real Zariski opens. On the affine cones exactly one of $y,-y$ has two real preimages $\pm u$ there, by quadratic homogeneity. The omitted algebraic sets have zero measure in the dimensions integrated. Hence for the even Gaussian weight the two factors cancel. The area formula gives
\[
 \begin{aligned}
 I&=\int_U e^{-\mathcal Q(u)}\,du\\
 &=\frac9{\sqrt{30}}\int_{Z_{\rm reg}}
       \frac{e^{-3|y|^2}}{|\nabla_H f(y)|}\,d\mathcal H^4(y)
 =\frac3{2\sqrt{30}}\int_{L_{\rm reg}}
       \frac{d\mathcal H^3}{|\nabla_{S(H)} f|}.
 \end{aligned}
\]
The last radial factor is $\int_0^\infty r e^{-3r^2}dr=1/6$. These equalities may first be used on nonnegative densities by exhaustion.

The centered normal direction is uniform on $S(H)=S^4$ and $G=\sqrt6 f$ there. The level integral at zero gives the continuous density. Indeed the only critical points on the zero level are the twenty balanced signs, normalized to unit length. On the tangent space at each, the Hessian has two positive and two negative directions (the two mean-zero triples). In Morse coordinates $f=|s|^2-|t|^2$ for two real pairs. Squared radii turn volume into a bounded density times $d|s|^2\,d|t|^2$ with compact support after a cutoff. Integrating on lines of fixed difference gives continuity by dominated convergence, including at zero. Away from these points ordinary coarea applies. Thus the link integral is $\sqrt6\,|S^4|d$ and
\[
 I=4\pi^2 d/\sqrt5 .
\]
Substitution of $m_\star=9(\pi/3)^{5/2}I$ and $g=\sqrt{30}\pi^4/96$ proves the stated formulas. As a second normalization check the four-dimensional radial integral gives $\int_{S(U)}\mathcal Q^{-1}=4I$.

## 5. A rank-20 surface in the integral

This section is independent of the rate proof. The complex pole surface for the corresponding projective residue is
\[
 S=\{\textstyle\sum y_i=\sum y_i^2=\sum y_i^3=0\}\subset\mathbf P^5.
\]
Indeed on the cubic cone the residue of the Euclidean volume form divided by $f$ scales with degree two. Contract with the Euler field and divide by $\sum y_i^2$ to obtain the projective form. On the real unit link its absolute density is exactly the link integrand above, on a double cover of the real projective locus. The quadric misses the nodes. Singularity of the complete intersection would force at most two distinct coordinates by the Jacobian criterion. The first two power sums then force them all zero. Thus this is a smooth $(2,3)$ K3 in $\mathbf P^4$ by adjunction and the complete-intersection cohomology sequence.

Here is a short check of the Picard rank. The even permutations act symplectically by the residue formula. A nonidentity element has isolated fixed points since the action is faithful (the surface spans the hyperplane) and is locally linearizable with determinant one. For cycle types $2^2 1^2,3 1^3,3^2,4\,2,5\,1$ the fixed-point counts are $8,6,6,4,4$. For the first two types the constant-on-cycles space gives six by Bézout. For the other types that space has only two cycles and contributes none. The $-1$ spaces of dimension two contribute two points each when present. For two triples each nonreal eigenspace contributes three by the cubic, while for one triple the nonreal eigenlines fail the cubic. The remaining primitive fourth and fifth eigenlines automatically satisfy the three equations. Intersections here are reduced since the fixed schemes are smooth in characteristic zero.

The topological Lefschetz formula and averaging give total invariant cohomology dimension
\[
 (24+45\cdot8+40\cdot6+40\cdot6+90\cdot4+144\cdot4)/360=5 .
\]
So the invariant part of $H^2$ has dimension three. Its rational orthogonal complement has type $(1,1)$ and supplies 19 algebraic directions, plus the invariant hyperplane class. This proves $\rho(S)=20$. The real integral is on the complement of this surface in a nodal cubic. Picard rank alone does not evaluate the integral as an absolute K3 period.

## Mystery ledger

After checking the two eigenspaces and the birational map, the extra-juice and Tao-style questions were what the map pushes forward, which constants survive, and what its poles know.

1. **Settled.** The 10/6 coincidence, the pentagons, and the five soft lines have one signed evaluation model. Both eigenspaces contain a Segre configuration. The roles of the two sets of six differ.
2. **Settled.** The quartic mass transfers to an ordinary statistical density. The Jacobian constant, affine sheet count, saddle continuity and two-arc normalization are included above.
3. **Settled.** The complex quadratic denominator cuts out a smooth K3 of maximal Picard rank. **Open.** A more explicit value of $d$ would require, for example, identifying the real integration class and computing its period. No closed evaluation or novelty verdict is claimed.

Classical comparison, partial read on 2026-12-11, zero complete external reads for this note. [Dolgachev, *Corrado Segre and nodal cubic threefolds*, §2](https://arxiv.org/abs/1501.06432) describes the quadrics through five points, the ten lines and the Segre equation. Cache `arXiv:1501.06432` v1, SHA-256 `98a898303e06a395bad95888a826e677a955d4b8fc88914c6ede54e31406601e`. The construction and measure computation above are given directly. No numerical experiment is used.

## 6. Attribution addendum and the exact link to `clebsch-passages`

**The quartic, the five-point map and the K3 rank have direct precedents.** With $p_j=\sum u_i^j$ on $p_1=0$ the exact normalization is
\[
 \mathcal Q=-\tfrac52\left(p_4-\tfrac{13}{20}p_2^2\right).
\]
This is the five-nodal member of the Hashimoto pencil. [Hashimoto, Proposition 3.1 and Theorem 4.15](https://arxiv.org/pdf/0904.0072) gives $t_4=(20:-13)$, the node orbit and the transcendental lattice $\operatorname{diag}(6,20)$ on its minimal resolution. [Dolgachev, Proposition 3, Example 4 and Theorem 1](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/icosahedron-Dolgachev.pdf) explicitly gives the Segre quadric-section construction. In our proof the quadric avoids the contracted nodes and cuts the exceptional planes in conics, so the smooth surface of §5 is the resolved model. Alternatively birational smooth K3 surfaces are isomorphic. The rank computation in §5 is an independent check. The parameter $1/2$ of the Clebsch Hessian is a different member.

There is a direct formula using `papers/clebsch-passages/sections/05-conference-operator.tex`, theorem `thm:operator-shadows`. Use its six signed Joubert cubics $J_T(x)=\sum_{|S|=3}\epsilon_T(S)x_S$ with the chosen junction at 6. Their coefficients at $ab6$ are the six pentagon columns of §3 up to ordering and common sign, since the even permutations of the other five act transitively and the edge signs are a pentagon and its complement. Opposite triples have opposite signs. Thus with the matching orientation
\[
 J_T(u,x_6)=x_6\langle t_T,b(u)\rangle-F_{t_T}(u),\qquad
 \boxed{\mathcal Q(u)=\tfrac14\sum_T(\partial_6 J_T(u,0))^2}.
\]
Here $t_T$ is the edge column. The last identity follows from $TT^t=12P$. It explains precisely why the Joubert map with the sixth label placed at infinity occurs in the switching constant. The two six-sets are related by the classical outer action. [Howard–Millson–Snowden–Vakil, §§1.1–1.2, 1.6 and 2](https://math.stanford.edu/~vakil/files/sixjan2308.pdf) give the pentagons and signed triangle construction. The attribution boundary of `clebsch-passages` already calls this geometry classical.

**What this changes.** Credit the exact static quartic and the Segre model to the sources above when discussing this connection. Section 4 concerns the measure, the Jacobian and the rate. The cited geometric statements do not assert an oscillator dynamics, an entropic selection law, or that rate identity. In `conference-noise-metastability` the $13/20$ calculation is a derived local energy formula. Its relevance here is the oscillator normalization and estimates around its five zeros. Treat the possible addition of a historical citation separately from any question about the proof. No priority verdict for the density formula.

Extra-juice and Tao-style follow-up to the ledger. The exact polar sum and the identification of the pole surface are settled. The lattice has determinant 120 by Hashimoto, reducing the search for a modular description. The subsequent `2026-12-11-c1439-skewness-period.md` gives the tube comparison and Gamma product up to a positive algebraic factor. The two cheap checks were matching the pencil parameter with its sign and deriving the factor $1/4$ directly from the polarized Joubert coefficients.

Additional readings on 2026-12-11, all partial. Hashimoto via browser PDF, §§3–4 specified above, no local hash. Dolgachev via the journal PDF and `arXiv:1604.02567`, §3, SHA-256 `0bc06f72c3b3f09be0911078b6c65d4350b5ea6e59ad59bb60a1145d5a85ffc9`. Howard–Millson–Snowden–Vakil via the author copy, cache `10.1016/j.jcta.2008.01.004`, SHA-256 `a875f0bccccc42db97703e9cadf52648a3f4e41b429abd0b05ef84bf6725043c`.
