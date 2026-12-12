# Five normal observations and Mukai's K3 surface

Private research note for C1445, 11 December 2026. No priority assessment.

Write $p_j=\sum_{i=1}^5 x_i^j$, $V=\{p_1=0\}$ and
$$
X_t=\{p_2=w^2,\ \sqrt5\,p_3=t w^3\}\subset\mathbf P(V\oplus\mathbf C).
$$
The signed unadjusted skewness of five iid nondegenerate normal observations is
$g=\sqrt5\,p_3(u)$ for $u$ uniform on the unit sphere in $V_{\mathbf R}$.
The central surface has **geometric Picard rank 20**. Its real fundamental
class generates the norm-10 summand of its transcendental lattice.

## Short proof of the rank

At infinity a failure of transversality would put all five coordinates among
the roots of a single nonzero quadratic. With at most two values, $p_1=p_2=0$
forces all coordinates to vanish. In the chart $w=1$ the same multiplier
argument gives two values of multiplicities $k,5-k$. Taking the first positive,
they are $a=\sqrt{(5-k)/(5k)}$ and $b=-ka/(5-k)$, also exhausting the complex
solutions by varying $k$. Thus the only singular parameters are
$(5-2k)/\sqrt{k(5-k)}$, i.e. $\pm3/2,\pm1/\sqrt6$. Every smooth member is a
K3 by adjunction and Lefschetz.

