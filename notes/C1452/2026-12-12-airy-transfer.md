# C1452 · Three oscillatory rays and the centered sphere

12 December 2026 · Private research. The weighted sphere and subset recursion are from C1445 `2026-12-11-fast-weighted-moments.md`. The real-axis separation argument is adapted from C1449 `2026-12-12-oscillatory-rank.md` §§2–5. This note uses no genericity assumption, algebraicity assumption or external independence theorem.

## 1. Results

Let $n\ge3$, $w_i>0$, $\sum w_i=1$. On
\[
 \sum_i w_i X_i=0,\qquad \sum_i w_i X_i^2=1
\]
use uniform probability for the metric $\sum w_i\,dX_i^2$. Set $T=\sum_i w_i X_i^3$, $\phi(t)=\mathbb E e^{itT}$ and $a_m=\mathbb E T^{2m}$. This is the whitened model. Let $a_j^*$ be the distinct weights with multiplicities $n_j$, and use occupations $0\le k_j\le n_j$ with
\[
 D=\prod_j(n_j+1),\quad p_k=\sum_j k_j a_j^*,\quad
 \lambda_k=1-2p_k,\qquad q_\lambda=\#\{k:\lambda_k=\lambda\}.
\]
In particular $q_{\pm1}=1$. Put $h(\lambda)=2\lambda/\sqrt{1-\lambda^2}$ for $|\lambda|<1$.

1. The singular support of the density on the real line is **exactly** the set $h(\lambda_k)$ for $0<p_k<1$. This includes the balanced height zero whenever present. At each such height the first surviving stationary phase term is delayed beyond the common power $t^{-(n-2)/2}$ by at most $\lfloor D(D-1-n)/6\rfloor$ integer steps.
2. The least homogeneous linear differential order of $\phi$ over $\mathbb C(t)$ is $D-2$.
3. The minimum polynomial recurrence width of $a_m$ is
\[
 r=(D-q_0)/2-1 .
\]
More precisely for every nonzero eventual recurrence $\sum_{j=0}^b P_j(m)a_{m+j}=0$, $P_0P_b\ne0$, let $d=\max\deg P_j$ and $p(x)=\sum_j[m^d]P_j(m)x^j$. Then
\[
 \prod_{0<\lambda<1}\left(x-\frac{4\lambda^2}{1-\lambda^2}\right)^{q_\lambda}
 \quad\text{divides }p(x).
\]
Even with skipped shifts, at least $r+1$ terms have top degree. At minimum width every term does, and the leading polynomial is determined up to scale.

For equal weights these give $n-1$ and $\lfloor(n-1)/2\rfloor$. The generic formulas of C1445 follow when additive coincidences are absent. In general the two removed occupations are the constant signs. Balanced occupations still count for differential order but disappear from the width. Nonzero collisions force repeated roots.

## 2. Effective upper bounds on the real cycle

For a labelled subset $A$ write $X_A=\prod_{i\in A} X_i$, $p_A=\sum_{i\in A}w_i$, $f_A(t)=\mathbb E(X_Ae^{itT})$, and
\[
 (Jf)_A=\sum_i w_i f_{A\triangle\{i\}},\qquad
 (Lf)_A=\sum_{i\in A}w_i\sum_{j\in A-i}f_{A-i-j}.
\]
All rows depend only on occupation counts by exchangeability within classes. Work on the resulting $D$-dimensional space. The identity on the sphere is
\[
 p_A(3t\partial_t+n+|A|-3)f_A=-3it(Jf)_A-(Lf)_A
 \qquad (A\ne\varnothing). \tag{1}
\]
For verification integrate the divergence of $X_{A-i}e^{itT}\nabla X_i$, multiply by $w_i$ and sum over $i\in A$. Use
\[
 \Delta X_i=-(n-2)X_i,\quad
 (\nabla X_i,\nabla X_j)=\delta_{ij}/w_i-1-X_iX_j,\quad
 (\nabla T,\nabla X_i)=3(X_i^2-1-X_iT).
\]
The centered linear constraint eliminates squares via
$\sum_{i\in A}w_i X_i^2X_{A-i}=-\sum_{i\notin A}w_i X_{A+i}$.
There are no boundary terms, and the identity holds at zero by analyticity.

