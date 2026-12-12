# C1439 · The exact real period vector for skewness

11 December 2026 · Research proof supplementing `2026-12-11-c1439-skewness-period.md` (SP). Use its notation $B,S,M,Q,\eta,\omega,\beta$ and its period normalization. The lattice input and source boundaries are those of SP, and CS denotes `2026-12-11-c1439-conference-segre.md`. No new external work used. No priority claim.

**Result.** Let $e_6,e_{20}$ be the perpendicular basis of square 6 and 20 in $T(S)$. Under the intersection identification of the rational lattice and its dual, the projection of the real tube class to $T(S)_{\mathbf Q}$ is
\[
 \boxed{\operatorname{pr}_T\beta=\pm e_6/2.}
\]
In integral dual coordinates this means $(\pm3,0)$. In particular conjugation negates the short axis and fixes the long one. The density satisfies
\[
 d=\frac{\sqrt5}{8\pi}\left|\int_{e_6}\omega\right|.
\]
This removes the unknown integral index from SP. The differential scale in the CM comparison remains to be found.

## 1. Transport through the positive part of the pencil

Write $p_j=\sum u_i^j$ on $U=\{p_1=0\}$. In $\mathbf P^3=\mathbf P(U_\mathbf C)$ consider
\[
 X_t:\ p_2^2-tp_4=0,\quad 0<t<t_*=20/13 .
\]
The form is positive on real projective space throughout this interval by the nonnegative endpoint quartic $Q$. Every complex singular point for $t\ne0$ has at most three distinct coordinates, since the multiplier equation on $U$ is a cubic with no quadratic term. With two values the mean-zero relation gives a real point up to scaling. With three, their unweighted sum and their multiplicity-weighted sum vanish. These are independent real relations since five is not a multiple of three. Again the point is real up to scale. Thus the interval is smooth. At the endpoint the only singularities are the five real ordinary nodes by CS and SP.

Orient $M_0=\mathbf{RP}^3$ compatibly with the positive quartic. Intersect an integral four-chain bounding $M_0$ in $\mathbf P^3$ with $X_t$. The resulting class $b_t$ modulo the hyperplane class $H$ is independent of the chain, by $H_4(\mathbf P^3)=\mathbf Z$. The primitive projection
\[
 b_t^\circ=b_t-\tfrac14(b_t\cdot H)H
\]
is flat throughout the interval. For instance use ambient isotopy of the smooth hypersurfaces fixed near $M_0$ on compact subintervals.

## 2. The double quadric gives square minus one

Put $t=s^2$. In the total space of $\mathcal O_{\mathbf P^3}(2)$ use equations
\[
 p_2=s w,\qquad w^2=p_4.
\]
This is a proper family since the second equation is finite over projective space. For $s\ne0$ it projects isomorphically to $X_t$. At zero it is the double cover $\pi:X'_0\to R=\{p_2=0\}$ branched at $p_4=0$. The branch curve is smooth. Dependence of $dp_4$ on $dp_2$ on $U$ would again give at most three values, hence a real point by §1, impossible on $R$. Thus the new family is smooth near zero by the fiber Jacobian criterion.

Take the four-chain transverse to $R$ and its branch curve, also on faces, keeping the boundary fixed. Its intersection with $R$ represents a class $\gamma$ well defined modulo the hyperplane section of the quadric. It is a generator in that quotient. Indeed $\mathbf P^3\setminus R$ retracts onto $M_0$. Normalize $p_2=1$ up to overall sign and write $u=x+iy$ in orthonormal coordinates. Then $x\perp y$, $|x|^2=1+|y|^2$. Shrink $y$ to zero keeping $x/|x|$ fixed and adjusting its length. The Thom sequence as in SP identifies $H_2(R,\mathbf Z)/\mathbf Z(1,1)$ with $H_3(\mathbf P^3\setminus R,\mathbf Z)$, taking $\gamma$ up to sign to the fundamental generator. In ruling coordinates $\gamma=(a,b)$ has $a-b=\pm1$.

On the smooth replacement family, the special value of $b_t$ for this chain is the Poincaré-dual pullback $\pi^*\gamma$. Indeed take the inverse image of the chain under the family projection to $\mathbf P^3$. On the central fiber transversality follows from transversality to $R$ off the branch curve, and to the branch curve over it, where the image of the differential is its tangent line. The inverse images thus cobord the intersection cycles in a local smooth trivialization, with internal faces cancelling. This gives the entire double-cover pullback, with no extra multiplicity. The hyperplane specializes to $\pi^*(1,1)$. The primitive projection therefore has square
\[
 (b_t^\circ)^2=2\big((1/2,-1/2)^2\big)=-1
\]
using the hyperbolic ruling pairing on the quadric.