On $X_0$ let $\sigma\in S_5$ act by $(x,w)\mapsto(\sigma x,\operatorname{sgn}(\sigma)w)$.
Both equations are invariant and the determinant on $V\oplus\mathbf C$ is
one, so the residue is fixed. The symplectic fixed-point formula gives
$$
\dim H^2(X_0,\mathbf Q)^{S_5}
=\frac{24+25\cdot8+20\cdot6+30\cdot4+24\cdot4+20\cdot2}{120}-2=3.
$$
The terms correspond to orders $1,2,3,4,5,6$ on total cohomology
([Hashimoto, Theorem 1.4](https://arxiv.org/pdf/0904.0072), citing Nikulin and Mukai).
The orthogonal complement of the invariants is rational of type $(1,1)$,
hence algebraic. The invariant hyperplane class $h$ adds one to 19, reaching
the K3 upper bound.

## Exact identification

Put $x_6=iw$. This is precisely Mukai's model in
[Brandhorst and Hashimoto, §6.4, p. 799, (6.5), row 70a](https://numdam.org/item/10.5802/ahl.88.pdf#page=15).
Their table gives
$$
T(X_0)=\langle10\rangle\oplus\langle20\rangle,\qquad h^2=6,\qquad
H^2(X_0,\mathbf Z)^{S_5}\simeq
\begin{pmatrix}4&1\\1&4\end{pmatrix}\oplus\langle20\rangle.
$$
The index of $\mathbf Zh\oplus T$ in the invariants is two. In the displayed
binary block the difference and sum of the basis vectors have squares 6 and
10 and are perpendicular. The Néron–Severi discriminant is $-200$ and the
CM field is $\mathbf Q(\sqrt{-2})$. The coordinate change is complex, so the
real cycle must be determined in the original model.

## Real period and the rest of the law

Use oriented orthonormal coordinates on $V_{\mathbf R}$ with volume form
$dV$. Let $\omega_t$ be the complete-intersection residue with local convention
$d(p_2-1)\wedge dp_3\wedge\omega_t=dV$ along the affine fibre. It extends
holomorphically by adjunction. There are no real points at infinity.
Orient $M_t=X_t(\mathbf R)$ by the indicated ordered normals. Coarea gives,
at each regular value,
$$
f_5(t)=\frac{1}{2\pi^2\sqrt5}\int_{M_t}\frac{dA}{|\nabla_{S^3}p_3|}
=\frac{1}{\pi^2\sqrt5}\int_{M_t}\omega_t .
$$
The radial normal has length two. In particular the central density is
analytic near zero by smooth proper period transport.

At a critical point the constrained Hessian of $p_3$ is scalar
$3(a-b)$ on the zero-sum variations of the $a$ block and $3(b-a)$ on those
of the $b$ block. Below zero there are five minima ($k=4$) and ten index-one
points ($k=3$). Thus $\chi(\{g\le0\})=5-10=-5$ and $\chi(M_0)=-10$ by
doubling. Complex multiplication by $i$ identifies tangent and normal bundles
with reversed induced orientation, giving $[M_0]^2=10$.
The twisted $S_5$ preserves the oriented cycle since it fixes the real
residue. Also $h$ restricts trivially on the affine chart. Hence its integral
Poincaré dual lies in $H^2(X_0,\mathbf Z)^{S_5}\cap h^\perp=T(X_0)$ by the
rank argument and primitivity. The only norm-10 choices are $\pm(1,0)$.
Positivity of the integral fixes the sign.

For varying $t$, the even permutations still act symplectically. Averaging
over $A_5$ gives $(24+15\cdot8+20\cdot6+24\cdot4)/60-2=4$ invariants.
Removing $h$ leaves a rank-three system containing the period on each
regular interval. Thus an order-at-most-three Picard–Fuchs equation suffices
over $\mathbf C(t)$.

There is a local matching rule. Put $c=-1/\sqrt6$ and $s=t-c$. Near $c$,
$$
f_5(c+s)=A(s)-\mathbf1_{s<0}\sqrt{-s}\,B(s),\qquad
B(0)=\frac{20\sqrt2}{\pi(15/\sqrt6)^{3/2}},
$$
with $A,B$ real analytic. Indeed in analytic Morse coordinates
$s=(y_1^2+y_2^2-y_3^2)/2$, the volume Jacobian at the origin is
$(15/\sqrt6)^{-3/2}$ by the Hessian above. Take small disjoint coordinate
balls. Their boundaries are transverse for small $s$, so the compact
complement contributes analytically by proper analytic submersion with
transverse boundary. In each ball integrate the positive plane in polar
coordinates. Angular averaging gives an analytic function of
$r^2=2s+y_3^2$ and $y_3$, and the outer limits
$\pm\sqrt{(R^2-2s)/2}$ for ball radius $R$ are analytic. Only for $s<0$
must one subtract the strip $|y_3|<\sqrt{-2s}$ from this analytic extension.
Its leading coefficient is $2\sqrt2$ times the Jacobian times
$2\pi/(2\pi^2)$ per point, with ten points. Thus the central branch is the
real part of either local continuation of the outer branch. Reflect for the
positive critical value. At the left endpoint the same radial calculation
at five minima gives
$f_5(-3/2+s)\sim 10\sqrt{2s}/(\pi(15/2)^{3/2})$ as $s\downarrow0$.

## Statistical overlap

There is already an exact reduction to the four-sample density. With $f_4$
extended by zero off its support, Geary's recurrence specializes to
$$
f_5(t)=\frac4{\pi\sqrt5}\int_{-1}^1
f_4\!\left(\frac{2t-3z+6z^3}{\sqrt5(1-z^2)^{3/2}}\right)
\frac{dz}{1-z^2}.
$$
Indeed $z=-\sqrt{5/4}\,u_5$ has density $2\sqrt{1-z^2}/\pi$.
The other coordinates are $z/\sqrt{20}+\sqrt{1-z^2}\,v_i$ for an independent
uniform four-sample residual direction $v$. Expansion gives
$g=(3z-6z^3)/2+(\sqrt5/2)(1-z^2)^{3/2}g_4$. Even at zero the integral samples
nonzero arguments. A recursive quadrature and the evaluation of a specific
K3 period are separate questions.

Source checks were partial. [Nakagawa, Hashiguchi and Ono v2](https://arxiv.org/pdf/2103.11712v2),
introduction and §4 (6), credit McKay for $n=4$ and
[Geary (1947)](https://doi.org/10.1093/biomet/34.1-2.68) for the recurrence.
Their own method approximates the density. See also
[Nakagawa, Hashiguchi and Niki, technical report, Theorem 1](https://www.researchgate.net/publication/264547922_Recurrence_formula_on_the_joint_distribution_of_sample_skewness_and_kurtosis_under_normality)
for the joint recurrence with kurtosis. [Mulholland (1977)](https://doi.org/10.1093/biomet/64.2.401)
treats singular terms and tables. Geary and Mulholland were checked only at
metadata or abstract level and through secondary accounts. The passages
checked do not establish an evaluated five-sample central period.

## Mystery ledger

The symmetry jump and the integral scale of the real cycle are settled.
The remaining central-value question is the absolute comparison of this
specific residue with a CM differential. For the full law, Section 7 of
`2026-12-11-full-distribution.md` now supplies the explicit symmetric-square
equation and the normalized global solution.

## Comparison with the C1439 junction report

Read `notes/C1439/2026-12-11-c1439-junction-k3-periods.md` in full on 11 December. Its §2.3 proposes
\[
 d_5\stackrel{?}{=}
 \frac{\Gamma(1/8)\Gamma(3/8)}{6\pi\,\Gamma(5/8)\Gamma(7/8)}.
\]
Treat this as a candidate. The reported numerical agreement has not been independently certified here. In particular the factor $1/6$ is open. The integral cycle in §2.2 of that report agrees with the norm-ten class above. The two residue conventions differ by a factor of two from the radial equation. When comparing over number fields, track also the Euclidean volume normalization, which incurs $\sqrt5$ on passing to a rational difference basis of the centered hyperplane.

The endpoint-normalized symmetric square and the discriminant-ten Shimura uniformization in Sections 7 and 7.1 of `2026-12-11-full-distribution.md` supply another precise target. In that notation the conjecture is equivalent to
\[
 \Re (uv)_{\mathrm{cont}}(0)
 =\frac{\sqrt{15}}{16}\frac{\Gamma(1/8)\Gamma(3/8)}
 {\Gamma(5/8)\Gamma(7/8)} .
\]
Indeed multiply the proposed value by $\pi(15/4)^{3/2}/5$. This reduces the problem to the scale of one connection coefficient between the elliptic points of discriminants $-20$ and $-8$, with prescribed real continuation past the point of discriminant $-40$. Neither the differential equation nor the CM field alone determines this arithmetic evaluation.

At four the finite part in §7 of the junction report follows in Section 6.6 of the distribution note. At eight and ten the fixed-size system determines the densities without nested recursion. It does not establish the proposed higher CM interpretations. Finite Frobenius samples alone do not prove those identifications.

An equivalent derivative target eliminates the independent scales of the two solutions. Put $r=v/u$ for the endpoint Frobenius pair of (6), continuing over $a_5$ in the upper half-plane. The Wronskian $W=uv'-u'v$ has $\sqrt{-P}\,W=-5/4$ on $(a_5,b_5)$ by the endpoint exponents and $P'(b_5)=25/4$. At zero $\sqrt{-P}=i\sqrt{3/8}$ on this path, so $W(0)=5i/\sqrt6$. Since $uv=W r/r'$, the candidate is equivalent to
\[
 -\Im\frac{r(0)}{r'(0)}
 =\frac{3\sqrt{10}}{80}\,
 \frac{\Gamma(1/8)\Gamma(3/8)}{\Gamma(5/8)\Gamma(7/8)}.
\]
Nonzero central density guarantees $u(0)v(0)\ne0$ on the continued branch. The ratio $r$ is a projective uniformizing coordinate with the two fixed points of the endpoint monodromy sent to zero and infinity. Its scale cancels. This is a specific derivative evaluation at the discriminant-minus-eight point on the double cover of the Shimura base.
