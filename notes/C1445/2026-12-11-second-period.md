# C1445 · The second six-sample period from affine monodromy

11 December 2026 · cubic-threefolds · private research. This resolves item 3 of the mystery ledger in 2026-12-11-integral-monodromy.md (Integral, `c3bcf64e5`). Use also 2026-12-11-full-distribution.md (Distribution) §§1, 4–5 and 2026-12-11-minimal-differential-order.md (Orders) §§2, 6–8.

## 1. The identity

Put $a=1/\sqrt2$, $b=4/\sqrt5$, $d=f(0)$ for the six-sample normal skewness density in the divisor-six convention. Let $U_a$ be the analytic solution equal to one at $a$ of
\[
 (Q U')'+J U=0,\qquad Q=t(t^2-a^2)(t^2-b^2),\quad J=(35t^3-40t)/9.
\]
Then
\[
 \boxed{\quad L:=\frac59\int_0^a U_a(t)\,dt=\sqrt{\frac56}\ d.\quad} \tag{1}
\]
The positive sign is forced by the real equation. The proof uses neither a numerical fit nor a choice between candidate CM surfaces. Inserting the evaluation in `skewness-k3` gives an absolute evaluation of this second integral.

More precisely the ordinary scalar density observation sends the integral rank-two radical of the **vector** system isomorphically onto the lattice
\[
 \mathcal L=2d\,\mathbf Z+(-d+2iL)\,\mathbf Z\subset\mathbf C .
\]
Its invisible complex line has no nonzero real vector for this real structure. The distinction matters when passing from the rank-four system to the rank-three scalar density.

## 2. Two primitives

Use common upper determinations. Let $F_j$ denote the **scalar** densities continued from each successive interval from right to left, with $F_0=F_5=0$. Set $V_j=F_j-F_{j-1}$ and take the row $Y=(V_1,V_2)$. The derivatives of these two functions form a basis of the derivative system by Integral §8 and Orders §§6–8. All five functions have finite limits at zero on the upper side since derivatives have at worst logarithms there.

Distribution §5 gives $F_1'=F_2'+(5i/9)U_a$ on $(0,a)$ by continuing the logarithm above $a$. The densities agree at $a$. Hence
\[
 F_1(0)=d-iL,\quad F_2(0)=F_3(0)=d,\quad F_4(0)=d+iL.
\]
The last identity uses $F_4(z)=\overline{F_1(-\bar z)}$ by evenness and reflection. At zero the analytic solution $U_a$ continued from $a$ grows at most logarithmically. On $(0,a)$ we have $Q>0$ and $J<0$. As long as $U_a$ stays positive going left from $a$, integrating $(Q U_a')'=-J U_a>0$ up to $a$ gives $U_a'<0$. Thus it stays positive and $L>0$.

Take the direction columns $w_j$ of the **chosen lifts** of Integral §8 (the third is twice a primitive vector):
\[
 w_1=(1,0)^t,\quad w_2=(0,1)^t,\quad
 w_3=(-2,-2)^t,\quad w_4=(3,2)^t,\quad w_5=(-2,-1)^t .
\]
The differences $V_j-Y w_j$ are constant since the derivative kills the radical. Evaluation at zero gives
\[
 V_j=Y w_j+r_j,\qquad (r_1,r_2,r_3,r_4,r_5)=(0,0,2d,-3d+2iL,d-2iL). \tag{2}
\]
In particular $r_3+r_4+r_5=0$. Here and below the rows act on the right by analytic continuation. Write $A,B,C,D,E$ for the five positive loops or their operators indexed in this order. For loop $j$,
\[
 Y\longmapsto YM_j+c_j,\qquad
 M_j=I+w_j l_j,\quad c_j=r_j l_j,\qquad
 l_j=\frac{30}{\binom6j}(-w_{j,2},w_{j,1}).
\]
Indeed (2) of Integral adds $V_j l_j$ to $Y$. The letter $P=ABCDE$ denotes the large positive loop. From a basepoint above the real line this traverses the small loops first at the leftmost point, then successively rightwards, with upper stems. A loop $g$ followed by $h$ has matrix $M_h M_g$ and translation $c_g+c_h M_g$, since the second path continues $YM_g+c_g$.

## 3. A path integral that detects the missing ratio

For two rows write $[x,y]=x_1y_2-x_2y_1$. On the universal cover $[Y,dY]$ is a closed holomorphic one-form. At a fixed ordinary basepoint with initial value $Y_0$ define
\[
 z_g=\int_g [Y,dY]-[c_g,Y_0 M_g].
\]
The integral uses the continued row along the path. Homotopy invariance and determinant one give
\[
 z_{hg}=z_h+z_g+[c_g,c_h M_g]. \tag{3}
\]
Indeed the part along $h$ changes by $[c_g,(Y_0 M_h+c_h-Y_0)M_g]$ relative to the original branch. The basepoint terms then cancel.

If $g$ runs along a stem, around a puncture and back, suppose $Y$ has common limit $k$ at the tip on the two determinations and the small-circle integral tends to zero. Then $k=kM_g+c_g$ and
\[
 z_g=[k,c_g]. \tag{4}
\]
The return integral cancels the outgoing one up to $-[c_g,(k-Y_0)M_g]$. At the finite punctures these conditions follow from $Y'=O(1+|\log(t-t_j)|)$ on bounded sectors. At infinity substitute $t^\rho$ in the derivative equation. The indicial polynomial is $\rho(\rho+4)+35/9$, with roots $-5/3,-7/3$. Hence the derivative decays as $O(|t|^{-5/3})$ in bounded sectors, the change around a large circle is $O(|t|^{-2/3})$ and (4) applies to $P$ as well. This uses the actual homotopy of the large loop, not a relation among its matrices alone.

For a finite tip $V_j$ vanishes, so $kw_j=-r_j$. Equation (4) gives
\[
 z_j=-\frac{30}{\binom6j}r_j^2 .
\]
For the large loop $M_P=\left(\begin{smallmatrix}2&-7\\1&-3\end{smallmatrix}\right)$ and by Integral §11, or direct multiplication,
\[
 c_P=(u,v)=(-d+2iL,2d-8iL).
\]
The fixed row is $k=c_P(I-M_P)^{-1}$. Consequently
\[
 z_P=\frac{7u^2+5uv+v^2}{3}=\frac{d^2-12L^2}{3}. \tag{5}
\]

Compute the same quantity by (3). Only the loops $E,D,C$ contribute, since $A,B$ have $c=z=0$. The successive translation increments in this order are
\[
 c_E=r_5(5,-10),\qquad c_D M_E=r_4(6,-14),\qquad c_C M_D M_E=r_3(6,-15).
\]
Their sum is $(u,v)$. The three pairwise determinants of the numerical rows in this order are $-10,-15,-6$. Therefore
\[
 \begin{aligned}
 z_P&=-5r_5^2-2r_4^2-\tfrac32r_3^2
      -10r_5r_4-15r_5r_3-6r_4r_3\\
 &=7d^2-12L^2 .
 \end{aligned} \tag{6}
\]
Comparing (5) and (6) gives $24L^2=20d^2$, proving (1).

## 4. Integral consequences

* **Settled.** The integral radical has basis lifting the two defect coordinates for $w_3,w_4$, by elimination of $v_5$ in Integral §8. Their periods are $2d,-3d+2iL$. Adding the first to the second gives the lattice in §1. Since these are real-linearly independent, the scalar kernel in the complexified radical contains no nonzero real vector. In the two extension coordinates of Integral §11 the periods are $u,v$ above, so the invisible line there is $u x+v y=0$.
* **Exact arithmetic.** The period ratio $\tau=-1/2+i\sqrt{5/6}$ in the displayed basis satisfies the primitive equation $12\tau^2+12\tau+13=0$, discriminant $-480$. The multiplier ring of $\mathbf Z+\mathbf Z\tau$ is $\mathbf Z+12\mathbf Z\tau$ by multiplication on the second generator. This is $\mathbf Z+2\sqrt{-30}\,\mathbf Z$. Thus this particular lattice has conductor two in $\mathbf Q(\sqrt{-30})$. The pairing computable from thimbles concerns the affine sign lattice. The multiplier ring is not by itself a determination of an integral transcendental lattice of a compact surface.
* **Checks and limits.** A separate targeted check of §§2–3 recovered both values of $z_P$, including the loop order and signs. The common finite part at the saddle fixes the primitive normalization. The upper sign, the order of loop composition and decay at infinity are essential. The two calculations of $z_P$ use the same analytic paths. This proof depends on the earlier connection and integral matrices and awaits integrated review and a literature audit. No computational input.

## 5. The tubes at infinity have index two on the transcendental lattice

Here is the geometric explanation of the conductor. For a regular value take the smooth projective threefold $\bar X$ given by the homogenized quadric and cubic on the centered hyperplane. Put $S=\bar X\setminus X$, the fixed smooth K3 surface
\[
 p_1=p_2=p_3=0\text{ in }\mathbf P^5,\qquad p_j=\sum x_i^j.
\]
Write $h$ for its hyperplane class, $h^2=6$, and $T(S)$ for its integral transcendental lattice. We use the earlier identification $T(S)=\operatorname{diag}(6,20)$ from `skewness-k3`. See notes/C1439/2026-12-11-c1439-conference-segre.md §§5–6 for the model and the parameter conversion, and editorial-evidence.md item 3 for the partial reading of Hashimoto arXiv:0904.0072v1 Prop. 3.1 and Thm 4.15. No comparison with the second elliptic surface is assumed.

The integral exact sequence of the pair $(\bar X,X)$ and the complex normal orientation give
\[
 H_4(\bar X)\longrightarrow H_2(S)\xrightarrow{\rm tube}H_3(X)
 \longrightarrow H_3(\bar X)\longrightarrow H_1(S)=0.
\]
The tube takes the oriented normal circle over a cycle. By integral weak Lefschetz and duality $H_4(\bar X)$ is generated by the hyperplane section, mapping to $h$. Identify degree-two homology and cohomology of the surface by duality. Thus the tube is injective on $H_2(S)/\mathbf Z h$. Its image is in the radical since intersections factor through compact homology. In fact this is the entire affine radical, since the compact middle pairing is nondegenerate and $H_3(\bar X)$ is torsion-free (weak Lefschetz gives $H_2(\bar X)=\mathbf Z$, then use universal coefficients and duality).

The action on $T(S)$ is by sign. Indeed the holomorphic residue transforms by sign and its conjugate completes this rank-two plane. These classes inject into the sign radical $R$ of Integral §8. Already both sides have rank two, so their rational spans agree. In particular a lift in $H_2(S)$ of any element of $R$ is of the form $x+qh$ with $x\in T(S)_{\mathbf Q}$ and $q\in\mathbf Q$. Adding its image under an odd permutation shows $2qh$ integral. The class $h$ is primitive since its square is squarefree. Thus $2q$ is integral. When $q$ is integral, $x$ is in $T(S)$ by primitivity. This gives an injection
\[
 R/\operatorname{tube}T(S)\ \hookrightarrow\ \tfrac12\mathbf Z/\mathbf Z.
\]

The scalar period on a tube is a fixed nonzero multiple of the holomorphic K3 period. Indeed up to the real sphere normalization the scalar form is the affine double residue of ambient volume divided by the quadric and cubic equations. In the centered projective space with six homogeneous coordinates including $w$, the projective volume numerator has degree six, the two equations total degree five. Dividing also by $w$ gives exactly the affine form on $w=1$ with a simple pole on $S$. Taking the normal circle integral gives $2\pi i$ times the residue period. Its scale is common to every class.

In an orthogonal basis of squares 6 and 20 the two periods are $z,\pm i\sqrt{10/3}\,z$ by isotropy of the holomorphic two-form in the inverse Gram matrix. This lattice has multiplier ring $\mathbf Z+\sqrt{-30}\,\mathbf Z$ by the same two-generator calculation as in §4. It cannot be the lattice of §4. Thus the index is **exactly two**. In fact
\[
 \boxed{\operatorname{per}(\operatorname{tube}T(S))=2d\,\mathbf Z+4iL\,\mathbf Z
 \ \subset\ \mathcal L.}
\]
Indeed the covolume is twice $4dL$, so $|z|=2d$ by (1). The only vectors of that length in $\mathcal L$ are $\pm2d$ since a vector with odd coefficient on the second generator has squared length at least $d^2+4L^2>4d^2$, and a nonzero even coefficient gives length at least $4L$. The other period is now forced. The extra class is represented modulo the hyperplane and transcendental lattices by half the sum of the hyperplane and both orthogonal generators. Its square for this choice of signs is $(6+6+20)/4=8$, as required for a K3 lattice.

## 6. Mystery ledger · ej + tt

1. **Settled.** The path integral gives the second constant from the first and determines the scalar observation on the integral radical. Its kernel has no real points except zero. The two-dimensional real period image is discrete.
2. **Settled using the imported K3 lattice.** The conductor doubling is exactly the index between tubes of integral transcendental classes and integral sign classes. The period of the norm-six generator has magnitude $2d$ in the density normalization. No assumption of primitivity of a previously constructed chain is needed.
3. **Open.** Compare the result with the integral cycles on the surface of 2026-12-11-elliptic-slope.md. The unresolved question is an explicit correspondence and its effect on lattices and differentials. A single pair of proportional periods does not provide such a correspondence. Cold review and a scoped literature audit remain pending.
