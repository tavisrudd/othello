# C1439 · Junction masses and small-sample skewness ordinates as K3 periods

11 December 2026 · Research note (sub-agent verification of three sketched claims) · uncommitted

Status tags: **[P]** proved in this note · **[L]** imported from the literature (see §6) ·
**[C]** computed (script + hash in §5) · **[H]** heuristic / expected.

Notation: $p_k=\sum y_i^k$, $H_n=\{p_1=0\}\subset\mathbb R^n$, $f=p_3|_{H_n}$, $q=p_2|_{H_n}$,
$G=m_3/m_2^{3/2}$ (divisor $n$), $d_n=f_G(0)$, $\Omega_k$ = Euler-contracted volume form on a
$(k+1)$-dimensional space. $p_n(v)$ = density of $f$ on the unit sphere $S^{n-2}\subset H_n$
(uniform measure), so $G=\sqrt n\,f$ and $d_n=p_n(0)/\sqrt n$.

## 0. Verdicts

| Claim                                   | Verdict                                                                                                                                         |
|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| (4) Gibbs masses are K3 periods         | Correct for $d=3,4$, with exact normalizations and a nodal caveat (§1). Clean but soft; $d\ge5$ is not Calabi–Yau.                               |
| (5) $n=5$ is a K3 period                | Correct and sharper than sketched: $d_5$ is an absolute period over the whole real locus of Mukai's $S_5$ K3. $\rho=20$, $T=\operatorname{diag}(10,20)$. |
| (5) closed form                         | **New [C]:** $d_5=\dfrac{\Gamma(1/8)\Gamma(3/8)}{6\pi\,\Gamma(5/8)\Gamma(7/8)}$ to 92 digits; proved up to a factor in $\overline{\mathbb Q}^\times$. |
| (6) "$n=7$ Fano threefold, only 5,6 K3" | True for the varieties, misleading for the periods: $n=7,8,10$ still carry K3-type Hodge structures; $n=8,10$ are CM (§4).                       |

## 1. Claim 4: quartic Gibbs masses

**Radial reduction [P].** For a quartic form $Q\ge0$ on $\mathbb R^d$ with $e^{-Q}$ integrable,
$r^{d-1}dr=\tfrac14 s^{d/4-1}Q^{-d/4}ds$ with $s=r^4Q$ gives
\[
 \int_{\mathbb R^d}e^{-Q}=\frac{\Gamma(d/4)}4\int_{S^{d-1}}Q^{-d/4}\,d\theta
 =\frac{\Gamma(d/4)}2\int_{\mathbb{RP}^{d-1}}\frac{\Omega_{d-1}}{Q^{d/4}} .
\]
($d=4$: $\tfrac14\int_{S^3}Q^{-1}$, matching $\int_{S(U)}\mathcal Q^{-1}=4I$ in the conference-segre note.)

**$d=4$, $Q>0$ on $\mathbb R^4\setminus0$, $K=\{Q=0\}\subset\mathbf P^3$ smooth [P].** $\mathbb{RP}^3$ is a
closed 3-cycle in $\mathbf P^3\setminus K$. Gysin: $H^3(\mathbf P^3\setminus K)\cong H^2_{\rm prim}(K)(-1)$ by
residue, and the tube map $H_2(K,\mathbb Z)\to H_3(\mathbf P^3\setminus K,\mathbb Z)$ is onto with kernel
$\mathbb Zh$. So $[\mathbb{RP}^3]=\tau(\gamma)$, $\gamma\in H_2(K,\mathbb Z)/\mathbb Zh$, and
\[
 \int_{\mathbb R^4}e^{-Q}=\pi\Bigl|\int_\gamma\omega_K\Bigr|,\qquad \omega_K=\operatorname{Res}_K\frac{\Omega_3}{Q}.
\]
A genuine absolute period of the holomorphic 2-form (the $2\pi i$ of the tube times the $\tfrac12$ above).

