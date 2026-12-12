# C1439 · Reconstruction from intermediate Jacobians throughout the nodal locus

11 December 2026 · Proof report · complex analytic germs and complex geometric points

## Two claims with different inputs

Let $X\subset\mathbf P(V)$ be a complex cubic threefold with $k$ ordinary double points and no other singularities, including $k=0$. Write $\bar J(X)$ for its extended intermediate Jacobian in the second Voronoi compactification.

1. **Local inverse with markings.** Work in the local toroidal uniformization before stabilizer quotients. Continue the distinguished odd theta characteristic from a smoothing. Divide theta by the product of the leading eighth roots of the boundary parameters. The five components of its gradient at zero cut out a smooth germ of dimension ten at the period of $X$. Its cubic Taylor term reconstructs the cubic in a holomorphically invertible projective frame. After fixing the central identification and a projective slice this gives the analytic inverse to the lifted period map. Each boundary parameter corresponds to smoothing one node, with multiplicity one.
2. **Recovery without markings.** On this locus the map $[X]\mapsto\bar J(X)$ is injective on geometric points. In fact any choice of a boundary ray gives back the corresponding pointed cubic. The input ray specifies which point is marked. Forgetting the reconstructed point gives the same cubic.

The first statement only needs one distinguished local theta germ. The second uses contraction of rays and stable-curve Torelli. The companion `2026-12-11-c1439-unmarked-embedding.md` uses these results to identify the full reduced germ after forgetting the marking. The statements concern intermediate Jacobians. The cyclic-fourfold ball periods provide a separate Torelli theory.

## 1. Geometry of smoothing and projection

Mark a node $p=[1:0:\cdots:0]$ and write
\[
             F=x_0 Q(x)+D(x),\qquad x=(x_1,\ldots,x_4).
\]
The quadric surface $Q=0$ is smooth. Let $C_p=(Q=D=0)$ in $\mathbf P^3$. On a direction with $Q=D=0$, the singularity condition off $p$ is $x_0\,dQ+dD=0$, which determines $x_0$ uniquely if soluble. Locally use $Q$ as one coordinate, absorb the terms of $D$ divisible by $Q$ into $x_0$, and obtain the suspension $x'_0 Q+D|_{Q=0}$. Consequently $C_p$ is reduced and nodal with exactly the other $k-1$ nodes. The description works in families keeping $p$ nodal.

The curve is a $(3,3)$ divisor on $\mathbf P^1\times\mathbf P^1$ with $\omega_C=\mathcal O_C(1,1)$. Every proper nonempty union of components of type $(a,b)$ meets its complement in
\[
                         3a+3b-2ab\ \ge 3.
\]
This proves connectedness and 3-edge-connectivity of the dual graph. The curve is stable of arithmetic genus four. Its canonical embedding is the given one, by restriction from $\mathbf P^3$.

**Independence of smoothings.** If $Z$ is the scheme of nodes on $C=C_p$, normalization $\nu$ gives
\[
 0\longrightarrow\mathcal O_Q(-1,-1)
 \longrightarrow\mathcal I_{Z/Q}(2,2)
 \longrightarrow\nu_*(\omega_{\widetilde C}\otimes\nu^*\mathcal O_C(1,1))
 \longrightarrow0 .
\]
Indeed the conductor times $\omega_C$ is $\nu_*\omega_{\widetilde C}$, directly from the opposite-residue description at a node. The outer $H^1$ groups vanish by the product formula and duality on each component. Hence quadrics on $\mathbf P^3$ evaluate independently on those $k-1$ directions, since all $(2,2)$ sections lift. Pulled back to $\mathbf P^4$ they vanish at $p$. Adding $x_0^2$ gives independence at all nodes, and multiplication by a linear form avoiding the nodes gives it for cubics. In particular $k\le10$.

