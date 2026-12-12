# C1458 · Arithmeticity of the fixed-mass sunset group off the collision locus

12 December 2026 · Private research. Use C1456 `2026-12-12-sunset-group.md` and `2026-12-12-sunset-factorial.md`, and C1457 `2026-12-12-sphere-lattice.md` at ab3424a58. The precise arithmeticity and local monodromy inputs are in the two source notes of C1458. We vary momentum squared only. The mass loops below are a device for producing conjugates inside that one-variable monodromy group.

## 1. The scope

Fix $n\ge3$ positive masses with distinct values $a_j$ of multiplicities $n_j$, $1\le j\le l$. Put
\[
             \lambda_k=\sum_j(n_j-2k_j)a_j,\qquad 0\le k_j\le n_j.
\]
Call the masses **separated** if these numbers are pairwise distinct as $k$ varies. Equivalently, there is no nonzero relation $\sum b_j a_j=0$ with integral $|b_j|\le n_j$. This allows the forced zero when all multiplicities are even. It is an open dense condition at each fixed multiplicity pattern. For distinct masses this is exactly distinctness of the ordinary subset sums.

Write $\Lambda_T$ for the saturated integral period lattice of C1456, $\Gamma$ for the image of the fundamental group of the smooth momentum line there. In particular the pairing on this lattice is the actual integral middle intersection form, denoted $(\, ,\, )$. We mean finite index in its integral isometry group, independent of passage to any commensurable invariant lattice. Let $d$ be the period rank.

**Theorem.** For separated masses, $\Gamma$ has finite index in the integral isometry group in each of these cases.

1. Odd $n$ with at least two distinct mass values.
2. Even $n$ with at least three mass values that each occur exactly once.

In particular this holds for generic distinct masses at every loop count, with the two-edge case immediate from the square root. At three edges separation and the restriction on equal masses can be dropped by the elliptic argument below. No uniform bound on the index is claimed. For arbitrary positive masses C1456 already gives Zariski density, which by itself does not imply this theorem.

## 2. Obtaining the conjugates in one variable

At a base value $s_0>(\sum m_i)^2$ the positive sphere $\delta$ is the vanishing cycle at the unique largest threshold. It lies in $\Lambda_T$ with unit pairing against the crossing torus. Let $V_j$ be the mass-coordinate actions of C1457, based at $q_i=m_i^2/s_0$ and preserving the equalities in the pattern. For $a\in\mathbb Z^l$ put $\delta_a=V^a\delta$, and let $\bar a$ repeat each entry $n_j$ times. From that note,
\[
       (\delta_a,\delta_b)=\sigma\chi(\bar b-\bar a),\quad
       \sigma=(-1)^{(n-2)(n-1)/2},\qquad
       \chi(x)=\prod(x_i+1)-2\prod x_i+\prod(x_i-1).              \tag{1}
\]

**Lemma.** For separated masses the group $\Gamma$ contains the elementary Picard–Lefschetz transformations about every $\delta_a$.

**Proof.** Allow the $l$ distinct squared mass values to vary in a complex domain with coordinates $y_j\ne0$ and $\sum n_j\sqrt{|y_j|}<\sqrt{s_0}$. Remove the locus of signed-sum coincidences. This is a finite union of proper complex hypersurfaces, as can be seen on the finite cover choosing square roots. Changing signs just permutes the signed sums. The separated real point is a base point in the complement. All coordinate loop classes in the original domain have representatives in the complement by small perturbation transverse to the excluded strata, whose real codimension is at least two. At fixed $s_0$ these have exactly the actions $V_j$ from the unpunctured mass domain of C1457, by smoothness there.

Over this complement take the family of complex $s$-planes punctured at zero and at all distinct nonzero squared signed sums. There are $1+(\prod_j(n_j+1)-\epsilon)/2$ punctures, where $\epsilon$ is one when all multiplicities are even and zero otherwise. Indeed signed sums of equal square are precisely the complementary pairs and a balanced occupation must be its own complement. This is a locally trivial topological bundle since the finite set of punctures moves without collisions. There is the section $s=s_0$. The image of its fibre fundamental group is normal in the fundamental group of the total space by the homotopy exact sequence. The resolved projective family with its full cohomology is smooth over that total space by the relative boundary charts and torus critical calculation of C1455. To identify the presentations explicitly, replacing $y_i$ by $q_i=y_i/s$ in the charts replaces $A$ by $A/s$. The new equation at unit momentum is the old equation divided by $s$, the blowup ideals are unchanged and the new residue is $s\eta_s$. The second round of C1456 is relatively trivial there and inversion in the real-cut formula is a fixed torus substitution. The mass and momentum loops therefore act in one integral representation. Restricting to the invariant summand at the base is legitimate since the section loops preserve it by C1457 and the fibre loops preserve it by construction. Conjugating a fibre transformation by a section loop still yields a fibre transformation. This does not require the section loop itself to belong to the fibre group.