The singleton constraint $\sum w_i f_{\{i\}}=0$ and the sum of the singleton equations give two independent linear constraints, the second being
\[
 f_\varnothing+\sum_i\sum_{j\ne i}w_j f_{\{i,j\}}=0 .
\]
Eliminate one singleton coordinate and the empty coordinate. Equation (1) for the remaining nonempty indices is a rational first-order system on $D-2$ functions. The empty row is a linear combination, so $D-1$ successive rows for its derivatives give a scalar annihilator by rational elimination. This constructs the annihilator of the actual characteristic function without an integration algorithm or choice of a complex cycle. At $t=0$ use the entire functions above, with ordinary sphere moments for the initial data. For instance in whitened coordinates, even moments are obtained by summing pairings of the projector $I-\sqrt w\sqrt w^{\,t}$ and dividing by $(n-1)(n+1)\cdots(n+2l-3)$ at degree $2l$, by Gaussian polar decomposition. Odd moments vanish. This also provides any finite initial Taylor jet.

For width, compare coefficients in (1) using $m_A(k)=\mathbb E X_A T^k$ and the basis $(it)^k/k!$. The right side is $-3k(Jm(k-1))_A-(Lm(k))_A$ with the first term omitted at $k=0$. Each vector has the parity of $k$. The operator $J$ exchanges parities, is self-adjoint for the labelled counting measure restricted to class-invariant functions, and has eigenvalues $\lambda_k$ in the occupation notation. Indeed use products of the two characters of a binary coordinate and sum over the within-class permutations. The two parity blocks therefore have equal rank $(D-q_0)/2$.

At even order $k\ge2$ store only the vector $v=Jm(k-1)$ in the even block. Its empty row vanishes by centering. This cuts the image dimension by one since the empty row of $J$ on odd inputs is a nonzero functional. For a provisional $m_\varnothing(k)=s$ the nonempty rows in turn of increasing size are determined by $v$ and $s$. Each pair has coefficient $-1/(3k+n-1)$ on $s$. In the second constraint the coefficient on $s$ is thus $1-(n-1)/(3k+n-1)>0$. Hence $s$ and all even rows follow rationally. Compute the odd rows at $k+1$ and then $Jm(k+1)$ in the same way, with no empty row in odd parity. Any $r+1$ consecutive even outputs are rational rows on an $r$-dimensional state, proving the width upper bound. This further compression is the step that removes accidental balanced occupations from the earlier generic bound.

## 3. A product of Airy functions

For $a>0$ put
\[
 Y_a(z)=\int_{\mathbb R}\exp\{ia(v^3/3-zv)\}\,dv
\]
as an oscillatory integral. Integration by parts gives $Y_a''+a^2zY_a=0$. More explicitly the integral is a tempered Fourier transform, so the equation first holds distributionally. A solution of this ordinary equation is analytic by reduction to a first-order system and multiplication by the inverse fundamental matrix. Write $\mathcal A(z)=\prod_i Y_{w_i}(z)$.

On the positive real axis each scalar equation has a conjugate pair
\[
 h_\pm(z)\sim z^{-1/4}e^{\pm ia\tau}(1+c_1^\pm/\tau+\cdots),
 \qquad \tau=2z^{3/2}/3.
\]
Indeed $y=z^{-1/4}u(\tau)$ gives $u''+(a^2+5/(36\tau^2))u=0$. The tail-integral proof of C1449 §2 applies with the new coefficient and controls all derivatives. The regular oscillatory integral uses both waves with nonzero coefficients. This also follows by scaling $v=\sqrt z\,x$ and applying stationary phase at $x=\pm1$. Away from the two points the tails can be integrated by parts arbitrarily often with $(x^2-1)^{-1}\partial_x$ in the phase calculation. Equivalently the solution is real and nonzero, while the two basis waves are conjugate and independent.

**Airy separation lemma.** Every rational differential operator killing $\mathcal A$ kills all mixed products of multidegree $(n_j)$ from the individual solution spaces. They give $D$ independent scalar solutions of a common minimal equation of order $D$. At each frequency the corresponding $q_\lambda$ formal scalar expansions are independently determined over the constants.