On the smooth 34-dimensional space of projective equations choose a local equation representative. The Morse critical values at the nodes are independent parameters $t_i$ by this evaluation result. The discriminant locally is $\prod_i t_i=0$, reduced. The one-node locus is connected since it is the open one-node part of the incidence projective bundle over the marked point. All nodal cubics are GIT stable [CGHL, Theorem 1.1]. Thus a transverse projective slice has dimension $34-24=10$, and the same $t_i$ remain independent there since orbit directions kill all node values.

## 2. Periods and an extended frame

Mark the homology of a smooth fiber symplectically, using the principal polarization. The vanishing cycles are mutually orthogonal since their Milnor balls are disjoint. Take the $A$ half to contain their saturated span $I$, itself spanned by the first $r$ basis vectors after a basis choice. Write $m_i\in\mathbb Z^5$ for their columns. Each is primitive and nonzero. Indeed at the Segre cubic this is [EGFS, Proposition 9.3] on the integral realization of $R_{10}$. Each single-node smoothing type is transported along the connected one-node locus, and at a multiple node we may smooth all the others first.

Picard–Lefschetz gives the period expression
\[
 \Omega=\Psi+\sum_i\frac{\log t_i}{2\pi i}m_i m_i^t .
\]
Here $\Psi$ is holomorphic across all the coordinate divisors. For an elementary check, $\exp(2\pi i h^t\Omega h)$ for every integral $h$ is bounded, single-valued and extends. Its divisor is supported on the coordinate hyperplanes with multiplicities $(h^tm_i)^2$ by winding. After division it is a unit, so take local logs and polarize. The lower complementary block of $\operatorname{Im}\Psi$ is positive definite also on the boundary by the minimum principle applied to each real vector in that block.

For a linear form $\ell\in V^*$ put
\[
 R_F(\ell)=\operatorname{Res}_{X_F}\frac{\ell\,\omega}{F^2},\qquad
 \ell(L_F e_j)=\int_{A_j}R_F(\ell)
\]
where $\omega$ is the homogeneous projective volume numerator. On the smooth locus Griffiths residues identify $V^*$ with $F^2 H^3$, and $L_F:\mathbb C^5\to V$ is invertible by normalized periods. The $A$ periods are single-valued.

**Frame lemma.** $L$ extends holomorphically and invertibly, and $[L m_i]=p_i$ wherever node $i$ persists.

*Extension.* Along a single node every $A_j$ has zero intersection with the vanishing cycle. The obstruction to representing it outside the Milnor ball lies in relative middle homology of the Milnor fiber modulo its boundary. This group is $\mathbb Z$, evaluated by intersection with the vanishing sphere by Lefschetz duality. Thus use an exterior representative and a residue tube. The exterior family including its boundary is smooth across the central point. A compact tube at the center stays in the complement for nearby parameters and computes the transported periods by isotopy. Its integral is holomorphic. Hartogs extends the entries across the remaining codimension at least two.

*Node values.* In Morse coordinates the local integrand on an affine patch has denominator $(\sum y_j^2-t_i)^2$ and numerator $\phi(y,t)\,d^4y$ with $\phi(0,t)$ a unit times the value of $\ell$ at the critical point. Freeze the parameters of the numerator. The simple-pole integral over the sphere at level $\lambda$ is
\[
                c\lambda\bigl(\phi(0,t)+O(\lambda)\bigr),\qquad c\ne0.
\]
This follows by $y=\sqrt\lambda\,s$ on the real unit three-sphere, with odd moments zero and constant term a nonzero multiple of its volume. The residue tube for a double pole takes the derivative in $\lambda$ at $t_i$ by Cauchy's formula. This gives the node value, including a nonzero scalar, also when other nodes persist since the calculation is confined to its own ball.

