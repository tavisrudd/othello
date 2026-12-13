# Candidate proof

### 1. Recover the real hypothesis and the Jacobian of the chamber map

For any real class $m$ in the positive period plane,

$$
|\langle m,\omega\rangle|^2=\tfrac12 m^2\|\omega\|^2,\qquad
\|\omega\|^2=\int\omega\wedge\bar\omega.
$$

This follows because $\Re\omega$ and $\Im\omega$ are orthogonal with equal square. A real period allows the ordinary square. The substantive hypothesis is membership in the plane. The square of an arbitrary integral class includes its algebraic component.

Take $\sum x_i=\sum x_i^3=0$, $\sum x_i^2=w^2$ with five $x_i$. Over $\mathbf C$ this is Brandhorst–Hashimoto case 70a with $x_6=iw$. In the chart $w=1$, the $x_i$ are the roots of

$$
g(X)-c=X^5-\tfrac12 X^3+bX-c.
$$

Set $u=4b$, $A=-(500u^2-225u+27)/8$, $B=3125u^3(u-1/4)^2/4$. The discriminant is

$$
\Delta=V^2=3125c^4+Ac^2+B/3125,
$$

where $V$ is the signed Vandermonde. Let $C_-\le C_+$ be the two roots in $C=c^2$ on $0\le b\le1/16$. I use $\mathcal P=\{0\le b\le1/16,\ |c|\le\sqrt{C_-}\}$ and

$$
T=\int_{\mathcal P}\frac{db\,dc}{\sqrt\Delta},\qquad
I_4=\int_{\mathbf C^2}\frac{d^2b\,d^2c}{|\Delta|}.
$$

Comparing the levels of $g$ at its four critical points gives precisely this closed chamber. Indeed for the two positive critical points $a<d$ one needs $|c|\le\min(g(a),-g(d))$, with endpoints taken by continuity. The two bounds exchange at $b=1/20$. Ordered roots give a closed disc with four boundary arcs. There is a triple root at $(0,0)$ and two double roots at each of the other three vertices, one at $(1/16,0)$ and two above $1/20$. Thus the real locus $M$ has 120 faces, $4\cdot60$ edges and $20+3\cdot30$ vertices. There are no real points at infinity. Consequently $\chi(M)=-10$ and $[M]^2=-\chi(M)=10$, the sign coming from the complex orientation of the normal bundle.

The twisted $S_5$ preserves $\eta=db\wedge dc/V$ and the orientation it induces on $M$. Its fixed cohomology has rank three by case 70a. It contains the period plane and the hyperplane class. The latter pairs trivially with $M$ since $w=0$ misses it. Thus $[M]$ is in the period plane, and is the short generator up to sign. The change $x_6=iw$ alone would not identify the real loci.

Equality of chamber integrals cannot imply equality of differential forms. The elementary symmetric functions have Jacobian $\pm V$. On the level set the change from $(e_1,e_2,e_3)$ to the first three power sums has determinant $-6$. Thus $\eta$ is, up to sign, six times the residue for the unscaled power sums and extends holomorphically. Equivalently, once both forms are known to be holomorphic, $h^{2,0}=1$ makes the integral comparison legitimate. With positive orientation $\int_M\eta=120T$. The auxiliary normalization gives $\omega_0=(\sqrt5/6)\eta$ if its quoted real period is assumed. The norm calculation can dispense with that convention entirely.

For $\pi$ to the resolved twisted quotient put $C=c^2$, $y_0=cV$ and $\omega_Y=db\wedge dC/y_0$. Then $\pi^*\omega_Y=2\eta$. Both the ordered-root map and the twisted quotient have generic degree 120, for different reasons. For the latter, fixing $C$ allows both signs of $c$ and fixing $y_0$ leaves 60 orderings for each. Using $4|h|^2dV$ for the norm density of $h\,dz_1\wedge dz_2$ gives

$$
480 I_4=\|\eta\|^2=(120T)^2/5,\qquad
\|\omega_Y\|^2=4\|\eta\|^2/120=96T^2.
$$

The identities concern smooth projective models, with rational maps resolved. Branch and exceptional curves have measure zero. This also gives $\pi^*\omega_Y=12\omega_0/\sqrt5$ under the auxiliary convention.

### 2. The quotient lattice and the real period line