**$d=4$ with real zeros [P, sketch level].** This is the conference case: $Q\ge0$ vanishes on five real lines,
each a node of $K$ at a real point with $Q\sim x_1^2+x_2^2+x_3^2$ locally. The integrand is $\sim d^3x/|x|^2$,
integrable, but $\mathbb{RP}^3$ meets $K$. Locally the real $S^2$ is the vanishing cycle in the Milnor fibre;
$H_2(S^5\setminus\text{link})=\operatorname{coker}(h-1)=\mathbb Z/2$ (monodromy $-1$ on the vanishing
cycle), so $2[S^2]$ bounds in the local complement and the bounding chain can be taken homothetic, with
integral $O(\varepsilon)$. Hence $\mathbb{RP}^3$ is replaced by a closed cycle with $\tfrac12\mathbb Z$
coefficients in $\mathbf P^3\setminus K$; the tube map from $H_2(K_{\rm reg})$ is still onto
($H_3(\mathbf P^3\setminus\text{points})=0$), and $\operatorname{Res}\Omega_3/Q$ extends holomorphically to
the minimal resolution $\tilde K$. So the mass is $\pi|\int_\gamma\omega_{\tilde K}|$ with
$\gamma\in H_2(\tilde K,\tfrac12\mathbb Z)$: still an absolute period of the resolved K3. The half-integers
are the "each node contributes $1/2$" of `papers/skewness-k3`. This is the mechanism already used there;
nothing new for order ten.