*Invertibility.* At the Segre cubic the nodes span $\mathbf P^4$ (all balanced sign vectors span the sum-zero space by pair differences). Thus $L$ is invertible there and at nearby one-node points. On the one-node locus the rank criterion is intrinsic. Choose the vanishing cycle as $A_1$. A second adapted basis has the same first vector up to sign, and its remaining $A$ vectors modulo $A_1$ come from a symplectic basis change on $A_1^\perp/\mathbb Z A_1$. In normalized periods the transition is block triangular with diagonal blocks $\pm1$ and, up to transpose, $C'\Omega_{44}+D'$ for that change on the four-dimensional abelian quotient. Here $\Omega_{44}$ denotes the lower four-by-four block. Its limit lies in Siegel space, so this determinant is a unit. Rescaling the equation or changing the ambient frame also gives units. If $\det L$ vanished anywhere it would have a divisorial zero supported on the discriminant, hence vanish on an open part of the connected one-node locus. Analytic continuation contradicts the Segre test. This proves the lemma.

In particular the rays are distinct, and the $m_i m_i^t$ are linearly independent by §1. No linear general position of all the nodes is required.

## 3. The toroidal chart

We give a direct argument that the monodromy vectors form a simple unimodular system, so that the use of the toroidal chart on the original deformation space is independent of any blowups in a wonderful model. This also identifies each single-element contraction.

**Contraction lemma.** Modulo any one $v=m_i$, the remaining vectors in $v^\perp/\mathbb Zv$ are, up to a simultaneous symplectic identification and individual signs, the vanishing cycles of the other nodes on $C_{p_i}$.

Choose $v=e_1$. On the stratum $t_i=0$ with all other $t_j\ne0$, the lower four-by-four period block represents the genus-four Jacobian by the one-node theorem [CGHL, Theorem 6.4]. This uses just the rank-one limit, where the lower block is the period of the abelian quotient. Both that block and the curve periods lift holomorphically on the universal cover of this punctured stratum. They agree there after one constant integral symplectic transformation. Indeed the closed analytic equality sets for the countably many transformations cover the domain, so one has interior and analytic continuation applies.

After this identification the two monodromies around $t_j=0$ differ by an element fixing the entire common period image pointwise. This group is finite since it fixes one Siegel point and is discrete in its compact stabilizer. Each monodromy normalizes the group since it preserves the image setwise. Thus the two monodromies have a common equal positive power (their powers differ in a finite group, so two such differences coincide). Both are unipotent so their logarithms agree. On one side the logarithm is the transvection operator of the projected vector by the lower-block formula. On the other it is the transvection operator of the curve vanishing cycle. The local suspension calculation in §1 identifies the node parameters up to units so there is no extra multiplicity. Equality gives the claimed vectors up to sign.

For a simultaneous smoothing of a nodal curve the disjoint vanishing circles give a unimodular system. Indeed any independent subset leaves the surface connected after cutting, since a separation gives an oriented boundary relation among those circles. On the connected cut surface join the two copies of a point on each chosen circle by an interior arc. Gluing gives intersection-dual loops, hence saturation. Equivalently this is the coedge system of the dual graph, with relations the oriented boundaries of complementary components. Now in any nonempty independent subset of the original $m_i$ choose one $v$. The others project to an independent saturated subset by the lemma, so adjoining the primitive $v$ gives saturation upstairs. Simplicity was proved in §2.

Consequently the cone generated by these squares is itself a second Voronoi cone by the lattice dicing theorem [Melo–Viviani, §4.1]. The period formula of §2 therefore gives a lift on the original nodal base in the chart below, agreeing with the CGHL extension wherever compared by separatedness. All smoothing parameters vanishing takes us to the stratum of precisely this cone.