Write $x=3125C$ and **$y=3125y_0$**. Then $y^2=x(x^2+Ax+B)$ and $\omega_Y=du\wedge dx/(4y)$. The elliptic discriminant is $16B^2(A^2-4B)$ with

$$
A^2-4B=-(5u-1)^2(20u-9)^3/64.
$$

The four finite multiplicative orders are $6,4,2,3$ at $u=0,1/4,1/5,9/20$, respectively. At infinity the minimal coefficients are $s^4A(1/s),s^8B(1/s)$, $s=1/u$, giving orders $(3,5,9)$ for $(c_4,c_6,\Delta_{\rm ell})$ and type $\mathrm{III}^*$. The elliptic line bundle has degree two. The resulting K3 has trivial-lattice rank $2+5+3+1+2+7=20$. In characteristic zero torsion injects into the component group of this additive fibre, of order two. The section $(0,0)$ exhausts it.

Hence $\det NS=-288/4=-72$. The 2-glue leaves the 3-primary discriminant group $(\mathbf Z/3)^2$. Unimodularity transfers this group to the transcendental lattice, forcing both Smith factors to be divisible by 3. Dividing the Gram matrix by 3 leaves an even positive binary lattice of determinant 8, uniquely $\langle2,4\rangle$ by reduction. Thus $T(Y)=\langle6,12\rangle$. Determinant 72 alone would also allow $\langle2,36\rangle$.

For the two basis periods $p_1,p_2$, isotropy gives $p_2=\pm i\sqrt2\,p_1$ and $\|\omega_Y\|^2=|p_2|^2/6$. Primitivity and unimodularity make the restriction of integral cohomology onto $T(Y)^*$ surjective. The period group therefore has orthogonal generators of lengths $|p_1|/6=2\sqrt2 T$ and $|p_2|/12=2T$.

**A length does not select the real line.** Conjugation preserves the two distinct lattice axes and reverses the period orientation. To decide which is real, the graph correspondence sends $[M]$ to an integral class with real period $240T$. Its ratio to $2\sqrt2 T$ is irrational. Thus $p_2$ is real and $2T$ generates the real periods. This avoids assuming without a boundary check that the doubled region is already a closed integral cycle on the resolution.

### 4. The scale and the two markings