The middle dimension is $h=n-2$. At the largest threshold the family has one transverse ordinary double point by C1456. The integral Picard–Lefschetz formula, Deligne SGA 7 II, Exposé XIV §3.2, gives the transvection of coefficient $\pm1$ in odd middle dimension, and the reflection in the vanishing vector in even middle dimension. The unit intersection excludes both vanishing and divisibility of this vector. Apply the conjugation just proved to get the lemma. ∎

## 3. The symplectic case

Take $n$ odd and $l\ge2$. Select $a$ with entries from $\{1,-1\}$ using both signs. Both outside products in (1) vanish and the middle product has absolute value one before multiplication by $-2$. Hence the pair
\[
                   u=\delta,\qquad v=\delta_a
\]
has $|(u,v)|=2$. Replace signs freely. The two transvections restricted to their plane $P$ generate the group of the two elementary matrices with off-diagonal entry $2$, allowing inverses. This has finite index in $\operatorname{SL}_2(\mathbb Z)$ in the basis $u,v$. Indeed the principal congruence subgroup modulo two is generated by these and $-I$. To reduce its first column, replace the larger entry in absolute value by its remainder modulo twice the smaller. Equality of absolute values is impossible since the entries have different parity, so this terminates at $(\pm1,0)$ and an even upper entry remains.

For $n=3$ the plane is the whole period system and the lattice $\mathbb Zu+\mathbb Zv$ is commensurable with $\Lambda_T$, proving the separated claim. For $n\ge5$, choose $w=\delta_{k\mathbf 1}$ outside $P$ with $(u,w)\ne0$. Such choices exist at arbitrarily large positive integers $k$. The value of the pairing is a polynomial with nonzero leading coefficient by (1), and the span of $(\prod V_j)^k\delta$ on every tail has dimension $n-1$ by the nonzero top power and nilpotence in C1456. Let $W=P+\mathbb Q w$. It is three-dimensional with one-dimensional radical. Write
\[
                     w=w_0+r,\qquad w_0\in P,\quad 0\ne r\in P^\perp .
\]
Then $w_0\ne0$ and is integral in the basis $u,v$ because the values of $\chi$ are even on integer tuples. The three transvections are in $\Gamma$ by §2. In the image on $W/\mathbb Qr=P$ the third is an integral transvection, so its fourth power agrees with a word in the first two. Indeed its square lies in $\Gamma(2)$ by reduction modulo two, and squaring again removes any $-I$ factor. On $W$ that word preserves $P$ and fixes $r$, whereas the chosen power adds a nonzero radical component to some $x\in P$ with $(x,w_0)\ne0$. The inverse word after this fourth power acts on $x\in P$ by $x\mapsto x+4\varepsilon(x,w_0)r$ with $\varepsilon=\pm1$ and fixes $r$. This gives a nonidentity element in the unipotent radical of the restricted group of isometries fixing $r$.

The three directions are independent, each is an image generator of its integral variation on $\Lambda_T$ by the transported unit pairing, and at least one pair is nonorthogonal. C1456 gives symplectic Zariski density. Thus Singh–Venkataramana, Theorem 1.2, applies to this restricted three-vector certificate and yields arithmeticity.

For completeness at $n=3$ and any positive masses the quartic model in C1455 `2026-12-12-three-step-frontier.md` has cross ratio $\lambda$ nonconstant since it tends to zero at infinity and to one at the largest threshold. After a finite cover choosing the square root and the scalar prefactor the period local system is pulled back from the Legendre elliptic family. Indeed the pulled-back rank-two equation is the minimal scalar equation there before base change, as proved in that note, and the equivalence of solution spaces persists after pullback. A nonconstant map of algebraic curves induces a finite-index image on fundamental groups after deleting the finitely many exceptional fibres, by the finite covering argument. The Legendre monodromy is of finite index by its two elementary transvections of parameter two. To see the integral comparison directly, the cross-ratio substitution identifies the double covers over an additional finite extension if needed. Alternatively, the period representations over $\mathbb Q$ are isomorphic since the intertwining equations are rational and have an invertible complex solution. A rational point avoiding the determinant hypersurface exists in the rational solution space. Thus the lattices are commensurable. The pulled-back subgroup already has finite index, hence so does the original one by containment. Filling any additional punctures induces a surjection on fundamental groups. This also follows from the elliptic argument compared in C1456's monodromy audit.

## 4. Arithmeticity in a quadratic subspace