**$d=3$, $Q>0$ [P].** Let $K=\{w^4=Q(x)\}\subset\mathbf P^3$ (smooth quartic K3 when the plane quartic is
smooth; $\mu_4$ acts by $w\mapsto iw$, $\omega_K=\operatorname{Res}\Omega_3/(w^4-Q)=\pm\Omega_2/(4w^3)$ has
eigenvalue $i$; these are Kondo's K3s of genus-3 curves, generic $\rho=8$). The real points with
$w=Q^{1/4}>0$ form a 2-sphere $K(\mathbb R)\cong S^2$, and
\[
 \int_{\mathbb R^3}e^{-Q}=\Gamma(3/4)\int_{K(\mathbb R)}|\omega_K| .
\]
No tube and no residue: the mass is the period over the real sphere. If $Q$ has isolated real zeros
(acnodes of the curve), $K$ acquires $A_3$ points on $K(\mathbb R)$; the closure of the real sphere in the
resolution closes up inside the exceptional trees, where $\omega$ vanishes, so the statement survives on
$\tilde K$.

**General $d$ [P for the Hodge bookkeeping].** $d\equiv0\pmod4$: period of
$H^{d-2}_{\rm prim}(\{Q=0\}\subset\mathbf P^{d-1})$ with pole order $d/4$, i.e. Hodge type
$(d-1-d/4,\,d/4-1)$. Otherwise use the cyclic quartic $Z=\{w^4=Q\}\subset\mathbf P^d$ (dimension $d-1$,
$K_Z=\mathcal O(3-d)$): the integrand is $\operatorname{Res}\,w^a\Omega_{d+1}/(w^4-Q)^k$,
$k=\lceil(d+1)/4\rceil$, $a=4k-d-1$, of type $(d-k,k-1)$ in a fixed $\mu_4$-eigenspace, and it spans that
eigenspace's first Hodge piece. Calabi–Yau exactly for $d=3,4$. Fano with $h^{\rm top,0}=0$ for $d\ge5$:
$d=5,6$ give level-2 pieces of quartic 4-/5-folds with large eigen-Hodge numbers (e.g. $d=5$:
$(1,45,15)$ in the eigenspace); $d=7,8$ land on quartic sixfolds, whose $h^{5,1}=1$ (K3-type level, but
large $h^{4,2}$). No finiteness or CM is expected beyond what symmetry forces.

**Worth stating?** As a remark, yes: "a quartic Gibbs mass in three or four soft directions is $\Gamma(3/4)$
resp. $\pi$ times a period of a K3 surface; for $d=3$ over its real sphere, for $d=4$ over a tube class".
It is a formal consequence of the Mellin step plus Griffiths residues, so it is not a theorem to headline;
its value is as the organizing sentence for the order-ten constant and for §2.

## 2. Claim 5: five observations

### 2.1 Reduction [P]

$d_n=\dfrac1{\sqrt n\,|S^{n-2}|}\displaystyle\int_{L_n}\frac{d\mathcal H^{n-3}}{|\nabla_Sf|}$,
$L_n=\{f=0\}\cap S^{n-2}$, and on the sphere $d\mathcal H^{n-3}/|\nabla_Sf|=|\operatorname{Res}_{f=0}\,
\Omega_{n-2}/(f\,q^{(n-4)/2})|$ (degree count $n-1=3+2\cdot\frac{n-4}2$). The exponent in the sketch is right.

Critical points of $f$ on $S^{n-2}$ have two coordinate values $a$ ($k$ times), $b$ ($n-k$ times) with
$ka+(n-k)b=0$; then $f=0$ forces $n=2k$. So for odd $n$ zero is a regular value, $L_n$ is a closed
real-analytic hypersurface and $f_G$ is real-analytic near 0. Confirmed.

### 2.2 The K3 and the real cycle [P], identification [L]

For $n=5$ put $X=\{p_1=p_3=0,\ w^2=p_2\}\subset\mathbf P^5_{(y_1..y_5,w)}$, a smooth $(2,3)$ complete
intersection in $\mathbf P^4$, the double cover of the Clebsch diagonal surface $Cl$ branched along Bring's
curve $\{q=0\}$; $K_X=\pi^*(K_{Cl}+H)=0$. With $x_6=iw$ this is **Mukai's $S_5$ example**
$\sum_1^5x_i=\sum_1^6x_i^2=\sum_1^5x_i^3=0$. Pre-empted geometry: Mukai 1988; Frantzen Example 3.13 and
Proposition 3.14 (explicitly the double cover of the Clebsch surface branched in $\{\sum y_i^2=0\}$, unique
with $S_5\times C_2$ and cubic quotient); Brandhorst–Hashimoto case 70a.

- **Real cycle.** $q>0$ on real points, so $X(\mathbb R)=\{(y,w): f=0,\ q=w^2\}/\mathbb R^*\cong L_5$
  (normalize $w=1$). $Cl(\mathbb R)\cong\#^7\mathbb{RP}^2$ (27 real lines) is non-orientable and
  $L_5\subset S^3$ is orientable, so $L_5$ is its connected orientation cover: one closed surface of genus 6.
  With $\eta=\operatorname{Res}_{f=0}\Omega_3/(f\,w)$ (twice the standard holomorphic 2-form, defined over
  $\mathbb Q$, real and nowhere zero on $X(\mathbb R)$):
  \[
   \boxed{d_5=\frac1{2\pi^2\sqrt5}\Bigl|\int_{X(\mathbb R)}\eta\Bigr|}
  \]
  An absolute period over a single integral class. Unlike $n=6$ there is no tube, node, or pole on the
  real domain; the K3 is the *domain* here, the *pole surface* there.
- **Symplectic action.** $\sigma^*\eta=\operatorname{sgn}(\sigma)\eta$ and $\iota^*\eta=-\eta$
  ($\iota:w\mapsto-w$). So plain $S_5$ is not symplectic, $A_5$ is, and the twisted copy
  $G_s=\{\sigma\iota^{[\sigma\text{ odd}]}\}\cong S_5$ is. $\operatorname{Aut}\supseteq S_5\times\mu_2$.
- **$\rho(X)=20$ [P], following conference-segre §5.** Fixed points of $G_s$ in the model, by cycle type
  (class size): $2\,1^3$ (10): 6 on $\{y_1=y_2,w=0\}$ + 2 on the $(-1)$-line $=8$; $2^2 1$ (15): $6+2=8$;
  $3\,1^2$ (20): 6; $3\,2$ (20): 2; $4\,1$ (30): $2+1+1=4$; $5$ (24): 4. Lefschetz average
  $(24+80+120+120+40+120+96)/120=5$, so $\operatorname{rk}H^2(X)^{G_s}=3$ and $\rho=20$.
- **Transcendental lattice [L].** Brandhorst–Hashimoto §6.4, case 70a, model (6.5):
  $T_X=\operatorname{diag}(10,20)$, invariant polarization of degree 6. Discriminant $-200$, CM field
  $\mathbb Q(\sqrt{-2})$. Not re-derived here.
- **Independent arithmetic check [C].** Twisted point counts (§5) give the Frobenius trace $a_p$ on $T_X$
  for $7\le p<100$: $a_p=0$ exactly for $p\equiv5,7\pmod 8$, and $|a_p|=2|x^2-2y^2|$ for $p=x^2+2y^2$,
  i.e. the weight-3 CM newform of level 8 up to a quadratic twist.

### 2.3 Value [C] and closed form

One-step recurrence [P] (Geary's, in spherical form). Split $H_n=H_{n-1}\oplus\mathbb R$ by the Helmert
coordinate; with $\tau=\tan\alpha$,
\[
 p_n(v)=c_n\int_{-\pi/2}^{\pi/2}\cos^{n-6}\!\alpha\;p_{n-1}\!\Bigl(v\sec^3\alpha+\tfrac{3\tau-(n-2)\tau^3}{\sqrt{n(n-1)}}\Bigr)d\alpha,
 \qquad c_n=\frac{\Gamma(\frac{n-1}2)}{\sqrt\pi\,\Gamma(\frac{n-2}2)} .
\]
For $n=4$, $f=3u_1u_2u_3$ in orthonormal coordinates $u_1=(y_1+y_2-y_3-y_4)/2$ etc., and
\[
 p_4(v)=\frac{2K(k)}{3\pi\sqrt{(t_3-t_1)t_2}},\quad k'^2=\frac{t_1(t_3-t_2)}{(t_3-t_1)t_2},\quad
 t_1<t_2<1<t_3\ \text{roots of}\ t(1-t)^2=\tfrac49v^2 .
\]
Hence $d_5=\dfrac4{\pi\sqrt5}\displaystyle\int_0^{\sqrt{5/3}}p_4\!\Bigl(\tfrac{3\tau(1-\tau^2)}{\sqrt{20}}\Bigr)\frac{d\tau}{\sqrt{1+\tau^2}}$,
a one-dimensional integral of a complete elliptic integral (the elliptic fibration of $X$ over the Helmert
pencil). Tanh–sinh at 100 digits:
\[
 d_5=0.60611519636461980049318590285510081714701819972813681892427601455814909874\ldots
\]
Checks [C]: the recurrence gives $\int p_5=1.000000$ and $E f^2=0.075000$ (exact $6(n-2)/((n+1)(n+3))/n$);
one more step reproduces $d_6=0.68904$ vs released $0.68910$ (coarse grid); Monte Carlo
($4\cdot10^8$ samples) $0.60636\pm0.00019$ and $0.60627\pm0.00012$ for windows $0.02$, $0.05$ (same
samples, both $1.3\sigma$ high).

**Closed form.**
\[
 \boxed{d_5\overset{?}{=}\frac{\Gamma(\frac18)\Gamma(\frac38)}{6\pi\,\Gamma(\frac58)\Gamma(\frac78)}
 =\frac{\Gamma(\frac18)^2\Gamma(\frac38)^2}{12\sqrt2\,\pi^3}
 =\frac{16(\sqrt2-1)}{3\pi^2}\,K(\sqrt2-1)^2}
\]
- **[C]** agreement to 92 digits (difference $10^{-93}$ at working precision 100).
- **[C]** a blind search over all fundamental discriminants $-D$, $D<1300$, powers $\pi^{-3..3}$ and
  $m$-th powers $m\mid24$ with rational height $\le10^9$ returns this single hit ($D=8$).
- **[P modulo standard theorems, not written out]** $d_5\in\overline{\mathbb Q}^\times\cdot
  \pi^{-1}\Gamma(\frac18)\Gamma(\frac38)/(\Gamma(\frac58)\Gamma(\frac78))$: $X$ and $\eta$ are defined over
  $\mathbb Q$, $[X(\mathbb R)]$ is integral with nonzero period, $\rho=20$ with CM field
  $\mathbb Q(\sqrt{-2})$, and periods of a singular K3 are algebraic multiples of the square of the
  Chowla–Selberg period (Shioda–Inose). The factor $1/6$ is numerical only.
- A proof of the constant would follow `papers/skewness-k3`: class of $[X(\mathbb R)]$ in $T_X^*$, elliptic
  comparison, certified interval. The cycle step is easier (no tube); the elliptic comparison is new work.

## 3. $n=4$ and $n=3$ [P], constants [C]

$n=4$: $f=-3(y_1+y_2)(y_1+y_3)(y_2+y_3)$, three real lines; the residue form lives on a triangle of
$\mathbf P^1$s, the density has a logarithmic pole, $p_4(v)=\pi^{-1}\ln(3/|v|)+o(1)$ (constant $\ln3$
numerical, 12 digits), so $f_G(x)=\frac1{2\pi}\ln(6/|x|)+o(1)$ and $d_4=\infty$ (McKay's case). $n=3$:
$d_3=\sqrt2/\pi$ (Fisher's arcsine law).

## 4. Claim 6 and the whole ladder

**As stated [P].** The pole locus $\{p_1=p_2=p_3=0\}\subset\mathbf P^{n-1}$ is a $(2,3)$ complete
intersection in $\mathbf P^{n-2}$ with $K=\mathcal O(6-n)$: K3 at $n=6$, Fano threefold at $n=7$, Fano
fourfold at $n=8$. True.

**But for odd $n$ the pole locus is the wrong object [P].** The exponent is half-integral and the integrand
is single-valued on $Y_n=\{p_1=p_3=0,\ w^2=p_2\}\subset\mathbf P^{n-1}$, a $(2,3)$ complete intersection
of dimension $n-3$ with $K=\mathcal O(5-n)$; the real domain is $Y_n(\mathbb R)\cong L_n$, disjoint from
the pole divisor $\{w=0\}$. $n=5$: K3. $n=7$: Fano fourfold of index 2, the form has a pole of order 2 on
$\{w=0\}$ with zero residue, so $d_7$ is a period of $F^3H^4(Y_7)$.

**Isotypic Hodge numbers [P by the Cayley-trick Jacobian ring, hand computation].** The integrand
transforms by $\chi=\operatorname{sgn}$ (times $-1$ under $\iota$ for odd $n$). With
$F=\lambda_1f+\lambda_2g$, $g=w^2-q$ (odd) or $q$ (even), the $\chi$-part of $H^{\dim-j,j}_{\rm prim}$ is
the $S_n\times\langle\iota\rangle$-invariant part of $R_{(j,\,5-N-1)}$; invariants are polynomials in
$p_4,p_5,\dots$ (and $w^2$) modulo $f,g$ and the relations from the equivariant vector fields
$E,\ w\partial_w,\ \nabla p_3,\ \nabla p_4,\dots$

| $n$ | variety                                | weight | $\chi$-isotypic Hodge numbers | Frobenius evidence [C]                                                                 |
|-----|----------------------------------------|--------|-------------------------------|----------------------------------------------------------------------------------------|
| 5   | K3 $X$ (Mukai $S_5$)                   | 2      | $(1,0,1)$                     | CM $\mathbb Q(\sqrt{-2})$, all $p<100$                                                 |
| 6   | K3 $S$ (Mukai $A_6$), pole surface     | 2      | $(1,0,1)$                     | CM $\mathbb Q(\sqrt{-30})$, all $p<100$ (agrees with $\operatorname{diag}(6,20)$)      |
| 7   | Fano 4-fold $Y_7$ (double cover)       | 4      | $(1,1,1)$                     | rank 3, **not CM**: $\operatorname{ad}^0$ of a $GL_2$-type motive, twisted by $\chi_{-7}$ |
| 8   | Fano 4-fold $B_8$, pole locus          | 4      | $(1,0,1)$                     | **CM $\mathbb Q(\sqrt{-35})$**, trace $=p\,c_p$, all $p<100$                           |
| 9   | Fano 6-fold $Y_9$                      | 6      | $(2,\ast,2)$                  | trace $=p^2t_p$, not K3-type                                                           |
| 10  | Fano 6-fold $B_{10}$                   | 6      | $(1,0,1)$                     | **CM $\mathbb Q(\sqrt{-42})$**, trace $=p^2c_p$, $p<62$                                |
| 11+ | —                                      | —      | integrand not in the first Hodge piece ($\lambda_1^2$ sits lower) | $n=12$: trace only divisible by $p^2$                 |

Details of the evidence. "CM" means: $c_p=0$ exactly at the inert primes and $4p^2-c_p^2=D\cdot\square$ at
every split prime tested. For $n=7$, $t_p=\operatorname{tr}/p$ satisfies: $m_p=p+\bigl(\tfrac p7\bigr)t_p$
is positive, never $0$, and its squarefree part lies in $\{1,2,3,5,6,10,15,30\}$ for all 21 primes
$11\le p<100$ (the other sign fails at once). That is the signature of
$t_p=\chi_{-7}(p)(|a_p|^2-p)$ with $a_p\in\mathbb Z\sqrt{\text{divisor of }30}$: a non-CM weight-2 system
with inner twists (a $\mathbb Q$-curve over a multiquadratic field, or a quaternionic surface).

**Sharpened claim 6.** K3 *surfaces* occur only for $n=5,6$. K3-type *periods* persist to $n=7,8,10$:
[H] $d_8$ and $d_{10}$ should be Chowla–Selberg products for $\mathbb Q(\sqrt{-35})$, $\mathbb Q(\sqrt{-42})$
(subject to the $n=6$-style analysis of the real cycle through the balanced nodes and the order of the
pole), and [H] $d_7$ should be a quadratic expression in the periods of one elliptic curve (or QM surface),
not a Gamma product. $n=9$ and $n\ge11$ leave K3 type.

## 5. Computations and replay

All under `notes/C1439/junction-k3/`, run from that directory. Tools: mpmath/numpy/scipy/sympy via `uv`.
Ergodis was not used and its ability to express these quadratures and character sums was not assessed;
that is a gap against the workspace computation rule, to be closed if any of this becomes paper-facing.
Nothing here is committed, and no independent replay by a second party exists.

```
uv run --with mpmath python d5_quad.py 100 > d5_quad.out
uv run --with mpmath --with sympy python cs_fit.py > cs_fit.out
taskset -c 0-2,4-14,16-23 uv run --with numpy --with scipy --with mpmath python d5_checks.py   # ~4 min; d5_checks.out = its result lines
uv run --with numpy --with sympy python frob_isotypic.py 100 > frob_isotypic.out
uv run --with numpy --with sympy python frob_higher.py > frob_higher.out
```
SHA-256 at the time of writing:
```
8a3574414ab39cd0c45e2e27355752a04777e218c3ca2699355de9d7f4e1e0b2  cs_fit.py
0d350aeb7d05c3dddce85463507531c6a594b99eab569d5dc47979602fd5a07a  d5_checks.py
f7fad1ec32ad2e59b39c707060dfbdcd82fd83d10ba03e10029933a78e308d63  d5_quad.py
92b0c850644be01d7449b2224dc8e76ace2022e025aa314017519290b7e5cd30  frob_higher.py
9a7a559885089270794fed1556811a60131182ab2149aa779e731cd1e6a15c4f  frob_isotypic.py
b1bb13fe27aaa66c98f94eff3053ce9d88adb585f8abede866a61a4128d61bf9  cs_fit.out
5f211f622c67b3ccc8ab21a61d4a25e7ac52111f22919ab9bc3b9f5cfc4824a2  d5_checks.out
048f97c610b723853ec457a7159fdc68d4e34ef8d80f619284203a53d38e1016  d5_quad.out
7f4c5dcc39e0774ff4694b9e9d2a97c7a72c1130bb99530dee84a0f8918c9fc8  frob_higher.out
f86e3da7385d495d0cb4ddc49217a21eab29a1757f0195d9b6aece76cd6f4e7b  frob_isotypic.out
```
Method of `frob_isotypic.py`: a point fixed by
$\sigma^{-1}\mathrm{Frob}_p$ is a tuple $z_c\in\mathbb F_{p^c}$ over the cycles of $\sigma$ with power sums
replaced by traces; the counts come from cubic exponential sums whose $L$-function has degree 2, so all
$\mathbb F_{p^c}$-sums follow from brute-force sums over $\mathbb F_p$ and $\mathbb F_{p^2}$. Validation: the
$n=5$ and $n=6$ rows reproduce the two known lattices' CM fields.

Negative results, exact domain: `cs_fit.py` found no second representation for $D<1300$ within the stated
exponent and height box. No high-precision value of $d_7,d_8,d_{10}$ was computed.

## 6. Literature consulted (2026-12-11, all partial reads)

Lit-cache README read; cache queried by `list` (only `arXiv:0904.0072` relevant, already cited). New PDFs
were fetched to the session tool-results directory and **not** added to the cache.

1. Brandhorst–Hashimoto, *Extensions of maximal symplectic actions on K3 surfaces*,
   `https://arxiv.org/pdf/1910.05952` (SHA-256 `4edd12e18c9ee11b49a28f6f8a985ce70d1c3934a33854aa380abf471c72bde4`). Read: Table 1 row 70, §6.4 in full.
   Source of $T_X=\operatorname{diag}(10,20)$ for model (6.5). **Pre-empts** the lattice and $\rho$.
2. Frantzen, *Classification of K3-surfaces with involution and maximal symplectic symmetry*,
   `https://arxiv.org/pdf/0906.1867` (SHA-256 `8a009d9fcdcec0a66494829339cf6da7f7c3de6fbe39411f7904a0a980b09a7d`). Read: Example 3.13, Proposition 3.14.
   **Pre-empts** "double cover of the Clebsch surface = Mukai's $S_5$ K3". Bring's curve is not named.
3. Lawford, *Exact finite-sample geometry of the Jarque–Bera statistic*, arXiv:2609.29976
   (`https://arxiv.org/pdf/2609.29976`, SHA-256 `23469c802029574a20cd16b40a9853a3cdaf3278a8b26e94b9cb362aa75ec63a`). Read: abstract, Proposition 3,
   Corollary 2, keyword scan. Gives the joint skewness–kurtosis density at $n=5$ as one complete elliptic
   integral and recovers McKay at $n=4$. Adjacent and recent; keyword scan finds no central ordinate, no
   Gamma value, no K3. Needs a full read before any novelty sentence.
4. Web searches (three queries: Brandhorst–Hashimoto $S_5$ table; Clebsch/Bring K3 double cover; closed
   form of $\sqrt{b_1}$ density at zero for $n=5$). No hit for the closed form of $d_5$. Nakagawa–
   Hashiguchi–Ono (arXiv:2103.11712) state that exact densities are known only for $n=3,4$ (search
   snippet, not read).
5. Not searched: "Gibbs/Laplace masses as periods" beyond the above; the general statement in §1 is
   standard residue theory and is presented without a novelty claim.

No priority verdict is made. The closed form for $d_5$ was not found in the bounded search.

## 7. Mystery ledger

1. **Open.** Why is the algebraic factor in $d_5$ exactly the rational $1/6$? Gate: cycle class of
   $[X(\mathbb R)]$ in $T_X^*$ and an elliptic comparison, as in `papers/skewness-k3`.
2. **Open (minor).** The $n=4$ constant $\ln3$ in $p_4(v)=\pi^{-1}\ln(3/|v|)+o(1)$ is numerical (12 digits);
   it should drop out of the $k'\to0$ expansion of $K$. ($\tau_{\max}=\sqrt{5/3}$ is elementary.)
3. **Open.** The CM fields $-8,-120,-35,-168$ for $n=5,6,8,10$ show no visible law in $n$. Gate:
   transcendental lattices of the $n=8,10$ pieces.
4. **Open.** Why does every even $n\le10$ give a rank-2 piece while $n=7$ keeps a $(2,2)$ class
   (it comes from $w$)? Is the $n=7$ rank-2 system a known newform? Gate: level/character identification
   from the $t_p$ list in `frob_isotypic.out`.
5. **Open.** Do $d_8,d_{10}$ really reduce to the CM piece? At $n=6$ the nodes cost a separate argument;
   at $n=8$ the pole has order 2. Gate: 15+ digits of $d_8$ (not available; nested recurrence is too slow,
   an Airy–Fourier double integral decays like $|s|^{-2}$).
6. **Settled.** Regularity of zero for odd $n$; the exponent; connectedness and genus of the real cycle;
   which $S_5$ is symplectic; $\rho(X)=20$.
7. **Settled.** The $d=4$ nodal case is still an absolute period with half-integral class.

## 8. Recommended next steps

1. **Card, lane `clebsch`** (Clebsch surface/Bring curve; highest EV): prove
   $d_5=\Gamma(\frac18)\Gamma(\frac38)/(6\pi\Gamma(\frac58)\Gamma(\frac78))$; natural companion to
   `papers/skewness-k3`. Start with a full read of Lawford and a literature audit.
2. **Card, lane `cubic-threefolds`**: the ladder $n=7,8,10$ — certify the Jacobian-ring counts by machine,
   identify the $n=7$ form and the $n=8,10$ lattices, obtain $d_8$ numerically and test
   $\mathbb Q(\sqrt{-35})$.
3. **No card** for claim 4 on its own; fold the $d=3,4$ remark into `conference-networks` only if a paper
   there wants the sentence.
