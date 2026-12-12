# C1439 · All odd valuations of the skewness constant

11 December 2026 · Research proof. Use SP (`2026-12-11-c1439-skewness-period.md`), SC (`2026-12-11-c1439-skewness-cycle.md`) and CS (`2026-12-11-c1439-conference-segre.md`). No new literature or precedence claim.

**Proposed result.** With $P$ and $\alpha$ as in SP and $c_{ab}$ as in SC §5,
\[
 \sqrt{640}\,d/P^{1/4}=2^{k/24}\qquad(k\in\mathbf Z).
\]
It suffices to bound the left side strictly between $2^{-1/24}$ and $2^{1/24}$. There is no assumption about reduction at two.

## 1. An integral differential from the second Segre cubic

On the five-dimensional hyperplane $H$ in six variables use $y_1,\ldots,y_5$ as coordinates after eliminating $y_6$. Write $e_j$ for elementary symmetric polynomials in all six variables. Use the integral complete intersection
\[
 S': e_1=e_2=e_3=0
\]
in projective five-space. Denote by $\omega'$ its projective residue from the Euler contraction of $dy_1\cdots dy_5$ divided by $e_2e_3$. Under the isomorphism of smooth K3 models over the algebraic numbers,
\[
 \omega=\pm\omega'/\sqrt5 .
\]
Indeed in CS §4 the signed pullback under the quadratic map $Y$ of the affine Euclidean hypersurface residue for $f=\sum y_i^3$ is $\pm\sqrt{30}/9$ times the volume in $U$. The absolute Jacobian identity gives this signed algebraic identity up to a global choice of sign by squaring and Zariski density. Contracting with the Euler vector on the target introduces $1/2$ on pullback because $Y$ is quadratic. Dividing by $\sum y_i^2$ introduces $3/Q$. The total projective factor is $\pm\sqrt{30}/6$ times $\eta$ of SP. In the eliminated coordinates the Euclidean volume on $H$ is $\sqrt6$ times coordinate volume, $f=3e_3$ and $\sum y_i^2=-2e_2$. Taking the remaining residue gives the claimed ratio. This calculation takes place on the common open where the map is an isomorphism. The complete intersection avoids the contracted nodes in characteristic zero, and the two smooth K3 models are isomorphic by minimality.

## 2. Local integral forms at every odd prime

Work geometrically in the special fiber. On $e_1=e_2=0$ the three gradient rows are $1,-y_i,y_i^2$. A singularity therefore has at most two coordinate values. If the multiplicities $m,6-m$ are both nonzero in the field, the equations for the first and second power sums already imply there is at most one value, by taking the determinant in those two multiplicities. A constant nonzero vector requires characteristic three, where $e_3=\binom63 a^3\ne0$. For $p=5$ the only possibility is five entries equal to one and the sixth zero up to scaling and permutation. For $p=3$ it is two triples with values $1,-1$, since $e_3=a^3+b^3$ on triples. Both lists satisfy all equations. The fibers have expected dimension by the gradient test, and the equations give a flat local complete intersection over the valuation ring.

At five the singularities are ordinary nodes. The tangent constraints fix the variation of the exceptional zero coordinate to zero and make the five other variations sum to zero, modulo their constant direction. On this space the Hessian of $e_3+e_2$ is the ordinary dot product. Indeed the constrained gradient is $y_i^2-y_i$, so its derivative on tangent vectors has coefficients $2y_i-1$. The dot product on the five-entry sum-zero space has radical exactly the constants before taking the quotient.

At three the variations sum to zero within each triple, modulo the radial direction. The Hessian of $e_3$ on the tangent to $e_1=e_2=0$ has diagonal coefficients $2y_i$ there (the gradient agrees with $y_i^2$ on that locus). It has rank two, with the remaining radical the relative constant variation. Along the curve $(1,1,1,b,b,b)$ in the smooth constraint space, $e_3=(1+b)^3$. Its cubic term survives splitting off the two nondegenerate variables. In fact those two coordinates have order at least two on any arc tangent to the radical in split coordinates. Thus the residual one-variable order is three, also in this characteristic.

Here is the precise local consequence needed below. After finite extension of the local field, the form $\omega'$ is integral when evaluated with the two continuous derivations in the complete discrete valuation fields used in §3 below. At smooth points this is adjunction. At each of the finitely many singular points lift the smooth constraints, split off the nondegenerate binary part, and write the completed equation as
\[
 xy=\prod_{j=1}^m(z-a_j),\qquad m=2\text{ or }3
\]
after extension, with the $a_j$ in the maximal ideal. For this step solve the two critical equations formally in the other variable and translate. The remaining binary quadratic with power-series coefficients is invertible, hence split over the complete local ring after extending the residue field, by diagonalization and square roots of units at odd residue characteristic. The coordinate change is invertible by its linear part. Weierstrass preparation on the one-variable series gives the formula after absorbing a unit. The relative residue form is a unit times $dx\wedge dz/x$.