**Proof.** Form the symmetric tensor system in coordinates built from $(y,y'/a)$. Write $\Phi$ for a fundamental matrix with columns from the chosen waves in each factor. After scaling each derivative-count row $k$ by $z^{-|k|/2}$ it has form
\[
 z^{-n/4}(U+O(\tau^{-1}))\operatorname{diag}(e^{i\lambda\tau}),
\]
with $U$ invertible. In particular $\Phi,\Phi^{-1}$ have polynomial growth. For a rational row $b$ the kernel of identities $b\Phi c=0$ in constant column coordinates is invariant under the diagonal phases $\operatorname{diag}(e^{i\lambda u})$ for real $u$. Use C1449 §3 literally with the averaging variable $\tau$. The amplitudes have discrete powers (a common shift plus multiples of $1/3$ in $\tau$), bounded above. Averaging separates frequencies at each power. The stack of derivative rows in $z$ has a rational right inverse after retaining an initial independent set, and converting back by $\Phi^{-1}$ excludes flat remainders. Differentiation in $z$ only introduces polynomial factors on this ray.

We need more than this single diagonal group. The scalar equation is invariant under $z\mapsto\omega z$ for $\omega=e^{2\pi i/3}$. Repeat on the other two rays $\omega^j\mathbb R_{>0}$, $j=1,2$, changing the basis of solutions by rotation. The corresponding derivative rows acquire only nonzero constant powers of the rotation factor. All solutions are entire and the row is rational, so this is the **same space of identities** acted on by three conjugate diagonal groups. In initial data $(y(0),y'(0))$ the rotation acts by $\operatorname{diag}(1,\omega)$. Neither wave line is a coordinate axis, since otherwise it would be fixed by conjugation, impossible for independent conjugate waves. Thus neither line belongs to all three unordered pairs of wave lines. If one did, its orbit of length three would be contained in one pair.

Let $H$ be the infinitesimal generator of the first phase group. It is the sum over the scales of generators with eigenvalues $\pm ia_j^*$ on each base solution space. The other two infinitesimal generators preserve the kernel as well. Conjugating them by $\exp(uH)$ separates the off-diagonal terms by the distinct frequencies $\pm2a_j^*$. For each scale and each of the two directions at least one conjugated generator has a nonzero entry of that type. Otherwise the corresponding original wave line would lie in all three pairs. Averaging isolates each raising and lowering operator independently. Their brackets and interpolation isolate the individual occupation coordinates, and the moves connect the box. The argument of C1449 §4 now proves the lemma, including invertibility of the matrix of the first $D$ scalar derivative rows. In detail, formal cancellation of a scalar combination at one frequency would force its first $D$ derivatives to be flat after removal of the common exponential. Applying the rational inverse of this matrix preserves flatness, whereas the normalized state has a nonzero leading vector by invertibility of $U$. $\square$

## 4. Transfer of a localized stationary phase series

For $z>0$ scale $v_i=\sqrt z\,y_i$ in the product integral. Put $\rho=z^{3/2}$. After removing the factor $z^{n/2}$ the phase at frequency $\rho$ is
\[
 \sum_i w_i(y_i^3/3-y_i).
\]
The critical points are sign patterns $\epsilon_i=\pm1$. Take $p$ to be the weight on the plus signs, giving weighted mean $m=2p-1=-\lambda$ and critical value $2\lambda/3$. At any prescribed $\lambda$ the algebraic sum of the local series is nonzero. Indeed before removal of the factor these are exactly the wave contributions to $\mathcal A$ at $e^{i\lambda\tau}$. A given occupation receives a nonzero scalar times its binomial multiplicity. Independence in §3 forbids all-orders cancellation even across occupations.

In §§4 and 7 the letter $r$ denotes a radius, independently of the recurrence width. Fix $|\lambda|<1$ occurring in the list and put $r=\sqrt{1-\lambda^2}$. Insert a smooth compact cutoff in the mean $m$ and weighted standard deviation $R$ of $y$, supported very near $(-\lambda,r)$ and equal to one in a smaller neighborhood. This extracts the same local sum. One may first use product cutoffs near the finitely many relevant sign patterns, then change cutoffs on a compact set without stationary points. In $y_i=m+RX_i$ the measure and phase become
\[
 \frac{|S^{n-2}|}{\sqrt{\prod w_i}}R^{n-2}\,dm\,dR\,d\mathbb P(X),
 \qquad \psi(m,R,T)=m^3/3-m+mR^2+R^3T/3 .
\]
This follows by applying ordinary polar coordinates in the complement of the unit vector $\sqrt w$ after whitening.

The critical points of $T$ itself have precisely two distinct coordinates by the multiplier equation $3X_i^2=b+cX_i$. Assigning the larger value to a set of mass $p$ gives $X_i=(\epsilon_i+\lambda)/r$ and $T=h(\lambda)$. The tangent space splits into the weighted centered subspaces on the two sign blocks. The constrained Hessian is $6/r$ on the plus block and $-6/r$ on the minus block, with multiplicities the respective block sizes minus one. Thus the law has a density (the finite critical set has zero measure), smooth off the displayed values by submersion.

Suppose it were smooth at $h(\lambda)$. Near that value integrate the cutoff integral by parts in the value variable using $\psi_T=R^3/3>0$. Away from that value the phase has no stationary point in $(m,R)$ on a sufficiently small support, uniformly on the remaining compact range of $T$. Indeed the equations are $m^2+R^2=1$, $2m+RT=0$. Integration by parts there works against the finite law even if singular. The whole integral would decay rapidly, contradicting the nonzero local sum.

The comparison preserves the first nonzero order exactly. Expand the angular integral $\phi(\rho R^3/3)$ by stationary phase. After the separate exponentials are removed, the expansions are symbols with remainders uniform with derivatives on a compact interval of $R>0$. This follows also by differentiating in local Morse coordinates, where each derivative of the demodulated exponential inserts a quadratic vanishing factor times $\rho$. At height $h=h(\lambda)$ let the leading surviving term be $C\,t^{-\nu-K}e^{iht}$, $\nu=(n-2)/2$, $t\to+\infty$. The two remaining variables have Hessian
\[
 \begin{pmatrix}2m&2R\\2R&-2m\end{pmatrix}
\]
at the critical point, of determinant $-4$ and signature zero. Hence before the factor $z^{n/2}$ the corresponding first coefficient is
\[
 e^{2i\rho\lambda/3}\rho^{-n/2-K}
 \frac{\pi |S^{n-2}|}{\sqrt{\prod w_i}}r^{n-2}
 (r^3/3)^{-\nu-K}C . \tag{2}
\]
Terms from other heights are rapidly decreasing here. This proves the delay assertion in either direction, with zero matched to zero for a whole series. Negative time follows by conjugation.

**A finite ceiling.** Let $O$ have rows giving the first $D$ scalar derivatives, starting at order zero, from the mixed system of §3. In column $k$ (the derivative counts) and row $j$ an entry is a polynomial in $z$ of degree at most $(j-|k|)/2$. An up move costs no $z$, a down move costs one $z$, and differentiating the coefficient costs one degree. Thus
\[
 N=\operatorname{diag}(z^{-j/2})O\operatorname{diag}(z^{|k|/2})
\]
is bounded at infinity. Its determinant is $z^{-D(D-1-n)/4}$ times a nonzero polynomial, since $\sum_k |k|=nD/2$ and §3 gives cyclicity. The polynomial factor is bounded away from zero for large positive $z$, so the inverse grows at most as $\rho^{D(D-1-n)/6}$. On a nonzero fixed-frequency combination, the normalized state after removal of $z^{-n/4}e^{i\lambda\tau}$ has nonzero limit by invertibility of $U$. If the scalar series starts at $\rho^{-K}$, all scaled derivatives start at that order or later by differentiable asymptotics. Apply $N^{-1}$ to bound $K$ as in §1. In fact the $q_\lambda$ series can be echelonized to distinct such delays.

A potentially smaller test uses any annihilator in §2. Conjugate it by $e^{iht}$ (replace $\partial_t$ by $\partial_t+ih$), clear denominators and collect $c_{ij}t^i\partial_t^j$. For $H=\max\{i-j:c_{ij}\ne0\}$ test the roots $-\nu-K$ of the nonzero polynomial
$\sum_{i-j=H}c_{ij}x^{\underline j}$, with falling factorials. Each frequency solves its formal equation separately by averaging. Thus only the indicated nonnegative integer delays need testing. For algebraic weights all comparisons are exact after removing the common volume and powers of $\pi$, by Taylor expansion and Gaussian contraction. One can instead use the product of the one-dimensional series and (2). For the yes/no question only exact equality of subset masses is required once the value has been converted to $p$.

**The requested cancellation.** Take $w=(3,1,1,1,10)/16$, $p=3/16$, $\lambda=5/8$, $r=\sqrt{39}/8$ and $h=10/\sqrt{39}$. Only the singleton of weight $3/16$ and the triple of lightest coordinates contribute. Their leading phases $e^{-3\pi i/4}$ and $e^{\pi i/4}$ cancel. At a scalar critical point write $y=\epsilon+x$. The quadratic and cubic terms are $\epsilon x^2+x^3/3$. The relative first correction is
\[
 -\frac{(\rho w)^2}{18}\,15\left(\frac{i}{2\epsilon\rho w}\right)^3
 =\frac{5i\epsilon}{48\rho w}.
\]
After extracting the singleton leading term the difference has coefficient
$(5i/48)\,2(16/3-48)=-80i/9$ on $\rho^{-1}$. By (2) the first term in $\phi$ at this height is therefore
\[
 e^{iht}t^{-5/2}
 \frac{(2\pi)^{3/2}e^{-3\pi i/4}}{|S^3|(6/r)^{3/2}}
 \left(-\frac{80 i r^3}{27}\right).
\]
At the opposite height take the conjugate term for positive time. The delay is exactly one on both sides.

## 5. An exact transform including the endpoint

Set $\beta=(n-3)/2$ and use the tempered function
\[
 C(u)=\mathbf1_{u>0}\,u^\beta\phi(u^{3/2}/3).
\]
In the unscaled product integral use the mean $s$ and put $u=R^2$. Then
\[
 \mathcal A(z)=\frac{|S^{n-2}|}{2\sqrt{\prod w_i}}\int_\mathbb R
 e^{i(s^3/3-zs)}\int_{\mathbb R} e^{isu}C(u)\,du\,ds. \tag{3}
\]
This is an identity of tempered distributions. Insert $e^{-\delta\sum w_i v_i^2}$ in the original product for $\delta>0$. The right side acquires $e^{-\delta s^2}$ and $e^{-\delta u}$ on the positive half-line. The latter times $C$ tends to $C$ in tempered distributions. On Schwartz tests, multiplication by $e^{is^3/3-\delta s^2}$ tends to multiplication by $e^{is^3/3}$ in every seminorm, by polynomial derivative bounds and rapid decay. These convergences suffice by Fourier continuity (the damped $C$ have a common polynomial bound). On the left the damped one-dimensional factors tend locally smoothly to $Y_{w_i}$. For $z$ in a compact set integrate tails by parts repeatedly away from $v^2=z$. Derivatives of order $l$ of the damping are uniformly $O(|v|^{-l})$ there, so this works after any fixed number of $z$ derivatives. The two limits agree on compact tests and hence as distributions.

The two Fourier transforms and intervening phase multiplication carry the Weyl generators as follows:
\[
 \partial_u\longmapsto\partial_z,\qquad
 u\longmapsto z+\partial_z^2 .
\]
Indeed the first gives $-is$ and the second follows by differentiating in $s$ in (3). This is an algebra isomorphism, with inverse given by subtraction of the square. At $u=0$ an equation for $C$ with polynomial coefficients in $u$ and $u\partial_u$ valid on $u>0$ still holds on the line. Locally $C=u_+^\beta$ times a convergent series in $u^3$, and the Euler operator acts termwise even for $\beta=0$. This avoids introducing an unexamined source at the origin.

## 6. What every annihilator remembers

Give $z$ weight two and $\partial_z$ weight one. Commuting them costs three units. All operators below have weights congruent modulo three. The highest-weight polynomial in commuting symbols is denoted by $\sigma(z,\xi)$.

**Multiplicity rule.** If such a nonzero operator kills $\mathcal A$, then $\sigma(1,\xi)$ has a zero at $i\lambda$ of multiplicity at least $q_\lambda$.

Indeed for highest weight $W$ divide on the left by $z^{W/2}$ and pass to $\tau=2z^{3/2}/3$, so $\partial_z=\sqrt z\,\partial_\tau$. The resulting polynomial in $\partial_\tau$ has coefficients polynomial in $\tau^{-1}$ and constant part $\sigma(1,\partial_\tau)$. Differentiating a prefactor instead of the phase costs exactly one $\tau^{-1}$. Strip $e^{i\lambda\tau}$ from the $q_\lambda$ independent series of §3, obtaining a basis with distinct leading powers by elimination. If $\sigma(1,\xi)$ vanishes to order $s$ at $i\lambda$, a term $\partial_\tau^s$ with constant nonzero coefficient remains after the shift. Thus the minimum $h$ of $l+j$ in the shifted operator $\sum b_{lj}\tau^{-l}\partial_\tau^j$ is at most $s$. Each leading exponent must be a root of the nonzero polynomial
$\sum_{l+j=h}b_{lj}x^{\underline j}$
of degree at most $s$. This proves the rule. It uses independence of the formal series, a stronger statement than survival of the physical sum.

**Recurrences.** There are no exceptional nonnegative indices. Use C1449 §5, “No exceptional indices”, with the compact law of $T^2$. The law has no atom at zero by §4. This preserves the original degree $d$. Let
\[
 \Theta=(u\partial_u-\beta)/3,\qquad
 C(u)=u_+^\beta\sum_{m\ge0}\frac{(-1)^m a_m}{9^m(2m)!}u^{3m}.
\]
From a width $b$ recurrence in §1 one gets the operator
\[
 \sum_{j=0}^b u^{3(b-j)} P_j(\Theta-j)(-9)^j(2\Theta)^{\underline{2j}} . \tag{4}
\]
It kills $C$ by taking the coefficient at index $m+b$, with all lower indices killed by the falling factorials. The endpoint statement of §5 applies. Transport (4) to $\mathcal A$. For $B=z+\xi^2$ the top weight is $6b+3d$ with polynomial
\[
 \left(\frac{B\xi}{3}\right)^d B^{3b}
 p\left(\frac{-4\xi^2}{B}\right).
\]
It is nonzero since the argument of $p$ is nonconstant. At $z=1$ and $0<\lambda<1$ this argument has nonzero derivative at $i\lambda$ and takes the value $h(\lambda)^2$. All prefactors are units there. The multiplicity rule gives the asserted divisibility in §1, whence $b\ge r$. At zero it gives the additional inequality $d+2\operatorname{ord}_0p\ge q_0$. In particular the degree of a minimum-width recurrence is at least $q_0$. The sparse bound follows from the positive roots counted with multiplicity. For complex coefficients take a nonzero real or imaginary part and use Descartes' rule. Section 2 gives equality in both width and shift count.

**Characteristic order.** Suppose a rational differential operator of order $a$ kills $\phi$. Clear denominators and pass to Euler form, multiplying by a power of $t$ if needed. Since $\phi$ is even, the even and odd coefficient parts kill it separately. Remove a common factor $t$ from the odd part and choose one nonzero relation
$\sum c_{jl}t^{2j}(t\partial_t)^l$, $l\le a$. For $C$ substitute $t^2=u^3/9$ and $t\partial_t=(2/3)(u\partial_u-\beta)$. Transport as above and let $L=\max\{2j+l:c_{jl}\ne0\}$. The top part of weight $3L$ at $z=1$ is
\[
 \frac{(1+\xi^2)^{3L/2}}{3^L}
 \sum_{2j+l=L}c_{jl}\left(\frac{2\xi}{\sqrt{1+\xi^2}}\right)^l .
\]
Take the positive square root along the interior imaginary segment. The polynomial in the variable $2\xi/\sqrt{1+\xi^2}$ has degree at most $a$ and is nonzero, because a given $l$ determines $j$ there. The argument is locally invertible and takes distinct values $ih(\lambda)$ at the interior points $i\lambda$, **including zero**. The multiplicity rule gives $a\ge\sum_{|\lambda|<1}q_\lambda=D-2$. Section 2 proves equality.

## 7. Independent local check and a density consequence

A direct calculation on the sphere (independent check by Sol) separates the two terms which (2) gave only in aggregate. In the example write $\kappa=r/6$, $d_0=2/r$, $s$ for the signature and $X=\sqrt{1-Q}\,X_0+v$ in tangent coordinates at either point. Put $Q=\|v\|^2$, $F=\|v_+\|^2-\|v_-\|^2$. The measure factor is $(1-Q)^{-1/2}$, and
\[
 T=h+\tfrac32 d_0 F+\sum w_i v_i^3
       -\tfrac38 hQ^2-\tfrac34d_0 QF+O(\|v\|^6).
\]
For $t>0$, after scaling $v$ by $t^{-1/2}$, the normalized quadratic contractions have covariance $\pm i\kappa$ on the two tangent blocks. In particular $Q,Q^2,QF$ contract to $i\kappa s,(i\kappa)^2(s^2+6),(i\kappa)^2 5s$. In a block $B$ of size $l$ and mass $p_B$ the real unit Gaussian has covariance $P_{ij}=\delta_{ij}/w_i-1/p_B$. Its squared cubic has expectation
\[
 M_B=\sum_{i,j\in B} w_iw_j(6P_{ij}^3+9P_{ii}P_{jj}P_{ij})
 =15\sum_{i\in B}w_i^{-1}-\frac{6(3l-2)+9l^2}{p_B}.
\]
Thus the coefficient relative to the leading term, in units $i\kappa/t$, is
\[
 \frac{7s}{4}+\frac{5}{64}(s^2+6)+\frac{\kappa^2}{2}(M_+-M_-).
\]
The singleton gives $(-3,0,6408/13,-33/4)$ and the triple $(1,64,392/13,31/12)$ for $(s,M_+,M_-,\text{coefficient})$. The corrections have common phase $e^{3\pi i/4}$ and relative sizes $99:31$. Their sum agrees with §4 since $(65/6)\kappa=80r^3/27$.

More explicitly the density near $h$ is
\[
 \frac{(2\pi\kappa)^{3/2}}{|S^3|\Gamma(5/2)}
 \frac{65\kappa}{6}(h-x)_+^{3/2}
 \quad\bmod C^2 .
\]
Indeed localize smoothly near $h$, equal to one there. The leading transform of the cutoff one-sided power has phase $e^{-5\pi i/4}$ for positive time, by the Gamma integral with a vanishing positive damping. The residual transform is $O(|t|^{-7/2})$, integrable even after multiplication by $t^2$. In particular this collision is $C^1$ and fails to be $C^2$.

## 8. Consequences and Mystery ledger · ej + tt

- C1451 supplied the hardness without any general assumption on collisions. Section 4 now gives unrestricted NP membership for the positive rational whitened model at $2/\sqrt3$, since a labelled subset of mass $1/4$ is a certificate in both directions of the equivalence. Together these give NP-completeness even without a cardinality promise. This says nothing about exact detection from noisy observations. The baseline coefficient can vanish. On distinct lengths the skewness recurrence width is exactly one less than the phasor width by §1 and C1449. The balanced deficit is therefore identical, with the same reduction type. For general lengths guess one occupation vector with strictly positive signed sum less than one to count skewness width in #P.
- Settled. Each of the two constant signs contributes an Airy wave. Neither has positive radius on the centered sphere. The substitutions in §6 remove exactly those two and account separately for zero in differential order and recurrence width. Every other collision contributes its full multiplicity to order.
- Settled. The calibrated first delay in §4 survives direct tangent contraction with positive ratio $99:31$ in §7. See `2026-12-12-two-way-delay.md` for the exact comparison across the Bessel and Airy models at every two-way collision. The sharp delay there can be arbitrarily large even with two distinct occupations, and is controlled instead by the number of differing entries.
- Open. The uniform ceiling in §4 is sufficient, with no claim to sharpness. As in C1449 §7 the normalized derivative determinant has a confluent Vandermonde valuation. Changing the rows from $z^{-j/2}\partial_z^j$ to $\partial_\tau^j$ is triangular with diagonal one. Thus if the echelon delays at each frequency are $K_{\lambda,i}$, the sum of $\binom{q_\lambda}2+\sum_i K_{\lambda,i}$ over the frequencies is bounded by $\lfloor D(D-1-n)/6\rfloor$. One may subtract the minimum $2\sum_\lambda\binom{q_\lambda}2$ and add $q_\lambda-1$ for an individual bound. The optimal physical delay for more than two occupations remains open.
- Review. The fresh reader accepted the three main claims and identified a gap in retaining the degree of an eventual recurrence when clearing exceptional indices. C1449 §5 now proves extension to all indices without any degree increase, used above. The two-way result passed a separate cold review. The literature comparison in `2026-12-12-airy-audit.md` is partial. No priority verdict or public release.