## 3. Each of the five real nodes gives a unit linking number

Near each limiting point the real analytic Morse lemma with parameter, complexified, puts the nearby equation in the form
\[
 z_1^2+z_2^2+z_3^2=-\epsilon,\qquad \epsilon>0,
\]
with the ambient real locus $\mathbf R^3$. The positive critical value tends to zero from above. A vanishing sphere $\delta_i$ bounds the imaginary three-ball $i\{y:|y|\le\sqrt\epsilon\}$. This ball meets $M_0$ transversely once at its center. By the boundary formula for oriented intersections, the bounding four-chain of $M_0$ therefore meets the sphere with number $\pm1$. This equals $b_t\cdot\delta_i$ by transverse intersection inside the hypersurface. The same holds for $b_t^\circ$, since $H\cdot\delta_i=0$. The spheres in distinct balls are disjoint and have square $-2$, also seen from the cotangent bundle model with the complex orientation. It follows that
\[
 \left(\operatorname{pr}_{\langle H,\delta_1,\ldots,\delta_5\rangle^\perp} b_t\right)^2
 =-1-\sum_{i=1}^5\frac{(\pm1)^2}{-2}=\frac32 .
\]

## 4. Comparison with the resolved real class

Work over $\mathbf Q$ for this step. The common exterior of the five node balls in a nearby smooth fiber and in the resolution $S$ identifies the orthogonal complement of the vanishing spheres with the orthogonal complement of the five exceptional curves $E_i$. Indeed each link is $\mathbf{RP}^3$, a rational homology sphere, so Mayer–Vietoris splits second homology as exterior plus five local lines. The local pieces retract onto spheres on each side. Disjoint supports give orthogonality and preserve the exterior intersection pairing. The hyperplane is represented away from all five balls, hence identified on both sides.

After also removing $H$, the orthogonal projections of $b_t$ and $\beta$ to this exterior agree up to the choice of tube sign. To check pairings, choose a chain bounding $M$ in $B$ as in SP. Blow it down. Its boundary represents $[M_0]$ with degree one and can be corrected to the chosen fundamental chain by a chain supported in $M_0$. The exterior of the central quartic is disjoint from $M_0$ and compact, so the deformation there is by an arbitrarily small isotopy away from $M_0$. Pairing an exterior two-cycle with the blown-down chain is unchanged by that isotopy. On the central exterior the pairing is exactly the pairing with the original chain upstairs. The correction on $M_0$ contributes nothing. Changing a four-chain can add a hyperplane, so the comparison used here is after removing $H$ on both sides. Thus
\[
 v=\operatorname{pr}_{\langle H,E_1,\ldots,E_5\rangle^\perp}\beta
 \quad\text{satisfies}\quad v^2=3/2 .
\]

The even coordinate permutations fix $v$, since they preserve the oriented real locus and the ambiguities in the chain are ambient. On $S$ the invariant second cohomology has dimension four. Indeed this $A_5$ acts through the even permutations of the six Segre coordinates by CS §3, faithfully by its action on the pentagons. CS §5 gives fixed-point numbers $8,6,4$ for orders $2,3,5$ respectively. Averaging gives $(24+15\cdot8+20\cdot6+24\cdot4)/60-2=4$. The four directions are $H,\sum E_i$ and $T(S)_{\mathbf Q}$, the latter fixed pointwise since the residue is invariant and the transcendental rank is two. Therefore $v=\operatorname{pr}_T\beta$.

Finally SP gives anti-invariance under conjugation and the two possible integral dual axes. The norm is either $n^2/6$ or $n^2/20$ for an integer $n$. The value $3/2$ forces $|n|=3$ on the first axis. This proves the assertion.

## Mystery ledger

The ej + tt check replaces the parity ambiguity by two local topological computations. The ruling difference at the double quadric has square $-1$ after primitive projection and pullback. The five independent node contributions give $-5/2$. The remaining rational vector is forced. No cycle index remains undetermined. An explicit comparison of the algebraic two-form with a normalized product of CM differentials is still needed for the numerical algebraic multiplier of the Gamma product.
