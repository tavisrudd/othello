# C1445 · A differential equation and the full normal-sample skewness law

11 December 2026 · cubic-threefolds · research, separate from the published scope of `skewness-k3`

## 1. Result

Take independent observations from a common nondegenerate normal law. Let $T=m_3/m_2^{3/2}$ use divisor $n$ in both central sample moments. Denote its probability density by $f$. For six observations put
\[
 a=1/\sqrt2,\qquad b=4/\sqrt5,\qquad
 A=t(t^2-a^2)(t^2-b^2),\qquad B=(35t^3-40t)/9.
\]
The main reconstruction theorem is in Section 6. It starts at the maximum and determines the sampling law for every $n\ge3$ by a fixed-size system, including the exact real corrections across all internal singularities. Sections 1–5 give the particularly small six-sample equation. Section 7 identifies a Shimura equation at five. The following statements are working theorems. They require no numerical fitting. Priority is separate.

1. The continuous even density is supported on $[-b,b]$. On the **whole line in distributions**, $g=f'$ satisfies
\[
 \boxed{\quad Lg=(Ag')'+Bg=0.\quad}
\]
On each open positive interval separated by $a$, the minimal orders over $\mathbf C(t)$ are two for $g$ and three for $f$.
2. Let $U_0,U_b$ solve $LU=0$, analytic at their indicated points, normalized there to one. Continue each toward $a$. Define
\[
 H(t)=\begin{cases}
  5U_0(t)/12&0<t<a,\\
  5U_b(t)/36&a<t<b.
 \end{cases}
\]
For $0\le t\le b$ the exact density and distribution function are
\[
 \boxed{ f(t)=\int_t^b H(s)\,ds,\qquad
 \Pr(T\le t)=1-\int_t^b(s-t)H(s)\,ds .}
\]
Use evenness for the density, reflection for the CDF and constant CDF tails. The integrals split at $a$ if necessary. Both analytic solutions are fixed by their normalization alone. Section 5 gives the connection at the middle singularity and a single real Gauss hypergeometric formula for $H$ in (8).
3. The complete list of finite singularities of the density is $0,\pm a,\pm b$. The slopes on the positive side at $0$ and from the interior at $b$ are $-5/12$ and $-5/36$. At $a$ we have
\[
 g(a+x)=\frac{5}{9\pi}\log|x|+C+O(|x|\log(1/|x|)).
\]
The constant $C$ is the same on the two sides. In particular there is a genuine logarithmic singularity of the derivative.
4. The Gamma value in `skewness-k3` now becomes an integral identity
\[
 \frac5{12}\int_0^a U_0+\frac5{36}\int_a^b U_b
 =d=\frac1{\sqrt{640}}\left(\prod_{j=1}^{119}
 \Gamma(j/120)^{(\frac{-120}{j})}\right)^{1/4}.
\]
The left side determines the ordinate independently. Only its identification with the right side uses the earlier K3 theorem and its certificate. Equivalently on $[0,a]$ start at $d$ and integrate $-5U_0/12$. This gives an exact connection value at $a$ without a fitting constant.

The calculation uses elementary symmetric functions and integration by parts. It does not need a rank assertion about the entire cohomology of a projective family.

## 2. A closed system in every sample size

Write $X$ for the centered observations divided by their empirical standard deviation with divisor $n$. Rotational invariance on the centered hyperplane makes $X$ uniform on
\[
 \sum X_i=0,\qquad\sum X_i^2=n,\qquad T=\sum X_i^3/n .
\]
The third identity defines the statistic on the sphere. For $n\ge3$ let $e_j$ be the elementary symmetric functions and $M_j$ the signed pushforwards of $e_j$ times normalized spherical volume under $T$. Set $D=d/dt$. Then
\[
 M_0=f,\quad M_1=0,\quad M_2=-nf/2,\quad M_3=ntf/3,\quad M_{n+1}=0.
\]
All equalities with derivatives in this section are distributional. For $3\le j\le n$,
\[
 \boxed{3D\{(j+1)M_{j+1}+(n-j+1)M_{j-1}+jtM_j\}
 =(n-j+2)(n-j+1)M_{j-2}+j(j+n-3)M_j.} \tag{1}
\]

Indeed, for the spherical Laplacian and gradients,
\[
 n\Delta_S e_j=-(n-j+2)(n-j+1)e_{j-2}-j(j+n-3)e_j ,
\]
\[
 n\langle\nabla_S T,\nabla_S e_j\rangle
 =-3\{(j+1)e_{j+1}+(n-j+1)e_{j-1}+jTe_j\}.
\]
The ambient Laplacian annihilates each multiaffine polynomial. Remove the direction $\mathbf1/\sqrt n$ twice and then the radial part of the Laplacian of a degree-$j$ homogeneous function in dimension $n-1$. For the second identity project $(3/n)(X_i^2)$, subtracting $(3/n)(1+TX_i)$ componentwise. Use
$\sum_i X_i^2\partial_i e_j=e_1 e_j-(j+1)e_{j+1}$ by collecting monomials. Integrate the divergence of $\phi(T)\nabla_S e_j$ against the volume for any smooth compactly supported test function $\phi$. This proves (1), including at critical values.

Put $Q_j=D^{j-3}M_j$ for $j\ge3$. In formulas containing $Q_2''$ use $M_2'$ and take $Q_1''=0$. Apply $D^{j-3}$ to (1) to obtain
\[
 3(j+1)Q_{j+1}
 =(n-j+2)(n-j+1)Q_{j-2}''
 -3(n-j+1)Q_{j-1}''
 +j(n-2j+3)Q_j-3jtQ_j'. \tag{2}
\]
The final equation is $Q_{n+1}=0$. No division by a discriminant or choice of integration constants occurs.

## 3. Six observations and the drop in order

For $n=6$, substituting $M_3=2tf$ into (2) gives
\[
\begin{aligned}
 Q_4&=(3-3t^2/2)g,\\
 15Q_5&=(30t^2-60)g+(18t^3-54t)g',\\
 18Q_6&=(62-70t^2)g+(180t-90t^3)g'
                 +(-18+63t^2-18t^4)g''.
\end{aligned}
\]
For example $15Q_5=-72g-18tg'+4Q_4-12tQ_4'$ and
$18Q_6=12(tf)''-5Q_5-6Q_4''-15tQ_5'$.
Use **two** derivatives of (1) at $j=6$. The coefficient of $M_6''$ cancels because $18\cdot3=54$. Thus
\[
 0=18tQ_6+3Q_5'-2Q_4'=-18\{Ag''+A'g'+Bg\}.
\]
The two cancellations have different origins. The first row of (1) loses its undifferentiated $f$ term only at six, among $n\ge3$. The last row at six saves a derivative. Both are needed for this reduction. As a separate check, testing the result against $t^m$ gives for even $m\ge0$, $\mu_m=E[T^m]$,
\[
 (m+3)\{m(m+4)+35/9\}\mu_{m+2}
 =(m+1)\{37m(m+2)/10+40/9\}\mu_m
 -\tfrac85 m^2(m-1)\mu_{m-2}. \tag{3}
\]
Omit the last term at zero. Indeed $(L t^m)'$ integrates to zero against $f$ by formal self-adjointness, using a cutoff equal to one near the support. From $\mu_0=1$ we get $\mu_2=8/21$ and $\mu_4=2048/5005$. All odd moments vanish. Compact support and polynomial approximation give uniqueness of the probability measure from (3) alone.

Independently, for $Y$ a centered Gaussian vector with covariance $I-J/n$, $J$ the all-ones matrix, $\sum Y_i^3=\|Y\|^3 T/\sqrt n$. Gaussian pairings give
$E(\sum Y_i^3)^2=6\sum_{ij}(\delta_{ij}-1/n)^3=6(n-1)(n-2)/n$,
since the other term is a constant times the sum of all covariances. Division by $E\|Y\|^6=(n-1)(n+1)(n+3)$ and multiplication by $n$ give the same variance at six.

## 4. Critical points, measure factors and matching

On the **unit** centered sphere in $y=X/\sqrt n$ the statistic is $\sqrt n\sum y_i^3$. Stationarity gives two distinct coordinate values. For $k$ positive entries the corresponding values of $X_i$ are
$r=\sqrt{(n-k)/k}$ and $s=-1/r$. Their difference is $n/\sqrt{k(n-k)}$, and
\[
 t_k=r+s=\frac{n-2k}{\sqrt{k(n-k)}} .
\]
There are $\binom nk$ such points. Tangent vectors have zero sum separately in each block. Subtracting the radial Lagrange multiplier $3t_k$ from the ambient Hessian $6\operatorname{diag}(X_i)$ gives the Morse normal form, with a coordinate change tangent to the identity,
\[
 T-t_k=c_k(|u|^2-|v|^2),\quad
 c_k=\frac{3n}{2\sqrt{k(n-k)}},\quad
 \dim u=k-1,\quad\dim v=n-k-1.
\]
The compact sphere is connected. These are all critical points, the support is $[t_{n-1},t_1]$, and the regular levels give smooth densities by submersion charts. Critical levels have zero probability. For $n=6$ the sphere area is $S=8\pi^2/3$.

* At $b$, all four directions decrease. Compactness localizes the entire upper tail to the six maxima. Squared radius integration gives $f(b-x)=6\pi^2 x/(S c_1^2)+O(x^2)$ for $x>0$. Here $c_1=9/\sqrt5$.
* At zero, set $U=c_3|u|^2,V=c_3|v|^2$. Each of the twenty points contributes a weight with constant term $\pi^2/(S c_3^2)$ times $dU\,dV$ where $c_3=3$. Integrating at $U=x+V$ from $V=\max(0,-x)$ gives a jump $-20\pi^2/(9S)=-5/6$ in the derivative. Reflection yields the claimed one-sided slopes.
* At $a$, the dimensions are one and three. Set $U=c_2|u|^2,V=c_2|v|^2$ with $c_2=9/(2\sqrt2)$. For each of the fifteen points, integrate
\[
 \frac{2\pi}{Sc_2^2}\int_{\max(0,-x)}^R
 \sqrt{\frac V{V+x}}\, W(V+x,V)\,dV,\qquad x=t-a,
\]
modulo a smooth contribution. Here $R>0$ is small, $W(0,0)=1$, and the angularly averaged Jacobian is analytic at the origin since odd terms disappear. An analytic Morse chart exists by nondegeneracy. Fixing the upper cutoff affects only regular levels. The constant part has primitive
\[
 \sqrt{V(V+x)}-x\log(\sqrt V+\sqrt{V+x}).
\]
Its lower endpoint value is $-x\log|x|/2$ on **both** sides. The upper endpoint is analytic. The remainder gives a $C^1$ contribution. Indeed on either side use the smaller squared radius as integration variable $z$, so the two arguments are $z$ and $z+|x|$. The factor $W-1$ is $O(z+|x|)$ and its first derivatives are bounded. Differentiating the integrand is bounded by a constant times $1+z^{-1/2}$ uniformly for small $|x|$. The two derivative limits agree by the change of variable, since the difference is an integral of a total derivative with zero lower boundary and the upper shift cancels the upper boundary. This gives log coefficient $15\pi/(Sc_2^2)=5/(9\pi)$ and a common finite part.

These computations give local absolute continuity of $f$, including at the joins. They also fix the regular solution at each outer end of the two positive intervals. Integrating from the upper endpoint and then applying Fubini proves the two formulas in Section 1.

## 5. Explicit connection, computation by series and minimal order

All five finite roots of $A$ are simple. The indicial equation at each is a nonzero multiple of $\rho^2=0$. An analytic solution normalized at the root $r$ is unique. In fact, writing
$A(r+x)=\sum_{i=1}^5 A_i x^i$, $B(r+x)=\sum_{i=0}^3 B_i x^i$ and $U_r=\sum_{m\ge0}u_m x^m$, take $u_0=1$, negative indices zero and
\[
 A_1 m^2u_m=-m\sum_{i=2}^5 A_i(m+1-i)u_{m+1-i}
             -\sum_{i=0}^3 B_i u_{m-1-i}\qquad(m\ge1).
\]
The Frobenius series reaches the nearest other root, hence covers each open interval from its indicated end. A second solution is given locally by reduction of order using $U_r\int dx/(A U_r^2)$. At $a$ normalize the logarithmic solution as
\[
 V_a(a+x)=U_a(a+x)\left(\log|x|+
 \int_0^x\left\{\frac{A'(a)}{A(a+v)U_a(a+v)^2}-\frac1v\right\}dv\right).
\]
The integrand is regular. Section 4 upgrades to a full connection of germs
\[
 -\frac5{12}U_0=C U_a+\frac5{9\pi}V_a\quad(x<0),\qquad
 -\frac5{36}U_b=C U_a+\frac5{9\pi}V_a\quad(x>0).
\]
Thus the two are real parts of a single continued complex solution with the same analytic part. Equivalently $C$ is the limit of the left or right expression after subtracting $5\log|x|/(9\pi)$. It can be evaluated without taking a singular limit. With $[u,v]=A(uv'-u'v)$, at any common ordinary point near $a$ on the right,
\[
 C=-\frac5{36}\frac{[U_b,V_a]}{A'(a)} .
\]
The same value is $-5[U_0,V_a]/(12A'(a))$ on the left. The Wronskians are constant and $[U_a,V_a]=A'(a)$. In particular the regular parts do not require an undetermined global matching parameter. Merely solving the distributional equation locally would not by itself justify equality of the two finite parts, since a jump in $g$ is invisible to multiplication of its derivative by $A$ at $a$.

The equations and the regular-singular expansions give analyticity everywhere else in the support. For a check at zero the recurrence gives $U_0(t)=1+25t^2/36+O(t^4)$, hence
\[
 f(t)=d-\frac5{12}|t|-\frac{125}{1296}|t|^3+O(|t|^5).
\]
The leading coefficient of $L$ has no other finite zero. At infinity power behavior $g\sim t^\lambda$ has $\lambda=-5/3,-7/3$.

For minimality, local continuation around $a$ adds a nonzero multiple of $U_a$ to $g$. Consequently $g'/g$ cannot be rational, since solutions of a rational first-order homogeneous equation have scalar monodromy. Thus $g,g'$ are independent over $\mathbf C(t)$. If $f$ satisfied an order-at-most-two homogeneous equation over this field, write $f=p g+q g'$ with rational coefficients. Comparing derivatives gives, on setting $q=A r$, $p=-A r'$ and $Lr=-1$. There is no such rational function. At a pole of order $k>0$ away from the roots of $A$, the second derivative term has a unique highest pole. At a simple root its combined leading coefficient is $k^2 A'$ times the leading Laurent coefficient. A polynomial of degree $m\ge0$ is impossible by the nonzero top coefficient $m(m+4)+35/9$ in degree $m+3$. This proves minimality separately on both intervals.

### 5.1. One real hypergeometric formula on the whole positive support

The two $U$'s are unnecessary in the final answer. Put $z=10t^2$ and use primes in this subsection for $z$ derivatives. Define
\[
\begin{aligned}
 P&=z(z-5)(z-32),& N&=z^3(z-5)^2(z-32)^5,\\
 F&=5z^3+40z^2-640z+2304,&
 G&=(10z^2-200z+480)F-3PF',\\
 v&=\tfrac12\left(1-\frac{G}{10F^{3/2}}\right).
\end{aligned}
\]
On $0<t<b$ except $a$ we have
\[
 \boxed{H(t)=-f'(t)=\frac5{\sqrt3\,F(z)^{1/4}}
 {}_2F_1\left(\tfrac16,\tfrac56;1;v(z)\right).} \tag{8}
\]
Every radical here is real positive, with the **signed** $G$ in the definition of $v$. The function is the ordinary Gauss series about zero. In particular $f$ decreases strictly over the entire positive support. Section 1 with (8) gives density and CDF by a single real quadrature, without complex continuation even internally.

**Origin and direct proof.** The reciprocal of the degree-ten covering $H_{10}$ in [Vidūnas and Filipuk, p. 11](https://arxiv.org/pdf/1204.2730#page=11), after setting their argument to $3z/(z-32)$, suggests
$4v(1-v)=-N/(4F^3)$. The signed lift matters because the covering passes through one. The proof below checks everything from polynomials. By multiplication
\[
 \begin{aligned}
 G^2&=100F^3+25N,\qquad PN'= (10z^2-200z+480)N,\\
 -36F(PF')'+45P(F')^2+(140z-1600)F^2&=125N/P.
 \end{aligned}
\]
The first two identities give the suggested substitution and
$Pv'=10\sqrt F\,v(1-v)$ by differentiation and cancellation. In the coordinate $z$ the equation is $(P g_z)' +(35z/36-100/9)g=0$. To see (8), take $Y$ solving
\[
 (v(1-v)Y_v)_v-\tfrac5{36}Y=0.
\]
For $W=Y(v(z))$ this becomes
\[
 W''+\left(P'/P-F'/(2F)\right)W'
       +\frac{125N}{144F^2P^2}W=0.
\]
Substitution $W=F^{1/4}g$ and the last polynomial identity give exactly the required equation. The normalized analytic solution of the Gauss equation is the series in (8).

On $[0,32]$, $F=5z^3+40(z-8)^2-256$ is positive by splitting at four. Since $N\le0$, we have $0\le v\le1$, with neither endpoint attained away from $0,5,32$. The values of $F$ there are $48^2,27^2,432^2$, and $v$ takes values $0,1,0$, respectively. Thus $v$ rises from zero to one, then falls to zero. The endpoint factors $5/12$ and $5/36$ in (8) follow at once. Uniqueness of the regular solution at each end proves the formula on both intervals. This also supplies an independent analytic matching check.

**Exact finite part.** At the saddle $1-v=125(z-5)^2/432+O((z-5)^3)$. By [DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10) with $m=0$, the Gauss series equals
\[
 \frac{-\log(1-v)+\log432}{2\pi}
 +O\big((1-v)|\log(1-v)|\big).
\]
Indeed the denominator follows from reflection and
$2\psi(1)-\psi(1/6)-\psi(5/6)=\log432$ by the [digamma multiplication formula](https://dlmf.nist.gov/5.5.E9) at two and three. Since $dz/dt=10\sqrt2$ at $a$, the common constant in Section 5 is
\[
 \boxed{C=\frac5{9\pi}\log\!\frac{25\sqrt{10}}{216}.}
\]
This fixes the full analytic-log germ using elementary constants. In particular the regular solutions at the two outer ends have known connection coefficients with the Frobenius basis at the interior saddle.

## 6. A reconstruction theorem for every sample size

Here is a stronger use of (1). It gives a fixed-sample-size initial value and continuation prescription, including the singularities where ordinary analytic continuation alone would lose real mass. It involves no density of a smaller sample size.

**Theorem.** For $n\ge3$ the vector
$Y=(f,M_4,\ldots,M_n)^t$ of length $n-2$ is determined on all regular intervals by one rational first-order linear differential system, the right endpoint, and the following connection rule. In formulas for vectors of densities we take the analytic representatives at ordinary points. Put
\[
 d_S=n-2,\quad S=\operatorname{vol}(S^{d_S}),\quad
 \nu=d_S/2-1,\quad
 K_k=\binom nk\frac{\pi^{d_S/2}}{S\,c_k^{d_S/2}\Gamma(d_S/2)},\qquad
 E_k=(1,e_4,\ldots,e_n)^t(r^k,s^{n-k}),
\]
where the last notation means evaluation on repeated entries, in the radius-$\sqrt n$ convention of Section 2. All constants $t_k,r,s,c_k$ are as in Section 4.

* For $t>b_n=t_1$ the vector is zero. Just to the left of $b_n$ start with $Y(b_n-h)=K_1 h^\nu Z_1(h)$.
* In descending order at each interior critical value $t_k$, let $Y^+$ denote continuation from its right to its left along a small **upper** semicircle. For $h>0$ small,
\[
 \boxed{Y(t_k-h)=Y^+(t_k-h)+e^{i\pi(k-1)/2} K_k h^\nu Z_k(h).} \tag{4}
\]
Equivalently take real parts on the right, using $\cos(\pi(k-1)/2)$ in the correction. Thus for even $k$ taking real parts suffices. For odd $k$ the correction alternates sign.
* Each $Z_k$ is uniquely calculable from (1). It is analytic at zero, $Z_k(0)=E_k$, and $h^\nu Z_k(h)$ solves the homogeneous system in the left-hand coordinate $h$. Stop at $t_{n-1}$, using zero below it, or reflect from the positive half. Integrate the first entry for the CDF. At singularities statements concern one-sided limits or germs, allowing divergence.

This prescribes the entire law by convergent local series, ordinary continuation and explicit constants. The branch conventions and the shift in (4) matter. For example, at six the $k=2$ logarithm continues by real part, whereas at $k=3$ the correction is $-K_3h$ to leading order. It supplies the full jump in slope.

### 6.1. The matrix and its determinant

For a vector $Y$ fill in $M_1=0,M_2=-nf/2,M_3=ntf/3,M_{n+1}=0$ algebraically. Use $\mathcal B Y$ for the braces on the left in (1), and $\mathcal C Y$ for the right side divided by three. Thus on the regular set
\[
 Y'=\mathcal R Y,\qquad
 \mathcal R=\mathcal B^{-1}(\mathcal C-\mathcal B').
\]
In rows $j=3,\ldots,n$ the first column of $\mathcal B$ has degree at most two and all others at most one. The degree $n-1$ term of its determinant comes only from the diagonal, with coefficient $n\prod_{j=4}^n j$. At each $t_k$, the gradient pairing in Section 2 gives $\mathcal B(t_k)E_k=0$. The $n-1$ values are distinct. This proves the complete factorization of the determinant, including for $n=3$. The matrix $\mathcal R$ has at most simple finite poles with residue rank at most one by the adjugate formula.

There is also a scalar polynomial ODE of order $n-2$ given by (2). Its leading coefficient in $Q_{n+1}$ is
\[
 \frac{(-1)^{n-2}n}{n+1}\prod_{k=1}^{n-1}(t-t_k).
\]
Indeed let $p_2=-n/2$, $p_3=nt/3$ and write $p_j$ for the coefficient of $D^{j-3}f$ for $j\ge3$. Then
$(j+1)p_{j+1}=-jt p_j-(n-j+1)p_{j-1}$. At $t_k$ these are precisely the critical $e_j$ by the same stationarity identity. The leading monomial follows by induction. We do not assert minimality in general. At six this operator has one order more than needed.

### 6.2. The connection jump

The upper endpoint claim follows by angular integration at all maxima in the Morse coordinates. There the normalized radial shell has factor $K_1 h^\nu$. The analytic angular average of the volume Jacobian times the vector of weights starts with $E_1$ since the change of coordinates is tangent to the identity. Compactness excludes other contributions. The same argument at the minimum uses the opposite side.

At an interior critical value set $\alpha=(k-1)/2,\ \beta=(n-k-1)/2$ so that $\nu=\alpha+\beta-1$. For fixed small $R>0$ and $x=t-t_k$, the sum of all local contributions with $V=c_k|v|^2\le R$ is
\[
 I(x)=\frac{\binom nk\pi^{\alpha+\beta}}{S c_k^{\alpha+\beta}\Gamma(\alpha)\Gamma(\beta)}
 \int_{\max(0,-x)}^R (v+x)^{\alpha-1}v^{\beta-1} W(v+x,v)\,dv . \tag{5}
\]
Here $W(U,V)$ is the vector angular average including the volume Jacobian. It is analytic by termwise averaging a convergent power series, with $W(0,0)=E_k$. The permutation action identifies all these charts. For a local domain one may impose also $U=c_k|u|^2\le 2R$, an inactive cutoff for $|x|<R/2$ on the given range. Choose $R$ small enough that the product lies in the Morse chart.

**Analytic remainder lemma.** The rest $Y-I$ is analytic across $x=0$.

*Proof.* Here are details avoiding any assumption about analytic partitions of unity. It is smooth by submersion on the compact remainder, including the transverse boundary $V=R$. Apply the divergence proof of (1) on that remainder against test functions supported near zero. Only the flux at $V=R$ occurs, with $U=R+x$ bounded away from zero. This is the only inhomogeneous term and is analytic in $x$ by integrating analytic densities on fixed angular spheres. Thus the remainder satisfies
\[
 xF'=P(x)F+q(x)
\]
with analytic coefficients since $x\mathcal B^{-1}$ is analytic. A smooth solution is analytic. For the Taylor coefficients in degree $m$ solve with $mI-P(0)$, whose inverse is $O(1/m)$ for all sufficiently large $m$. To see convergence, weight the coefficients by $\rho^m$ for $\rho$ strictly inside the convergence disks of $P,q$. The convolution sum is bounded by a constant times the preceding maximum of weighted coefficients plus a constant, absorbed by the inverse bound for large $m$. The difference from the resulting analytic solution is flat, hence zero on each side by the homogeneous evolution bound $(|x|/|\epsilon|)^C$ from $\epsilon$ to $x$ with $0<|\epsilon|<|x|$ and matching sign.

Continue (5) from $x>0$ through the upper half-plane with lower bound zero. For $x=-h+i0$ the interval $v>h$ is exactly the physical integral. On $0<v<h$ the extra term has phase $e^{i\pi(\alpha-1)}$. These boundary values exist since both endpoint exponents exceed $-1$ and $h>0$ is fixed. The continued differential equation is ordinary at $-h$, so the boundary value agrees with analytic continuation. Subtracting this extra integral from the continued value and setting $v=hz$ gives (4) with
\[
 Z_k(h)=\frac1{\mathrm B(\beta,\alpha)}\int_0^1
 (1-z)^{\alpha-1}z^{\beta-1}W(-h(1-z),hz)\,dz .
\]
This formula proves existence and normalization. No Morse coordinate series is required to compute $Z_k$.

### 6.3. Why the leading term determines the correction

Existence comes first from the local integral above. Only now do we use the residue to prove uniqueness and remove the need for Morse coordinates in the algorithm.

Write $P(h)=-h\mathcal R(t_k-h)=\sum_{j\ge0}P_j h^j$. Both the physical vector and the continuation solve the same homogeneous system on the left, so $h^\nu Z_k$ does too. This also holds at the maximum by the shell computation. Therefore $P_0 E_k=\nu E_k$. The rank bound implies the only possible eigenvalues are $\nu,0$ when $\nu\ne0$. When $\nu=0$ ($n=4$), the rank bound alone would not suffice. In this case $\ker\mathcal B(t_k)$ is the line spanned by $E_k$ and $\operatorname{im}P_0$ is contained in it. Thus $P_0^2=0$. For all $n\ge3$ and $m\ge1$, $(m+\nu)I-P_0$ is invertible, even at $n=3$ where $\nu=-1/2$. The convergent recursion is
\[
 Z_{k,0}=E_k,\qquad
 Z_{k,m}=\big((m+\nu)I-P_0\big)^{-1}
             \sum_{j=1}^m P_j Z_{k,m-j}.
\]
This proves uniqueness and closes the induction without any initial moments or unknown periods. Every listed value is an actual obstruction to real analyticity of the density. At an interior value analytic agreement would contradict the nonzero first entry of the jump in (4). At the endpoints use the one-sided shell and the zero exterior.

### 6.4. All local singularity types

The same calculation gives more than the jump. Write $x=t-t_k$ and let a regular term denote a single analytic germ through zero. For an interior point the following terms added to a regular term give the exact local vector, with $Z=Z_k$, $K=K_k$.

| Parities | Term |
|---|---|
| $k$ odd (either parity of $n$) | $\mathbf1_{x<0}(-1)^{(k-1)/2} K(-x)^\nu Z(-x)$ |
| $k$ even, $n$ odd | $\mathbf1_{x>0}(-1)^{(n-k-1)/2} K x^\nu Z(-x)$ |
| $k$ even, $n$ even | $\displaystyle (-1)^{k/2+\nu}\frac{K}{\pi}x^\nu\log|x|\, Z(-x)$ |

For odd $k$, $\alpha$ is a positive integer. The integral (5) with fixed lower bound zero extends analytically, giving the first row. Reflection exchanges the roles of the two blocks and negates the odd symmetric functions. Under this reflection $Z_k(h)$ changes to the correspondingly signed $Z_{n-k}(-h)$ by uniqueness, giving the second row. For the third row subtract the displayed term from both real germs. Its jump is exactly (4), since $\log(-h+i0)=\log h+i\pi$ makes the physical minus continued jump of $x^\nu\log|x|$ equal to $-i\pi(-1)^\nu h^\nu$. Continuation through the lower half-plane gives the conjugate equality. Thus the difference is single-valued on a punctured disk. It has at most polynomial growth by the simple-pole system (integrate first radially and then along a bounded angle). It has no pole since along the positive real radius (5) is bounded for $\nu>0$ and at worst logarithmic for $\nu=0$. The singularity is removable. For even $n$ this explains the alternating logarithms and derivative jumps, and for odd $n$ the alternating sides of the fractional powers. Restart each continuation from the actual real germ on the last interval.

Checks in small dimensions are direct. At three, (1) becomes $((t^2-1/2)f)'=tf$ and the normalized solution is $1/(\pi\sqrt{1/2-t^2})$ in the support. At four, $K_2=1/2$ gives central term $-\log|t|/(2\pi)$ to leading order. At six $K_1=5/36,K_2=5/9,K_3=5/6$ recover all three constants of Section 4.

### 6.5. Fixed-size moment recursion, including the exceptional indices

There is another way to reconstruct the measure without crossing singularities. Put $\mu_j=E[T^j]$ and $H_j(m)=\langle Q_j,t^m\rangle$ for $m\ge0$, using compact support. From (2),
\[
\begin{aligned}
 H_3(m)&=n\mu_{m+1}/3,\\
 12 H_4(m)&=n(n+3m)\mu_{m+1}
          -\tfrac32 n(n-2)m\mu_{m-1},\\
 3(j+1)H_{j+1}(m)
   &=j(n-2j+6+3m) H_j(m)\\
   &\quad +m(m-1)(n-j+1)
   \{(n-j+2) H_{j-2}(m-2)-3 H_{j-1}(m-2)\}
       \qquad(4\le j\le n).
\end{aligned}
\]
The convention for the $j=4$ term is
$m(m-1)H_2(m-2)=nm\mu_{m-1}/2$ even when $m=1$, since it denotes pairing with $M_2'$. In other terms omit negative indices with zero multipliers. Here $H_{n+1}(m)=0$ and the coefficient of $\mu_{m+1}$ in its expansion is
\[
 \frac{n}{(n+1)3^{n-2}}\prod_{j=3}^n(n-2j+6+3m).
\]
All other moments are of lower order. For odd $m\ge1$ the coefficient is nonzero for every even $n$. For odd $n$ it vanishes precisely at odd $m\le(n-6)/3$. Thus the recurrence determines all even moments from the mass and finitely many specified seeds. These additional seeds, first needed at $n=9$, can always be computed by Gaussian pairings. Explicitly for $l\ge1$,
\[
 \mu_{2l}=\frac{n^l E[(\sum_i Y_i^3)^{2l}]}{\prod_{r=0}^{3l-1}(n-1+2r)}
\]
with the Gaussian $Y$ of Section 3. In particular this method uses only rational arithmetic at any fixed moment index. At six the shorter recurrence (3) is preferable.

### 6.6. The four-sample finite part

The same system settles the small logarithm question in §7 of the C1439 junction report. At $n=4$ we have $Q_4=(1-t^2)f'-(2/3)tf$. Equation (2) at $j=4$ is $0=-4f'-4(tf)''-4Q_4-12tQ_4'$, giving
\[
 t(1-3t^2/4)f''+(1-9t^2/4)f'-(2/3)t f=0.
\]
Put $s=3t^2/4$. This becomes $s(1-s)f_{ss}+(1-2s)f_s-2f/9=0$. The endpoint shell in Section 6 has value $1/(2\sqrt3)$. Regularity at $s=1$ therefore yields
\[
 f_4(t)=\frac1{2\sqrt3}\,{}_2F_1(1/3,2/3;1;1-3t^2/4),
 \qquad 0<|t|<2/\sqrt3 .
\]
The same zero-balanced expansion as in Section 5.1 now uses
$2\psi(1)-\psi(1/3)-\psi(2/3)=\log27$. Hence
\[
 f_4(t)=\frac1{2\pi}\log(6/|t|)+O(t^2|\log|t||).
\]
In the unscaled sphere convention of that report $p_4(v)=2 f_4(2v)$, giving exactly $\pi^{-1}\log(3/|v|)+o(1)$.

## 7. Five observations give a symmetric square

Let $a_5=1/\sqrt6,\ b_5=3/2$ and
\[
 P=(t^2-9/4)(t^2-1/6),\qquad R=5t^2/36-1/16.
\]
For $n=5$, (2) gives
\[
\begin{aligned}
 Q_4&=(15/8-5t^2/4) f' - 5tf/12,\\
 Q_5&=(t^3-13t/6)f''+7(t^2-1)f'/3+tf/3,\\
 0&=(10/3)(tf)''-3Q_4''-10Q_5-15tQ_5'.
\end{aligned}
\]
Dividing the last expanded equation by $-15$ yields
\[
 P f'''+\tfrac32P'f''+(59t^2/9-8/3)f'+5tf/9=0.
\]
By differentiating products this is precisely the symmetric square of
\[
 P y''+\tfrac12 P'y'+R y=0. \tag{6}
\]
Indeed $P''/2+4R=59t^2/9-8/3$ and $2R'=5t/9$. Products of two independent solutions span the third-order solution space, since their ratio is nonconstant.

Let $u,v$ be the two Frobenius solutions at $b_5$ of (6), with $u$ analytic and $u(b_5)=1$, and $v=(b_5-t)^{1/2}$ times an analytic unit with value one. The exponents are $0,1/2$. On $a_5<t<b_5$ the exact density is
\[
 f_5(t)=\frac5{\pi(15/4)^{3/2}}\,u(t)v(t).
\]
Only this product has pure half-integral powers in the endpoint germ, and the constant is $K_1$. On $0\le t<a_5$ take the real part of the same expression continued over $a_5$ through the upper half-plane. This follows from (4) at $k=2$, and reflection finishes the law. The nonanalytic term on the right at $a_5$ starts with $-10\sqrt{t-a_5}/(\pi(15/(2\sqrt6))^{3/2})$. There is no singularity at zero. Testing the third-order equation on $t$ gives variance $3/8$.

For the K3 interpretation and the primitive real period see `five-sample-geometry.md`. The explicit ordinary differential equation now fixes its absolute real solution by transport from the endpoint. An evaluation in CM Gamma constants would still require comparison of differentials. A rank-20 identification on its own does not supply that comparison.

### 7.1. The discriminant-ten Shimura equation

The differential equation also identifies the projective period coordinate. Put
\[
 w=9/(2t^2),\qquad D_0=w(w-2)(w-27).
\]
Here $w$ denotes a new base coordinate, unrelated to the homogenizing variable in the geometric model. The coefficient $P$ becomes $3(w-2)(w-27)/(8w^2)$. Writing $y(t)=Y(w)$ transforms (6) to
\[
 Y''+\frac{D_0'}{2D_0}Y'+\frac{3(10-w)}{16wD_0}Y=0.
\]
Indeed the first derivative coefficient is the logarithmic derivative in $w$ of $\sqrt{P}\,dw/dt$, and the constant term is $R/(P(dw/dt)^2)$. Putting $F=D_0^{1/4}Y$ gives
\[
 F''+\frac{3w^4-119w^3+3157w^2-7296w+10368}
 {16w^2(w-2)^2(w-27)^2}F=0. \tag{7}
\]
For a direct check the reduced potential is the previous constant term minus $D_0''/(4D_0)$ plus $3(D_0')^2/(16D_0^2)$.

This is the exact Schwarzian equation of $X^*_{10}(1)$ in [Yifan Yang, p. 24, display after (32)](https://arxiv.org/pdf/1110.6284#page=24). It agrees in its accessory parameter as well as its local exponents. The values $w=0,\infty,2,27$ are the points of CM discriminants $-3,-8,-20,-40$ respectively. Thus the center, positive endpoint and positive interior singularity give $-8,-20,-40$ in that order. The center has the field indicated by the Mukai surface. These are statements about the differential equation. They do not yet identify the integral lattices of two geometric variations.

**Corollary.** The order three in Section 7 is minimal over $\mathbf C(t)$ on every interval in the support. Indeed the projective monodromy of the uniformizing equation is a cofinite Fuchsian group, since the ratio of a suitable pair of independent solutions is the inverse uniformizing coordinate. The rational substitution has degree two and is unramified away from the removed points, so the pulled-back projective image has finite index. The scalar gauge does not affect this image. Such a group is Zariski dense in $\mathrm{PSL}_2(\mathbf C)$ since a proper algebraic subgroup is finite or virtually solvable and a finite-area hyperbolic orbifold group is non-elementary. The symmetric square is irreducible, hence the continuations of any nonzero solution span all three dimensions. An equation of smaller order with rational coefficients cannot contain them, even after removing its extra singular points. All intervals in the interior have nonzero density by submersion on each regular fiber.

## 8. Independent checks and applications

**A fourth moment off the differential equation.** For the Gaussian $Y$ of Section 3 write $P_{ij}=\delta_{ij}-1/6$ and $W=\sum_i Y_i^3$. Expanding $E W^4$ gives four labelled cubic vertices. Any internal Wick pairing contributes zero after summation, since $P_{ii}$ is constant and $\sum_i P_{ij}=0$. Opposite edge multiplicities must be equal, and the three multiplicities incident to the first vertex sum to three. The three types up to permutation are $(3,0,0),(2,1,0),(1,1,1)$ with total pairing counts $108,1944,1296$, by $(3!)^4/(a!b!c!)^2$ for each ordering. Their respective contractions are
\[
 (\sum P_{ij}^3)^2=100/9,\quad
 \operatorname{tr}(((P\circ P)P)^2)=20/9,\quad
 \sum_{i,j,k,l}P_{ij}P_{ik}P_{il}P_{jk}P_{jl}P_{kl}=5/3 .
\]
Here $\circ$ is entrywise multiplication. For the middle term $P\circ P=(2/3)I+J/36$. In the last term the equality patterns $4,31,22,211,1111$ contribute $93750,-15000,2250,-3600,360$ with denominator $6^6$. Thus $E W^4=7680$. The independent radial normalization gives
$36\cdot7680/(5\cdot7\cdot9\cdot11\cdot13\cdot15)=2048/5005$, checking the second step of (3).

**Switching corollary.** The bridge can now be cited in two displayed steps. In `conference-noise-metastability`, body.tex, the equations labelled `eq:quartic` and `eq:Kpolar` use exactly the same form, Euclidean hyperplane and spherical measure as `skewness-k3`, real.tex, `eq:spherical-density`. Indeed $Q=(13p_2^2-20p_4)/8$. Hence
\[
 m_\star=\frac94(\pi/3)^{5/2}\frac{16\pi^2}{\sqrt5}d
 =\frac{4\pi^{9/2}}{\sqrt{15}}d,\qquad
 \lambda=\frac{2g_{\rm arc}}{m_\star}
 =\frac{5\sqrt2}{64\sqrt\pi\,d},
 \quad g_{\rm arc}=\frac{\sqrt{30}\pi^4}{96}.
\]
Here $\lambda$ is the rate to each other state. The decay rate is $6\lambda$ and the mean holding time is $1/(5\lambda)$ in rescaled units. The diffusion mean-time statement retains the original capacitary initial law and iterated limits. This requires no new stochastic argument. The area formula and the sheet and Jacobian constants are already public in `skewness-k3`. No change to the oscillator paper in this research round.

**Interpretation of the signs.** The twenty critical points at zero come from the twenty balanced sign vectors. Antipodal pairing gives ten projective nodes. The oscillator model has six selected binary states. Those twenty points are not twenty metastable states of that model. The incidence distinction is explained in the C1439 conference–Segre calculation.

## 9. Scope and mystery ledger

The extra-juice and Tao-style pass asked which inputs can be removed, which operator orders are forced, and whether six is a dimension accident.

1. **Settled in this argument.** The distribution is fixed by geometry at the endpoints and crossings. The central Gamma normalization is unnecessary for the distribution algorithm. Conversely the algorithm evaluates the central height as a convergent period integral. It does not give an independent proof of the Gamma evaluation.
2. **Settled in this argument.** The two cancellations at six give an order-two operator on the derivative. Logarithmic monodromy and the rational inhomogeneous equation exclude smaller orders. The five-sample order-three operator has a different explanation via the symmetric square. The discriminant-ten comparison gives irreducibility and minimal order three at five. The degree and determinant arguments give an explicit order bound in every dimension.
3. **Settled in this argument.** The real connection is a beta integral. It includes the terms that disappear if one simply continues the analytic branch. The rank-one residue argument includes the nilpotent case in dimension two of the sphere. Separate checks reproduced the six-sample calculation and tested both the connection and the resonance argument. An independent cold read of the first assembled proof recommended minor revision and identified no blocking defect. Section 6.5, the six-sample Gauss formula and the Shimura comparison were added subsequently and received focused algebra checks. Section 6.6 is a direct calculation added after reading the junction report. The external Gamma evaluation and the source of the switching formulas were outside that review.
4. **Open.** Minimal orders at general $n$, an explicit correspondence between the two six-sample K3 surfaces, and an absolute CM evaluation at five. See `2026-12-11-elliptic-slope.md` for the actual elliptic period, its integral over the skewness parameter and the second rank-20 lattice. Neither the scalar ODE nor the symmetry argument identifies an elliptic family giving an integral comparison of differentials.
5. **Open priority.** See `sampling-literature.md`. An exact distribution by recursion in sample size already exists. The objects to compare are the fixed-size system, the scalar reductions, minimality and the full connection constants. The original historical sources and forward citations need checking before a novelty claim. No numerical experiments or generated evidence enter this report.
