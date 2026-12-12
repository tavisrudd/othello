# C1445 · The slope is an elliptic period and its integral is a second K3 period

11 December 2026 · cubic-threefolds · research continuation of `2026-12-11-full-distribution.md`, §5.1

## 1. A real oval with fixed normalization

Use $a=1/\sqrt 2,\ b=4/\sqrt5$, $z=10t^2$, and the polynomials
\[
 P=z(z-5)(z-32),\quad N=z^3(z-5)^2(z-32)^5,\quad
 F=5z^3+40z^2-640z+2304,\quad
 G=(10z^2-200z+480)F-3PF'.
\]
Here $G$ is a polynomial, and the statistic is $T$. Recall $G^2=100F^3+25N$.
Over $0<t<b$, $t\ne a$, use the elliptic curve
\[
 E_t:\quad y^2=-x^3+3F x-G/5.
\]
Let $\gamma_t$ be the compact affine real oval oriented so that $dx/y$ is positive. Then the six-sample density satisfies
\[
 \boxed{-f'(t)=\frac5{2\pi}\oint_{\gamma_t}\frac{dx}{y}.} \tag{1}
\]
In particular this identifies the derivative as an actual elliptic period and specifies the real cycle. At a smooth fiber the differential extends through every branch point.

**Proof.** Put $s=G/(10F^{3/2})=1-2v$. By §5.1 we have $-1<s<1$. Substituting $x=\sqrt F\,u$ gives
\[
 \frac12\oint_{\gamma_t}\frac{dx}{y}
 =F^{-1/4}I(s),\qquad
 I(s)=\int_{u_2}^{u_3}\frac{du}{\sqrt{-Q}},\quad Q=u^3-3u+2s,
\]
where $u_1<u_2<u_3$ are the roots of $Q$. Then
\[
 (1-s^2) I''-2s I'-5I/36=0 .
\]
To verify, differentiate using a closed contour around $u_2,u_3$ in a small parameter disk, equivalent up to a constant to the indicated half-period. With $Q^{-1/2}$ in place of $(-Q)^{-1/2}$ the resulting integrand is
\[
 d_u\left[\frac{(5/18)u^4-(7/6)u^2+(2s/9)u+2/3}{Q^{3/2}}\right].
\]
Indeed the numerator over $Q^{5/2}$ is $3(1-s^2)+2sQ-5Q^2/36$. The contour encloses two simple roots, so the square root returns to the same branch and the contour period of the exact differential is zero. As $s\uparrow1$, $u_1\to-2,\ u_2,u_3\to1$ and $I\to\pi/\sqrt3$ by mapping the shrinking interval affinely to $[0,1]$ and using the arcsine integral. The bounded solution is unique since the indicial root zero is repeated and reduction of order gives the logarithmic solution. Thus
\[
 I(s)=\frac\pi{\sqrt3}\ {}_2F_1(1/6,5/6;1;(1-s)/2).
\]
Substitution in the single real formula proves (1). The same oval is used on both sides of the saddle.

## 2. The surface and the integral cycle

First view the equation over the $z$-line. Negating $x$ puts it in monic Weierstrass form. The discriminant is $-432N$, and $c_4=144F$. There are multiplicative fibers $I_3,I_2,I_5$ at $0,5,32$. At infinity the local orders of the two short coefficients and discriminant are $(1,1,2)$ in the degree-one Weierstrass model, giving type II. This is a rational elliptic surface. Under $z=10t^2$ the minimal smooth elliptic surface $S'$ has fibers
\[
 I_6\ (0),\qquad I_2\ (\pm a),\qquad I_5\ (\pm b),\qquad
 IV\ (\infty).
\]
At infinity the orders are now $(2,2,4)$. The fundamental line bundle on the base is $\mathcal O(2)$, so the canonical bundle is trivial and $h^1(\mathcal O)=0$ by the elliptic fibration with section. Thus $S'$ is a K3. The form
$\Omega'=dt\wedge dx/y$ is holomorphic, as follows from Weierstrass adjunction, the degree-two change of frame at infinity and crepant resolution of the rational double points.

Take the closure of the compact ovals over $0<t<b,\ t\ne a$ and orient by $\Omega'$. It determines an integral two-cycle after capping on the resolution. Here are details of the capping. In the singular Weierstrass model the oval shrinks to a single node at each endpoint, since $s=1$ there. At $a$ the two smaller roots coincide. Away from that node the two sides limit to the same smooth real sheet with consistent orientation. This follows also from the inequality selecting the interval between the two larger roots, which is locally automatic at every smooth point of the limiting oval on the real surface. In particular the largest simple root is an ordinary turning point and creates no boundary. The family is bounded in the affine chart.

On the resolution the closure of its lift is compact semialgebraic. Triangulating compatibly with the exceptional sets gives an integral relative two-cycle with boundary supported on the exceptional curves over those three nodes. Each such set is a chain of complex projective lines resolving a singularity of type $A_{m-1}$ for $I_m$. Its integral first homology is zero. Cap the boundary with integral chains in the complex exceptional curves to form $\Gamma$. They contribute zero to the integral of a holomorphic two-form. The logarithm at the saddle is integrable. Consequently
\[
 \boxed{\int_\Gamma\Omega'=\int_0^b\oint_{\gamma_t}\frac{dx}{y}\,dt
             =\frac{2\pi}5 d
             =\frac{i\sqrt5}{10}\int_\beta\omega.} \tag{2}
\]
For the last equality use the absolute period normalization of `skewness-k3`, real.tex, `eq:absolute-real-period`. The equality compares these two specific real integrals. It does not construct an algebraic correspondence or assert primitivity of $\Gamma$.

## 3. Rank and discriminant

We use the Kodaira table, trivial lattice, height discriminant and base change formulas in [Schütt and Shioda, Elliptic Surfaces](https://arxiv.org/pdf/0907.0298), Table 1, §§8.4, 11.10 (22) and Proposition 11.14.

On the rational surface the trivial lattice has rank $2+2+1+4=9$ and absolute determinant $3\cdot2\cdot5=30$. There is no torsion, since the square of its order would divide this squarefree determinant by saturation. The rational elliptic surface has unimodular Néron–Severi lattice of rank ten. Hence a generator of its rank-one Mordell–Weil group has height $1/30$. Pull it back to obtain a section of height $1/15$.

On $S'$ the trivial lattice is
\[
 L=U\oplus A_5(-1)\oplus A_1(-1)^2\oplus A_4(-1)^2\oplus A_2(-1),
\]
using positive root lattices before negation. Its rank is 19 and its absolute determinant is $6\cdot4\cdot25\cdot3=1800$. The section supplies rank 20, maximal for a complex K3. Adjoining its class to $L$ gives absolute determinant $1800/15=120$ by orthogonal projection. The only possible larger lattice has index two, which would force the even positive binary transcendental lattice to have determinant 30. Such determinants are zero or three modulo four. Thus the displayed generators already give the full algebraic lattice and $\det T(S')=120$.

## 4. Which binary lattice?

The answer is
\[
 \boxed{T(S')=\operatorname{diag}(2,60).}
\]
Here is a local calculation to distinguish the four candidates. For each of $p=3,5$, work over $\mathbf Z_p$. The section class orthogonally projected away from $L$ has square $-1/15$. Its multiple by 15 lies in the algebraic lattice locally, since the $p$-primary discriminant group of $L$ is killed by $p$. Thus locally the algebraic lattice contains
$L\oplus\langle-15\rangle$ with index $p$. The index also follows immediately by the determinants.

On the three-dimensional elementary $p$-part record the bilinear form by multiplying its values by $p$ and reducing modulo $p$. For the new rank-one summand with basis $e$ of square $-15$, the discriminant generator $e/p$ has square $-15/p$ in this convention. At three the other two generators come from $A_5(-1),A_2(-1)$ and have squares $-10,-2$ respectively. At five they come from the two $A_4(-1)$ factors with squares $-4,-4$. These numbers follow from the first fundamental weight of $A_m$ of norm $m/(m+1)$, doubled for the order-three vector in $A_5$. Passing to the overlattice removes a hyperbolic plane, since it replaces the discriminant space by the perpendicular to an isotropic line modulo that line. Its one-dimensional determinant class is therefore minus the original determinant. Unimodularity of K3 cohomology reverses the discriminant form on the primitive orthogonal complement, so the transcendental line has square class equal to the original determinant at each prime. These classes are
\[
 (-10)(-2)(-5)=-100\pmod3,\qquad
 (-4)(-4)(-3)=-48\pmod5 ,
\]
both nonsquares.

An even binary lattice of determinant 120 has even off-diagonal entry. Write its reduced Gram matrix as twice the matrix with entries $a,b,b,c$. Then $ac-b^2=30$, $2|b|\le a\le c$ and $a\le\sqrt{40}$. For $|b|=1,2,3$ the products $31,34,39$ have no such factorization. The diagonal pairs are $(2,60),(4,30),(6,20),(10,12)$. At five only the first and last have nonsquare class, and at three only the first of those survives.

## 5. Mystery ledger and relation to the earlier surface

The rank and lattice are settled in the argument above, with the determinant and local distinctions checked independently. The Euler characteristic check is $6+4+10+4=24$. A separate cold read checked the exact differential, real cap argument and discriminant calculation. It recommended minor clarifications, incorporated above. That read took the Gauss identity and the earlier absolute normalization as inputs. The published surface $S$ in `skewness-k3` has $T(S)=\operatorname{diag}(6,20)$, so this is a different complex K3 surface with the same CM field. There is an index-three embedding
\[
 T(S')(3)=\operatorname{diag}(6,180)\ \subset
 T(S)=\operatorname{diag}(6,20)
\]
by tripling the second basis vector. This lattice calculation alone gives no degree-three rational map. Equation (2) compares the actual periods with their chosen real-cycle normalizations. An explicit geometric correspondence respecting the differentials could give a second route to the absolute scale. No claim here removes the published interval certificate.

Literature depth, 11 December. Web search `Schutt Shioda Elliptic surfaces Kodaira types table K3 trivial lattice rank rational surface arxiv`. Shared cache miss arXiv:0907.0298. Partial indexed PDF checks of Table 1, §8.4, the height formula (22) and base change Proposition 11.14. The root discriminant computation above uses just orthogonal projection and integral lattice arithmetic. No search for priority of this particular elliptic surface.