**Integral chart check.** The squares of a simple unimodular system extend to an integral basis of the symmetric matrices (off-diagonal entries counted once). Here is a proof. Contract a column $v=e_1$ and orient parallel quotient columns alike. A nonzero quotient column $b$ has at most two lifts $(a,b)$, and if two, their first entries differ by one. This follows by completing $b$ to a quotient basis and taking the determinant with both lifts. The doubled $b$'s are independent. Otherwise take a minimal circuit of length $s\ge3$ among them. Complete all but one to a quotient basis. The determinant on the lifted circuit and the added columns varies over a range of length $s$ when the lifts are switched independently, since the circuit coefficients are $\pm1$ by unimodularity. Each determinant is $0,\pm1$, a contradiction. Now project the squares to the lower block. The distinct quotient squares extend to a basis by induction on rank after simplification. Subtract chosen lifts from duplicates. Modulo $v v^t$ the differences in the first row are precisely the doubled $b$'s up to signs, a primitive independent set. This proves the assertion, starting with rank one.

Choose a complex complement $W$ to these $k$ squares in $\operatorname{Sym}_5$, using the integral completion in the toric block and all remaining block coordinates. Locally before the stabilizer quotient the chart is
\[
     \Omega=Z+\sum_i \frac{\log s_i}{2\pi i}m_i m_i^t,\qquad Z\in W .
\]
The remaining toric units have local logarithms. Decompose $\Psi=Z+\sum h_i m_i m_i^t$ to obtain the lifted period with $s_i=t_i\exp(2\pi i h_i)$. These are genuine boundary coordinates, including for dependent vanishing cycles.

## 4. One odd theta germ

On smooth cubic intermediate Jacobians Mumford's theta theorem gives a unique singularity, of multiplicity three. Translating it to zero singles out an odd characteristic $[a,b]$, invariant under local monodromy. Indeed after a symmetric choice the unique point is fixed by inversion, and the translating two-torsion section varies locally constantly in a marking. Under translation of the period by $mm^t$ the lower half changes modulo two by $(1+a^tm)m$, so $a^tm_i$ is odd by primitivity.

With standard theta coordinates $z$ the normalized theta is, up to a fixed scalar,
\[
 \widehat\theta(z;s,Z)=
 \sum_{w\in 2\mathbb Z^5+a}
 \exp\!\left(\pi i w^tZw/4+\pi i w^tz+\pi i w^tb/2\right)
 \prod_i s_i^{((w^tm_i)^2-1)/8}.
\]
This removes $\prod_i s_i^{1/8}$. All powers are nonnegative integers. The complementary imaginary block is positive definite. Since the sum of the squares is positive definite on the first $r$ coordinates, adding a sufficiently large common positive multiple makes the entire imaginary part uniformly positive on a small closed $Z$ neighborhood. Bounding each $|s_i|$ by a small fixed radius therefore gives a Gaussian majorant times a bounded-on-compacts exponential linear in $|w|$. This proves normal convergence including derivatives, and positivity on the punctured chart. For $s_i=0$ precisely $|w^tm_i|=1$ survives in that direction.

Let $G$ be the gradient at zero and $T$ the homogeneous cubic Taylor term. The period family satisfies $G=0$ by continuation. On $G=0$ each surviving boundary direction $m_i$ is singular for $T$ by the square-one identity. We must still exclude $T=0$ and identify the full tensor.

### 4.1 Fixing the frame on smooth fibers

We give the compatibility argument since abstract projective equivalence alone would leave a potentially degenerating coordinate change. In the Griffiths residue frame the conormal space of the smooth period map is the space of the five partial quadrics of $F$. Indeed for the Jacobian ring $R$ the residues in bidegrees $(2,1),(1,2)$ are $R_1,R_4$. Differentiating in a cubic direction $D$ gives multiplication by $-2D$ modulo the next filtration step. The perfect socle pairing in degree five identifies the dual differential up to scale with
\[
            \operatorname{Sym}^2 R_1\longrightarrow R_2.
\]
These are the classical Griffiths residue and pairing formulas. In normalized theta coordinates the residue covectors are $\ell\circ L$ by definition.