For even $n$ rescale the form to $B=\sigma(\, ,\, )$, so every vector in (1) has square two. We give details of the rational subspace argument since an infinite reflection subgroup, even one containing a unipotent, need not be arithmetic.

For a nondegenerate rational quadratic subspace $W$ write $L_W=\Lambda_T\cap W$. All actions on $W$ used below extend by the identity on $W^\perp$. If $0\ne r\in W$ is isotropic, the unipotent radical of its line stabilizer in $\operatorname{SO}(W)$ consists of the maps
\[
 E_r(x)y=y-B(y,r)x+
       \left(B(y,x)-\tfrac12 B(x,x)B(y,r)\right)r,
 \qquad x\in (r^\perp\cap W)/\mathbb Qr.                         \tag{2}
\]
The parameter adds under composition and is unchanged by adding multiples of $r$, as follows by substitution. In a Witt basis starting with $r$, these are exactly the upper triangular isometries acting trivially on the three successive graded pieces of the line flag. Rational parameters spanning this quotient give a finite-index subgroup of the integral radical if the corresponding maps preserve $L_W$. Indeed parameter recovery from (2) is linear after projection of the image of a fixed rational dual vector modulo the line and that dual. Hence integral elements have bounded denominators, and multiples of an integral spanning set preserve the lattice by clearing the quadratic denominators.

We use the opposite-radicals theorem as recorded in `2026-12-12-orthogonal-sources.md` (Venkataramana, Theorem 1, arXiv:2201.00306v1). If $\dim W\ge5$ and $W$ contains a rational isotropic plane, $\operatorname{SO}(W)$ is absolutely almost simple, with real rank at least two. Integral subgroups containing finite-index subgroups in the radicals at two nonorthogonal rational isotropic lines have finite index in $\operatorname{SO}(L_W)$. Such stabilizers are opposite, by a Witt splitting of the two lines. At each stage apply this to determinant-one restrictions of elements acting trivially on the perpendicular complement, in the lattice obtained by intersection with $\Lambda_T$. No separate density argument for this restricted subgroup is needed. A common principal level in the two radicals suffices and exists by the linear recovery of parameters in (2), as in §1 of the cited source note. The integral points on the direct sum lattice and those on $\Lambda_T$ are commensurable, because the orthogonal splitting is rational.

**Enlargement lemma.** Suppose a Zariski-dense $\Gamma\subset\operatorname O(\Lambda_T)$ contains a reflection of square two and contains a finite-index subgroup of $\operatorname{SO}(L_W)$ acting trivially on $W^\perp$ for such a $W$. Then $\Gamma$ has finite index.

If $W$ is proper, choose a conjugate reflection in a vector $z$ with nonisotropic projections to both $W$ and $W^\perp$. The two conditions are nonempty open simultaneously on the quadric of square two over $\mathbb C$ and the orbit of the given vector is dense there by orthogonal density. The resulting $z$ is rational. The space $W'=W+\mathbb Q z$ is nondegenerate of dimension one higher. Choose a rational isotropic line $\mathbb Q r$ in $W$ orthogonal to $z$ by intersecting a rational isotropic plane with $z^\perp$. The old arithmetic subgroup supplies parameters spanning $(W\cap r^\perp)/\mathbb Qr$ in (2). Conjugating them by $R_z:y\mapsto y-B(y,z)z$ supplies the reflected parameters. Since $B(\cdot,z)$ is nonzero on $W$, its restriction to $W\cap r^\perp$ could vanish only if the projection of $z$ to $W$ were proportional to $r$. The nonisotropic projection excludes the exception. Thus together the parameters span the full quotient in $W'$. All these maps act trivially on $(W')^\perp$.

There is an old arithmetic element moving $r$ to a line not orthogonal to it. Indeed choose a rational isotropic dual $r'$ in $W$ and a nonisotropic $x$ in the perpendicular to their plane. A nonzero integer multiple of the parameter $x$ gives an element $E_{r'}(k x)$ of the old finite-index subgroup by clearing denominators and taking powers. Its image of $r$ pairs nontrivially with $r$ by (2). Conjugation now supplies the opposite radical in $W'$. The stated theorem gives arithmeticity on $W'$, again with trivial action on its perpendicular. Iterate until reaching the whole space. Finite index in the full orthogonal group follows since determinant has at most two values. ∎

## 5. Five actual vanishing spheres