In $L=U\oplus\langle6\rangle$ with basis $\delta,\delta',\gamma$ and $\delta\cdot\delta'=1$, write the period as $\Phi(\delta'+\tau\gamma-3\tau^2\delta)$. The following calculation applies to a period **already identified in this integral marking** and with the form transported from $Y$.

| $\tau$ | Extra algebraic vector | Primitive vector $w$ of square 12 | $\langle w,\omega\rangle/\Phi$ | $\Vert\omega\Vert^2/\lvert\Phi\rvert^2$ | $\lvert\Phi\rvert$ |
|---|---|---|---:|---:|---:|
| $i\sqrt2$ | $-6\delta+\delta'$ | $6\delta+\delta'$ | 12 | 24 | $2T$ |
| $i/\sqrt2$ | $-3\delta+2\delta'$ | $3\delta+2\delta'$ | 6 | 6 | $4T$ |

In either row the orthogonal complement of the extra vector in $L$ is generated by $\gamma,w$. The determinant comparison for the orthogonal splitting of $NS$ works once the primitive polarization is in place. Inequivalence needs more than this comparison. For example, in the $\delta,\delta'$ plane the glue between $w$ and the extra vector $v$ is generated modulo their span by $(w-v)/12$ in the first row and $(w+5v)/12$ in the second. The multipliers differ even up to sign, and the norm-12 axis in $v^\perp$ is unique up to sign. Galois conjugacy concerns algebraic parameters and models. It does not automatically transport a chosen analytic period or cycle.

There are three separate questions here. Does the residue contour give an integral period? Is it the marked period in the table? What scalar relates the displayed differential to $\omega_Y$? The first two questions have short geometric checks, given in Appendix A. For $\Omega=dt\wedge dx/(2y+tx+\beta t^2(t-1)^2)$ and an isomorphism $f:\mathcal E_\beta\to Y$ with $f^*\omega_Y=\rho\Omega$, the small-parameter target is

$$
|\rho|=\frac{3\sqrt3-\sqrt2}{250}.
$$

## Appendices

### A. Normalize and mark the actual torus

Write $z=-108\beta$, $0<z<1$. The flex model in 01-models.md has the stated discriminant and section of order three. The trivial lattice has absolute determinant $3^2\cdot6=54$. Adjoining the section gives a rank-19 lattice $M_3$ of absolute determinant 6, primitive since 6 is square-free. Its orthogonal complement has signature $(2,1)$ and absolute determinant 6.

Set $X=x/t^2$, $Y'=y/t^3$, $\lambda=\beta(t-1)^2/t$. Then

$$
\Omega=\frac{dt}{t}\wedge\frac{dX}{2Y'+X+\lambda},\qquad
(2Y'+X+\lambda)^2=(X+\lambda)^2+4X^3.
$$

Take $|t|=r$ with $r\ne1$ so close to 1 that $|\lambda|<1/27$ throughout. On $|X|=1/9$, $4|X|^3<|X+\lambda|^2$. Lift by the square root asymptotic to $X+\lambda$ in the binomial expansion. This gives a closed torus $\delta$, disjoint from the section at infinity and the reducible fibres, of square zero by a small displacement. Its fibre residue divided by $2\pi i$ is

$$
\sum_{n\ge0}(-1)^n\binom{2n}{n}
\operatorname{Res}_{X=-\lambda}\frac{X^{3n}dX}{(X+\lambda)^{2n+1}}
=\sum_{n\ge0}\frac{(3n)!}{n!^3}\lambda^n.
$$

Taking the constant term in $t$ gives

$$
P=\int_\delta\Omega=(2\pi i)^2
\sum_{n\ge0}\frac{(3n)!(2n)!}{n!^5}(-\beta)^n
=(2\pi i)^2 F(x_*)^2,
\quad
F(x)={}_2F_1(1/3,2/3;1;x),\quad x_*=\frac{1-\sqrt{1-z}}2.
$$

The last step uses Clausen and the quadratic transformation. This fixes the sign for a choice of orientation and the entire absolute multiplier.

For the integral marking, the two negative solutions of $\lambda=1/27$ bracket $-1$. Along the intervening real segment the cubic in $X$ has three negative roots. The lifted interval joining the two leftmost roots collapses at each end, giving the vanishing sphere $S$ of the node at $z=1$. Indeed at $\lambda=1/27$ the double root is $-1/9$ and the remaining root is $-1/36$. In the interior the value at $-1/9$ is positive, the value at $-\lambda$ negative and the value at zero positive. Thus the circle in $X$ meets the leftmost interval only at $-1/9$. Over $t=-r$ exactly one lift belongs to the chosen torus. The intersection is transverse in both coordinates, so $|\delta\cdot S|=1$.

The collision is an ordinary double point, since both the quadratic variation of $\lambda$ at $t=-1$ and the second derivative of the cubic at the double root are nonzero, and $z$ smooths it to first order. Approach 1 along the real interval from the basepoint, make one small positive circuit around 1 and retrace the approach, avoiding 0. On the small disc at 1 remove fixed open discs in the base $t$ around $0,1,\infty$. The torus and collapsing sphere at the entry point are compact and avoid those fibres. Choose the discs small enough to miss the cycles and take the parameter disc small enough that their boundaries consist of regular fibres. Away from a Milnor ball at the moving node the remaining proper family, including its boundary, is a submersion over the disc. It is differentiably trivial there by the proper submersion theorem with boundary. The local variation is the ordinary quadratic Picard–Lefschetz reflection. Including these cycles in the resolved fibres gives $\delta'=\delta+(\delta\cdot S)S$ on their classes without needing simultaneous resolution of the removed fibres. Both classes lie in $M_3^\perp$ and span $U$ since $\delta\cdot\delta'=1$. The remaining generator $\gamma$ has square 6. In particular the computed torus is primitive.

Continuation exchanges $x_*$ and $1-x_*$. Consequently

$$
\frac{\int_{\delta'}\Omega}{P}
=\frac{F(1-x_*)^2}{F(x_*)^2}=-3\tau^2,\qquad
\tau=\frac{iF(1-x_*)}{\sqrt3 F(x_*)}.
$$

Isotropy, with a sign choice for $\gamma$, gives exactly the period vector of comment 4. This supplies the link between the residue computation and the integral marking.

### B. Use both embeddings

Put $\alpha_\pm=3\sqrt3\pm\sqrt2$, $x_\pm=(68\pm27\sqrt6)/500$, $z_\pm=4x_\pm(1-x_\pm)$ and $a_\pm=F(x_\pm)$. In the signature-three nome above,

$$
E_4=F(x)^4(1+8x),\qquad j=\frac{27(1+8x)^3}{x(1-x)^3}.
$$

The equation $j=8000$ gives the factors $(8x^2-8x+27)(1000x^2-272x+1)$. The ratio $F(1-x)/F(x)$ decreases, so $x_-,x_+$ correspond respectively to $i\sqrt2,i/\sqrt2$. The table now gives the integral transcendental lattices on both models. Each is isometric to $T(Y)$ even with orientation prescribed, since a sign change in one basis vector reverses orientation. The singular K3 classification gives complex isomorphisms $f_\pm:\mathcal E_{\beta_\pm}\to Y$. One may take them over $\overline{\mathbf Q}$ by the finite-type graph locus for an isomorphism with a fixed Hilbert polynomial.

Write $f_\pm^*\omega_Y=\rho_\pm\Omega_\pm$. The norm-12 axis is unique up to sign on both sides. Its periods are real by comment 2 and Appendix A, so $\rho_\pm$ are real for every choice of isomorphism. From the two rows,

$$
|\rho_-|=\frac{T}{2\pi^2 a_-^2},\qquad
|\rho_+|=\frac{T}{\pi^2 a_+^2}.
$$

Independently of $T$, $1+8x_\pm=36\alpha_\pm^2/500$, $1-k^2(1-k^2)=5k^2$ and $E_4(i/\sqrt2)=4E_4(i\sqrt2)$. Using $E_4(i\sqrt2)=(2K(k)/\pi)^4\,5k^2$ and positive roots gives

$$
D=\frac{16k}{3\pi^2}K(k)^2
=\frac4{25}\alpha_-a_-^2=\frac2{25}\alpha_+a_+^2.
$$

The calculation of $D$ is to be made without presupposing $d_5=D$.

Now set $T_*=\pi^2D/20$, $b_\pm=\alpha_\pm^2/62500$ and

$$
R=(T/T_*)^2=\rho_-^2/b_-=\rho_+^2/b_+.
$$

This number is **rational**. Indeed $\beta_\pm=-(463\pm182\sqrt6)/125000$ and $b_\pm=(29\pm6\sqrt6)/62500$. Every algebraic conjugation of $f_-$ gives an isomorphism on one of these two models with the corresponding conjugated scalar. All choices give the same squared ratio. This proves Galois invariance without applying an algebraic conjugation to a transcendental period.

### C. A denominator bound that does not require equations for the isomorphism

It suffices to prove $8R\in\mathbf Z$. Work on the minus model over a number field of definition, at a place above a prime $\ell$, with $v(\ell)=1$. We may enlarge the constants. For odd $\ell$ choose a place where $\beta_-$ is a unit. At 5 choose $\sqrt6\equiv-1$ modulo 5. The norms of $463-182\sqrt6$ and $29-6\sqrt6$ are $5^6$ and $5^4$, respectively, and the other factors are units there. Thus $v(b_-)=-2$ at this place and zero at every other odd prime under consideration. At 2 one has $v(\beta_-)=-3$, $v(b_-)=-2$.

Use the valuation of the generic point of the special fibre of the source Weierstrass chart. At odd primes take coordinates $t,x,y$ as written. At 2 use $t,X=4x,Y'=8y$, with equation

$$
Y'^2+2tXY'+8\beta_-t^2(t-1)^2Y'=X^3.
$$

In each case the generic reduced elliptic fibre is smooth and the derivative in the last variable is a unit at its generic point. In particular the two free coordinates give a differential basis there. Measure a form by the minimum valuation of its coefficients in that basis. Then

$$
v(dg)\ge v(g),\qquad
v(\Omega_-)=
\begin{cases}0&\ell\ne2,\\1&\ell=2.\end{cases}
$$

Indeed the partial derivations preserve the localized ring by implicit differentiation and kill a constant uniformizer. They extend continuously to its completion. At 2 the form is $2\,dt\wedge dX/(2Y'+2tX+8\beta_-t^2(t-1)^2)$, accounting for the extra unit of valuation. These arguments persist after extending constants and taking the generic point of the base-changed special fibre. All target functions below are pulled back into this valued field.

**Local estimate.** Suppose $Y'^2=F(X)=X(X^2+A'X+B')$ with coefficients rational in a base parameter $s$, and $v(ds)\ge d$. Put $h=\min(v(A'),v(B')/2)$, $e=v(2)$. Then

$$
v(ds\wedge dX/Y')\ \ge\ d-h/2-e/2.
$$

To see this, substitute $X=\kappa^2 X_1$, $Y'=\kappa^3 Y_1$ with a constant of valuation $v(\kappa)=h/2$, extracting the factor of valuation $-h/2$. The new coefficients are integral with at least one a unit. Use the same letters for these normalized variables. Negative $v(X)$ gives $v(Y')=3v(X)/2$, and the unit case $v(Y')=0$ is immediate. For $y'=v(Y')>0$, a simple reduced root is handled by
$ds\wedge dX/Y'=2\,ds\wedge dY'/F_X$.

A triple root is impossible because zero is a root and one coefficient is a unit. At a double root lift the other, simple root $\zeta$ by Hensel and factor $F=(X-\zeta)(X^2+C X+D')$. The remaining simple root is in the residue field since the double root is. We have $v(X-\zeta)=0$ and $ds\wedge d\zeta=ds\wedge dC=0$ by implicit differentiation. Put $Q=X+C/2$. Measure the differential using the two continuous coordinate derivations in the smooth source chart. They kill the constant uniformizer and preserve the valuation filtration, so extend to the completion. Put $a=v(Q)$. If $e+a<2y'$ the two terms in $F_X$ have unequal valuations, giving $v(F_X)=e+a$. For $a\le y'$ the differentiated equation yields $d+y'-a\ge d$. For $a>y'$ use $ds\wedge dQ=ds\wedge dX$ instead. The direct estimate gives $d+a-y'>d$. When $e+a\ge2y'$ we have $a\ge2y'-e$ and the two direct estimates give at least $d+\max(-y',y'-e)\ge d-e/2$.

Apply it to the target model in comment 2. Use $s=u$ if integral, otherwise $s=1/u$ and the usual rescaling $x\mapsto s^4x$, $y\mapsto s^6y$. The form changes only by sign in the latter coordinates.

- **Odd primes.** In the finite chart $A,B$ have no common zero modulo $\ell$ except at $u=0$ in characteristic 3. There $h\le3v(u)/2$ and one can take $d=v(u)$. At infinity let $r=v(s)>0$. The transformed $B$ is $(3125/4)s^3(1-s/4)^2$, so $d=r$ and $h\le(3r+5\mathbf{1}_{\ell=5})/2$. Thus $v(\rho_-)\ge0$ away from 5 and $v(\rho_-)\ge-5/4$ at the chosen place over 5. It follows that $v(R)\ge-1/2$ at 5, hence $v(R)\ge0$ by rationality.
- **At 2.** First replace $x,y$ by $8x,8^{3/2}y$. The scalar in $\omega_Y$ is now $\sqrt8/4$ of valuation $-1/2$. The coefficients $8A,64B$ reduce to $u+1,u^3$, with no common finite zero. At infinity the second coefficient is $3125s^3(4-s)^2$. Put $r=v(s)>0$, $l=v(s-4)$. Then $d=\max(r,l)$ is allowed and $h\le(3r+2l)/2$. Thus $d-h/2\ge-\min(r,l)/4\ge-1/2$. Including the scalar and the loss $e/2$ gives $v(f_-^*\omega_Y)\ge-3/2$. Subtracting $v(\Omega_-)=1$ gives $v(\rho_-)\ge-5/2$, hence $v(R)\ge-3$.

This proves the asserted denominator bound. It uses smoothness only at a generic point on the source chart. No good-reduction assertion about the whole K3 at the bad primes is required.

### D. An independent coarse enclosure

For clarity, the small amount of arithmetic needed to exploit the denominator bound follows. Set $b_0=1/20$, $q=-A$, $s=|1-20b|(9-80b)^{3/2}/8$. Integrating first in $c$ by $c=\sqrt{C_-}\sin\theta$ gives

$$
f(b)=\frac{2\sqrt2}{\sqrt{q+s}}K\!\left(\sqrt{\frac{q-s}{q+s}}\right)
=\frac{\pi\sqrt2}{\operatorname{AGM}(\sqrt{q+s},\sqrt{2s})},
\qquad
T=\int_0^1 J(x)\,dx,
$$

$$
J(x)=f(b_0-x/20)/20+f(b_0+x/80)/80.
$$

$J$ is decreasing and convex. Here is a check of the latter property to specify the direction of the quadrature bounds. With $h=|b-b_0|$, the angular integrand apart from a positive constant is $H^{-1/2}$, $H=Cq+(2-C)s$, $C=\cos^2\theta$. On the left and right respectively use the upper and lower signs in

$$
q=1/4\pm12.5h+1000h^2,\qquad
s=2.5h(5\pm80h)^{3/2}.
$$

On the left $2680\le H''\le4000$, $H'\ge40+2680h$ and $H\le1/4+hH'$. These give $3H'^2-2HH''>0$. On the right $H''\le875$, $H'\ge15+650h$, $H\le q+s\le1/4+25h$, again sufficient. For instance $s''=\pm750(r-1/r)$ with $r=\sqrt{5\pm80h}$. All derivatives here are in $h$.

Use the exact separation certificate in notes/C1446/2026-12-12-five-sample-e-replay. Thus $7/8<R<9/8$. Since $8R$ is integral, $R=1$. Positivity fixes $T=T_*$.

## Imported results and limits of verification

I assumed the following results in their usual characteristic-zero or complex settings, except for the explicit local calculation above.

1. [Brandhorst and Hashimoto, *Extensions of maximal symplectic actions on K3 surfaces*](https://doi.org/10.5802/ahl.88), §6.4, case 70a and (6.5), for the complex model, rank-three invariant lattice and $T(X)=\langle10,20\rangle$. The chamber count and real orientation are separate checks.
2. Poincaré residue and duality, adjunction, Hodge theory including Lefschetz $(1,1)$, even unimodularity of K3 cohomology, the degree formula after resolving a rational map, and the real-locus self-intersection formula. I use the ordinary double point Picard–Lefschetz reflection and proper submersion with boundary.
3. Kodaira–Tate reduction, the canonical bundle formula for elliptic surfaces, Shioda–Tate, the height/discriminant and torsion formulas, the binary quartic invariants of a genus-one double cover, and the Shioda–Inose classification by **oriented** transcendental lattice. See [Schütt and Shioda, *Elliptic surfaces*](https://arxiv.org/abs/0907.0298), especially §§4, 6–7, 11 and 13. For the optional torsor observation only, I assume the K3 nef isotropic pencil theorem and [Keum's Jacobian lattice lemma, as stated in Lemma 3.2.5 here](https://math.bu.edu/people/jsweinst/HigherModularity.pdf#page=23).
4. The binomial residue expansion, Clausen's identity and the quadratic transformation, Gauss's AGM formula, the standard theta expressions for $j,E_4$, $k(i\sqrt2)=\sqrt2-1$, and the weight-four transformation law. For the cubic nome and inversion see [Berndt, Bhargava and Garvan, *Ramanujan's theories of elliptic functions to alternative bases*](https://qseries.org/fgarvan/papers/alternativebases.pdf), (1.7), Theorem 2.10, Corollary 3.4 and Theorem 4.2. [Doran and Malmendier, *Calabi–Yau manifolds realizing symplectically rigid monodromy tuples*](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805560544537026562-1805560544537026562-15aa9810c27784f120de4ad4781fab06.pdf#page=44) provide context for the family.
5. For a Gamma-function interpretation only, [Wan and Zucker, *Integrals of $K$ and $E$ from lattice sums*](https://carmamaths.org/resources/jon/LatticeSums/Ksums.pdf#page=14), (53), gives $K(k)=\sqrt{(2+\sqrt2)/(128\pi)}\,\Gamma(1/8)\Gamma(3/8)$. Thus the convention for $P_0$ used here amounts to $\Gamma(1/8)^2\Gamma(3/8)^2/(192\sqrt2\,\pi^3)$.
6. For the additional arithmetic check I use the existence of a finite-type locus of graphs with fixed Hilbert polynomial, extension of valuations under finite constant extensions, Hensel's lemma and the differential basis of an étale chart. I assume no bound on the field of definition or height of an isomorphism.