The heat equation applied to $G=0$ along the period family puts every partial quadric of $T$ in that conormal space. For general smooth $F$ this forces $T$ to be proportional to $F(Lz)$. To see it, in ambient coordinates write the gradient as $A\nabla F$. Integrability requires $A\,\operatorname{Hess} F$ symmetric for every input. The condition that only scalar $A$ work is open by matrix rank. At
\[
                 F=\sum x_j^3+\left(\sum x_j\right)^3
\]
the cubic is smooth since a nonzero critical vector would have $x_j=\pm i\sum x_j$ with nonzero sum, an impossibility. On the sum-zero hyperplane the Hessians are proportional to $\operatorname{diag}(x)$, forcing $A$ diagonal. The remaining all-ones term forces it scalar. The proportionality therefore holds everywhere on the smooth locus by continuation of the two-by-two coefficient minors.

### 4.2 The scalar survives

The frame lemma now gives $T=c F(Lz)$ along the entire family with $c$ holomorphic, by dividing by a coefficient nonzero at the point under consideration. On smooth fibers $c\ne0$ by triple multiplicity.

At any point with just one node use $m=e_1$ and first separate this one logarithm, absorbing all other locally regular terms. The remaining genus-four period is a Jacobian of a smooth genus-four curve by Collino–Murre [CGHL, Theorem 6.4]. The two surviving first Fourier indices give, up to a nonzero scalar,
\[
           e^{\pi i z_1}h(z')-e^{-\pi i z_1}h(-z'),
\]
where $h$ is a translate of its theta function, since the total characteristic is odd. Vanishing of the gradient gives $h(0)=0$ and $dh(0)=0$. Riemann singularity and Clifford give multiplicity at most two for an effective degree-three line bundle in genus four. Thus the quadratic term of $h$ is nonzero, and its product with $2\pi i z_1$ survives in $T$. The choice of adapted coordinates here needs only an integral change of $A$ basis and the dual change of $B$ basis. It reindexes the series, and changing the regular part or the local boundary unit rescales the leading normalization by a unit.

Hence $c$ cannot vanish on a divisor. Since a nonzero holomorphic function on a smooth base cannot have zeros supported in codimension at least two, $c$ is a unit everywhere. This is the step that transports the one-node calculation through every defect and every higher-node stratum.

## 5. The inverse and the five equations

At the central period, variation of $Z$ in the full symmetric space differentiates the normalized gradient by a nonzero constant times contraction with the cubic tensor, by the heat equation or termwise differentiation. With $T(z)=A(z,z,z)$, this derivative in direction $B$ is $(3/(2\pi i))\sum_{ij} B_{ij} A(e_i,e_j,-)$, counting the two off-diagonal entries separately. This map to five covectors is surjective. Its dual is the list of polar quadrics, independent since a cubic with a missing variable would be a cone with a vertex of multiplicity three. Every $m_i m_i^t$ is killed by singularity of the corresponding point. Thus even variation just in $W$ has rank five. The analytic gradient ideal defines a smooth ten-dimensional germ, transverse to every coordinate boundary intersection.

Use $L_0$ to identify the central projective spaces. Near the central cubic the action map from a neighborhood of the identity in $\operatorname{PGL}_5$ times a transverse slice to the space of projective cubic equations is a local isomorphism by finite stabilizer. Project the projective cubic jet to this slice by that inverse near the identity. The preceding formula with $L$ invertible gives a holomorphic **left inverse** on the period image of the slice, with the projectivity close to the chosen identification. The lifted period map therefore has injective differential. Both the slice and the gradient germ are smooth of dimension ten. The inverse function theorem identifies the germs and makes this a two-sided inverse. The formulas $s_i=t_i$ times units in §3 give the asserted multiplicities. In particular the tangent heat calculation and ordinary nonvanishing replace a separate shell Jacobian computation for each configuration.

## 6. Forget the marking

We give the separate argument for injectivity. There is no need to pick the distinguished characteristic intrinsically on an arbitrary semiabelic variety.