For clarity the chart argument can be applied directly to a valuation into a complete discrete valuation field centered at the point. For the first root, if $z-a_1=xw$ with $w$ integral, then $y=w\prod_{j>1}(z-a_j)$ and the form becomes $dx\wedge dw$. Otherwise write $x=(z-a_1)x'$ with $x'$ integral, cancel the factor, and the form becomes $dx'\wedge dz/x'$. Iterate to the last linear factor, where $xy=z-a_m$ gives $dx\wedge dy$. Here division by $x$ is justified even after evaluation of formal series. If $x=0$ then $z=a_j$ for some $j$, so $dx=dz=0$ on both relative derivations of §3. Invertibility of the formal coordinate change and the continuous chain rule force rank at most one for the original affine coordinates. That contradicts rank two, since the derivations are independent and the common function field is separable algebraic over the surface function field. The same argument excludes $z=a_j$ when $x\ne0$, since the equation then also gives $y=0$. Thus none of the subsequent divisions loses rank. They show integrality of the pulled-back form even at valuations centered at bad points. Formal coordinate changes are legitimate here since the original local parameters specialize to zero, and differentiation of convergent integral series preserves integrality for the continuous relative differentials used below. Alternatively these are the two charts of the successive local simultaneous resolutions. At a generic smooth special-fiber point the residue is a generator without any modification.

## 3. Unit comparison by two extensions of degree at most two

Fix an odd prime and a sufficiently large finite extension of its local field supporting the arrows of SC §5 and the preceding splittings. Denote its valuation ring by $R$. The CM elliptic curves with discriminant-one differentials also have good reduction with those differential generators. To see this, $j$ is integral by CM. A curve with $j$ integral has potential good reduction. On a good Weierstrass model a minimal differential has unit discriminant, so its ratio to the chosen differential is a unit by weight twelve. This standard potential-good-reduction criterion can be bypassed here. Over a finite extension choose a Legendre parameter $\lambda$ for $j$. The formula $j=256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2)$ forces both $\lambda,1-\lambda$ to be units at odd primes, proving the assertion directly.

Write $A=E_a\times E_b$. Take a compositum of the two function fields over the Kummer field in SC §5, using the degree-two arrows from $S'$ and $A$. This field is of degree at most two over each field, separable in characteristic zero. In it we have
\[
 \omega'=\pm\sqrt5\,c_{ab}\,\nu_a\wedge\nu_b
\]
by §1. We claim that the scalar is an odd-place unit.

Here are details of the valuation comparison. On either surface take the valuation of a generic smooth point of a component of the special fiber, namely the discrete valuation with residue field the component's function field. Complete and extend to the compositum. The extension of complete discrete valuation fields has degree at most two, so at odd residue characteristic the residue extension is separable. Choose lifts $s,t$ of a separating transcendence basis in the original smooth chart. In the completed extension, any wedge of differentials of integral elements has integral coefficient on $ds\wedge dt$, while the smooth-model generator has a unit coefficient.

For the first assertion, derivations $\partial_s,\partial_t$ on the original function field preserve the valuation ring by smoothness and the basis of relative differentials at its generic point, and extend continuously to the completion. They extend integrally through an unramified extension by Hensel lifting with unit derivative. In the ramified quadratic case write the added root as $\xi^2=\pi u$ for a unit $u$ and base uniformizer $\pi$. Then $\partial \xi=\xi(\partial u)/(2u)$, and the integral extension is generated by $\xi$. This proves the determinant bound on wedge coefficients, including the asserted continuity for differentiated formal series.

Start with the valuation from $S'$. The left side is a unit in this sense. Properness of the good model of $A$ makes the right-hand differential integral, so the scalar has valuation at most zero. Start instead from $A$. Properness of the projective model of $S'$ gives a center. The integrality proved in §2 applies, and now the scalar has valuation at least zero. This proves the claim. In particular, normalized by $v_p(p)=1$,
\[
 v_p(c_{13})=v_p(c_{25})=-v_p(5)/2
\]
at every place over an odd prime.

## 4. Conclusion and mystery ledger

By SC §6 the number $128^{12}\alpha^{24}=|(c_{13}c_{25})^{12}|$ is rational. Its odd valuations are zero except for $-12$ at five. Thus $640^{12}\alpha^{24}$ is a positive rational supported at two alone, as claimed.

The ej + tt check replaces the need for an explicit Shioda–Inose differential computation by two-sided integral estimates. The second Segre model removes the apparent double quadric problem at five. At two the tame argument is unavailable. The follow-up `2026-12-11-c1439-skewness-bound.md` isolates $k=0$ by a certified real interval. An independent referee checked the odd-valuation reduction and recommended the formal-coordinate clarification incorporated in §2.