Use only three singleton slots in the winding vector and set all others to zero. There is at least one unused slot since $n\ge4$. On these three coordinates (1) reduces exactly to
\[
       B(\delta_x,\delta_y)=2(1+Q(y-x)),\qquad
       Q(t)=t_1t_2+t_1t_3+t_2t_3 .
\]
Take
\[
 v=\delta_0,\quad v'=\delta_{e_1},\quad z=\delta_{e_2},\quad
 w_\pm=\delta_{\pm2(e_2-e_3)},\qquad r=v'-v .
\]
We use the span $W$ of these five vectors. The vector $r$ is isotropic and orthogonal to $v,w_+,w_-$, but $B(r,z)=-2$. The Gram matrix on $v,w_+,w_-$ is
\[
                  \begin{pmatrix}
                    2&-6&-6\\-6&2&-30\\-6&-30&2
                  \end{pmatrix}.
\]
It is nonsingular, as $w_+-w_-$ has square $64$ and the complementary pair $v,w_++w_-$ has determinant $2(-56)-144=-256$. Consequently $W$ is nondegenerate of dimension five. The vector $w_++w_--2v$ has square $-56+48+8=0$ and is orthogonal to $r$. It is independent of $r$ by the same Gram calculation. Thus $W$ contains a rational isotropic plane.

The reflections in the five vectors belong to $\Gamma$ by §2. The product $R_{v'}R_v=E_r(v)$ follows from (2). Conjugating by $R_{w_\pm}$ gives $E_r(v+6w_\pm)$, as those reflections fix $r$. These parameters span $r^\perp\cap W$ modulo the line by nonsingularity of the displayed matrix. Therefore the group contains a finite-index subgroup of the integral radical. The reflection $R_z$ sends $r$ to a line not orthogonal to $r$ since $B(r,R_zr)=-B(r,z)^2\ne0$, so gives an opposite radical. All the elements used here act trivially on $W^\perp$. The opposite-radicals theorem supplies the required arithmetic subgroup on $W$. Apply the enlargement lemma, with Zariski density from C1456, to finish.

The choice of coefficient two in $w_\pm$ matters for this proof. With one instead of two, $B(v,w_\pm)=0$ and the indicated conjugations add no parameter. Using the entire span of all translates in three slots without extracting a nondegenerate subspace could introduce a radical.

## 6. Boundary of the result

The local calculations of C1456 and the orbit lattice of C1457 hold with collisions. In §2 the fibration by punctured momentum planes can fail when the original masses are on the collision locus. Even for noncolliding patterns the symplectic argument uses two groups and the orthogonal argument here uses three singletons. No inference of thinness follows from a missing hypothesis. We have not computed an index, a congruence level or reduction images for the arithmetic groups.

## 7. A more precise condition permitting collisions

The full separation condition in §1 is convenient but excessive. A grouping of the $l$ mass values will be called compatible here if, whenever $\sum b_j a_j=0$ with $|b_j|\le n_j$ integral, the sum over **each** part also vanishes. We permit a part consisting of just one mass value. This is a condition on finitely many linear relations at the given point.

**Extension.** For odd $n$ it suffices that a compatible grouping have at least two nonempty parts. For even $n$ it suffices that at least three values, each of multiplicity one, have coefficient zero in every such relation. In the even case make those three separate parts and put all others together.

Indeed vary the squared masses in each part by a single common factor $z_I\in\mathbb C^\times$. At the base point $z_I=1$ all original signed-sum equalities persist in a local choice of square roots, by compatibility. Removing the loci of any additional equality leaves locally constant puncture count. More explicitly, for each signed occupation take the vector of its partial signed sums, one entry per part. At the base two such vectors give the same total exactly when they coincide, by the bounded relation condition on half the difference. Equality of squares amounts to identifying a vector and its opposite. A zero total requires the zero vector. The finite set of vectors is invariant under flipping the sign of any part. Thus discarding the loci where distinct vectors give coincident totals for the coefficients $\sqrt{z_I}$ is well defined downstairs. These are proper complex hypersurfaces on the finite root cover and miss the base point. Restrict throughout to $\sum_j n_j a_j\sqrt{|z_{I(j)}|}<\sqrt{s_0}$. Perturbing loops as in §2 still produces representatives of the coordinate windings in this domain. Their mass actions are the products of $V_j$ over a part. The same normality argument gives all conjugates with winding constant inside each part.

The odd proof only uses a mixed choice of signs, now assigned to whole parts, and simultaneous diagonal winding. The even proof uses independent motion in just the three indicated slots. Thus both arguments go through unchanged. For instance $(1,2,3,10,20)$ and $(1,2,3,10,20,40)$ both contain $1+2=3$, but each entry after the first three is larger than the sum of all its predecessors, hence absent in every relation with coefficients in $\{-1,0,1\}$. These examples meet the relaxed hypotheses in their respective parities.

Even when the hypothesis fails the diagonal winding remains available, and the algebraic density theorem is unconditional. The obstruction here is to this particular construction of an arithmetic subgroup.