**Ray projection lemma.** On the normalization of the rank-one boundary divisor near a matroidal stratum, a point on the branch specified by $vv^t$ maps canonically to the coarse genus-four second Voronoi space. The map extends taking the abelian part on the rank-one open stratum.

*Proof.* In a marked stratum of cone $\sigma$ choose the ray $vv^t$ and set $v=e_1$. Replace the underlying symplectic lattice by $v^\perp/\mathbb Zv$ and the toric lattice by $I/\mathbb Zv$. On period matrices first on the open part of the rank-one boundary this retains the lower four-by-four block. On the center of the cusp translations it is the integral map $B\mapsto qBq^t$ with $q:I\to I/\mathbb Zv$. The image cone is generated by the squares of the remaining projected columns. They are unimodular after removing zeros and repetitions up to sign, since any independent collection lifts together with $v$ to part of a basis. Thus this is itself a second Voronoi cone by the lattice dicing theorem [Melo–Viviani, §4.1].

More explicitly, in the torus embedding for $\sigma$ a target monomial pulls back to the character obtained by composing its exponent functional with $B\mapsto qBq^t$. Nonnegativity on the image cone gives regularity on the source. The pullback pairs to zero with $vv^t$, so restricting to the ray divisor retains precisely the desired projection. The abelian block and extension rows simply retain the entries not indexed by 1 in adapted coordinates. The complementary imaginary block stays positive. To check independence of adapted lifts, on the dense rank-one stratum a symplectic change preserving the ray induces the integral symplectic change on $v^\perp/\mathbb Zv$ on the abelian quotient. The remaining parabolic translations belong to the discarded row or act by the target period equivalence. Thus the maps agree in the coarse target there and, by separatedness, throughout overlaps on that branch of the ray divisor. Changes between different cusp charts give the same result as well. Take common refinements of the overlaps on the normalized branch. Their rank-one open is dense, where the constructions are intrinsically the same abelian quotient, and the target is separated. This constructs the projection for a point **with its ray**, allowing the local branches of a self-intersecting boundary to be distinguished. It does not require a global choice of one of the rays on the unmarked stratum.

In the cubic family keep node $p$ and smooth all others. On this dense locus the projected point is $J(C_p)$ by the one-node theorem. Section 1 constructs a stable family of projection curves across the remaining parameters. Its Torelli map extends to the second Voronoi compactification. By the projection just proved and separatedness the two limits agree. In particular the projected point is exactly the compactified Torelli point of the central $C_p$.

By Caporaso–Viviani, stable-curve Torelli is injective at these curves since their dual graphs are 3-edge-connected. More explicitly one may pass from the second Voronoi space to the main component of stable semiabelic pairs by the normalization map, and apply their result there. So the projection recovers the abstract curve. The canonical embedding recovers its unique quadric up to scale and its cubic modulo $Q$ times a linear form, by the complete-intersection ideal. The ambiguities in $x_0Q+D$ amount precisely to scaling and shifting $x_0$ and a projective change in $x$. Thus the curve determines $(X,p)$ up to projectivity.

Finally, equality of coarse boundary points identifies their cones up to the toroidal group. Choose a ray of a common representative. By §§2–3 each ray on each side comes from exactly one node. Applying the preceding construction to this same ray gives isomorphic pointed cubics. No independence of the projected **curves** from the ray has been assumed. Smooth cubics are separated from nodal ones by torus rank and satisfy smooth Torelli. This proves claim 2.

## 7. Scope and sources

This proof is a synthesis of classical inputs and local arguments. It is a proof proposal for the card, without a priority or publication verdict. In particular the extension to a compactification, the projection from one node, the smooth theta theorem, and the Segre integral configuration are prior inputs. At the explicit $R_{10}$ and six-ray charts the arithmetic phases, stabilizer lifts, and equation-level normalizations in the existing packet carry extra information.

Targeted source checks on 2026-12-11, one full read (Voisin), all other sources partial.

- [Voisin, On the stable birational type of Fano threefolds](https://arxiv.org/abs/2611.14417v2), v2 full text. Cache `arXiv:2611.14417v2`, SHA-256 `43e288fa3693e6c75f95e260134a486b9682c3070b5e1677f4d7b186b01bfbe5`. Theorem 4.1(a) treats isogeny from a very general smooth cubic using the full variation.
- [Casalaina-Martin, Grushevsky, Hulek and Laza](https://arxiv.org/abs/1510.08891), CGHL, Theorem 0.1, Corollary 0.2, introduction on curve Torelli, Theorems 1.1 and 6.4. Cache `arXiv:1510.08891` v2, SHA-256 `d5b3c69094eee70d5486542952f394308e3aa4bdbc5762a85588ebae4b2d7753`.
- [Engel, de Gaay Fortman and Schreieder](https://arxiv.org/pdf/2507.15704v4), EGFS, integral realizations and Proposition 9.3. Cache `arXiv:2507.15704v4`, SHA-256 `0b22fe30fa822e27c5baaa1b6573ee2647fc453fc2cf412d3e512bc9b48eb478`.
- [Melo and Viviani](https://arxiv.org/pdf/1106.3291), §§4–4.1 on matroidal cones and second Voronoi, and [Caporaso and Viviani](https://arxiv.org/pdf/0904.4039), v4 introduction on normalization and Theorem 2.1.7, §5.1 on 3-edge-connectivity. Browser PDF excerpts, no local hash.
- [Beauville on Mumford's theorem](https://math.univ-cotedazur.fr/u/beauvill/pubs/cubique.pdf), §5 via the independent source check, cache `BEAUVILLE:LNM947-theta-singularities`, SHA-256 `4596f46edfdf9b69fd295581119faf814ad67a1e3d87592aa0146aaf225ea90a`. The residue, tube and Jacobian-ring conventions in §§2 and 4 use Griffiths' classical rational integral theory for smooth hypersurfaces. For the precise smooth multiplication map see also Voisin, arXiv:2611.14417v2, §4, equation (15) and the paragraph following it on p. 10, citing Carlson–Griffiths. The singular-frame statement is argued here.
- [Hassett and Tschinkel](https://arxiv.org/abs/0805.4162), §2 Corollary 5 via independent source check, cache `arXiv:0805.4162` v2, SHA-256 `89ca37f2a5908c3355fda20bda6e8e469d22ffcc5f93232de88a60a7f700f885`, gives pointed recovery in the six-node setting. [Allcock, Carlson and Toledo](https://arxiv.org/abs/math/0608287), Theorem 7.1 via independent source check, cache `arXiv:math/0608287` v1, SHA-256 `a2b455c771d3bf3d9e69cd85bb672e86b57fa2d60bb3815abd577b592f1afe21`, supplies the comparison with the ball quotient.

## Mystery ledger

After the marked inverse, the extra-juice and Tao-style questions were whether anything outside the two computed cones obstructs the argument and exactly how much marking can be forgotten.

1. **Settled in the proof.** The moving frame and the scalar cannot collapse on a higher stratum. Node evaluation plus the Segre test handle the frame. A genus-four theta double point handles the scalar. Both extend by divisorial reasoning.
2. **Settled in the proof.** The integral complement in the explicit ten-ray calculation is a general property of simple unimodular systems. Dependence of vanishing cycles does not identify node parameters.
3. **Settled for geometric points.** The ray contraction and 3-edge-connectivity argument recovers an unmarked cubic even with reducible projection curve.
4. **Resolved in the companion.** The unmarked embedding, stabilizers, branches and limiting characteristic are treated in `2026-12-11-c1439-unmarked-embedding.md` §§1–7. A complete literature comparison of the two precise assertions is a separate gate. No real, mixed-characteristic or non-nodal extension is inferred.
