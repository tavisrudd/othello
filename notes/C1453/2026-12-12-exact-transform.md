# C1453 · Exact moment prefixes and their reverse maps

12 December 2026 · Private research for Ergodis C1669. No timing or priority claim. The raw phasor calculation adapts §§4.1–2 of the supplied algorithmic research packet. The new scaling of the sphere transform combines its §4.3 triangular check with C1445 `2026-12-11-fast-weighted-moments.md` §§2–3. C1449 and C1452 establish sharp recurrence lower bounds independently of any algorithm here.

## 1. Cost model and results

Inputs are positive integer numerators $b_i$, total $B=\sum_i b_i$, normalized weights $w_i=b_i/B$, prefix index $M\ge1$ and, for a gradient, integer loss coefficients $\ell_0,\ldots,\ell_M$ with common positive denominator in the formula $\mathcal L=\sum_j\ell_j m_j/E$ ($E$ is the supplied denominator). Let $L$ be the least common multiple of the numerators of the **reduced** weights, and put
\[
 h=\log_2(2+E+\sum|\ell_j|),\qquad
 s_H=1+\log_2(2M)+M\log_2 B,\qquad
 s_T=M\log_2(2BL(n+6M)).
\]
Use $h=O(1)$ when computing only moments. A prefix includes index zero. All-zero gradients at $M=0$ and the zeroth moment one are immediate. The models are the squared length $H$ of a planar walk with independent uniform directions and the whitened centered cubic $T$ of C1452, with $n\ge3$ for the latter. In particular this is the heteroscedastic Gaussian model of C1445 for unequal weights.

| Output | Arithmetic operations | Bit operations with fast integer multiplication |
|---|---:|---:|
| $m_j=\mathbb E H^j$ or prefix and gradient of a rational linear loss | $\widetilde O(n+M)$ | $\widetilde O((n+M)(s_H+h))$ |
| $m_j=\mathbb E T^{2j}$ or prefix and gradient of a rational linear loss | $\widetilde O(n+M)$ | $\widetilde O((n+M)(s_T+h))$ |

Explicitly $T=\sum x_i^3/\sqrt{w_i}$ for $x$ uniform on the unit sphere perpendicular to $(\sqrt{w_i})_i$. The arithmetic column counts ring operations on the moment and reverse maps. Modulus selection, integer preprocessing, gcds and exact reconstruction are charged in the bit column.

The gradient is for a specified algebraic extension with the normalization held fixed. On the simplex it represents all directional derivatives with $\sum\delta_i=0$. For positive unconstrained inputs $b$ the chain rule is $(g-\mathbf1(w^t g))/B$ for the weight gradient $g$. This only requires writing a common denominator and a dot product, covered by the bounds. A derivative of a discrete rescaling factor such as an LCM is never used.

The bit bounds include output, conversion of the given common weights to reduced form, and a prime search. Independently encoded rationals can first be put over common denominators using product trees and exact integer arithmetic. Charge the resulting common input sizes, with no assumption about cancellation. The tilde hides logarithmic factors. A ring element uses $O(s+h)$ bits for the indicated row. Standard quasi-linear integer multiplication and division suffice. Polynomial multiplication of length $m$ modulo a prime power of bit length $s'$ costs $\widetilde O(m(s'+\log(2m)))$ by packing canonical residues into digits of $2s'+\lceil\log_2(2m)\rceil$ bits, multiplying, unpacking and reducing. This removes any need for roots of unity in the ring. The product and remainder trees, truncated division by a unit series, and precision doubling for elementary series use quasi-linear work in this model. In particular inversion $V\gets V(2-UV)$ doubles correct precision. Compute $\log F$ by integrating $F'/F$, and $\exp f$ by $V\gets V(1+f-\log V)$ with initial value one. A monic polynomial remainder uses reversal and series inversion with constant one. Repeated evaluation points are harmless. None of these routines calls for dividing by differences of evaluation points.

## 2. The planar walk

Let $A_j=B^{2j}m_j$. Expanding the squared modulus and averaging gives
\[
 A_j=\sum_{\sum k_i=j}\binom j{k_1,\ldots,k_n}^2\prod b_i^{2k_i},\qquad
 0\le A_j\le B^{2j}.
\]
Integrality follows directly, the bound from the triangle inequality. Write $U(z)=\sum_{j=0}^M z^j/(j!)^2$ and $c_k=[z^k]\log U$. Up to order $M$,
\[
 F(z)=\sum_j \frac{A_j}{(j!)^2}z^j=\prod_i U(b_i^2 z),\qquad
 [z^k]\log F=c_k\sum_i b_i^{2k}.
\]
One product tree $Q=\prod_i(1-b_i^2 z)$ gives the power sums as $-zQ'/Q$. Use the coefficientwise product and exponentiate. For forward recovery choose a prime $p>M$ and $P=p^a>B^{2M}$ with $a\ge1$. Use $p=2$ when $M=1$ or choose an odd prime for simultaneous signed lifts. For $M>1$ sieve up to $2M$ and use Bertrand's postulate. All series divisors are units and canonical residues give the integers exactly. Even for $B=1$ this works with $a=1$. No division by $B$ is needed in the modular ring.

For a loss compute the derivative of the integer expression
\[
 S=\sum_j\ell_j B^{2(M-j)} A_j
\]
**holding $B$ fixed**. Put $f_j=[z^j]F$, $v_j=\ell_j B^{2(M-j)}(j!)^2$ and
\[
 q_k=c_k\sum_{j=k}^M v_j f_{j-k},\qquad
 g_i^*=2b_i\sum_{k=1}^M kq_k (b_i^2)^{k-1}.
\]
These are the derivatives by $dF=F\,d\log F$. Use a reversed convolution and multipoint evaluation. The ambient weight gradient is $g_i^*/(E B^{2M-1})$. Each $\partial_{b_i} A_j$ is at most $2j B^{2j-1}$, for example by differentiating the angular polynomial and bounding the other $2j-1$ factors by $B$. Thus take
\[
 P>\max\{B^{2M},\,4B^{2M-1}\sum j|\ell_j|\}.
\]
The strict second inequality gives unique centered lifts even with mixed signs. The smaller forward bound can fail for derivatives. In `phasor/` a fourth power at $b_1=2$ has value $16$ and derivative $32$. Modulo $27$ the derivative lifts to $5$. This is a fixed-total derivative before the simplex correction.

**Output cost.** At $b=(1,B-1)$ with prime $B>2M$, $A_j\equiv\binom{2j}{j}\pmod B$ by Vandermonde, hence the reduced denominator is $B^{2j}$. This gives $\Omega(M^2\log B)$ bits just for the prefix in the worst case. The bit bound is tight up to logarithmic factors on this family. A relative perturbation of the normalized weights themselves bounded in absolute value by $\eta<1$ changes each phasor moment by a factor between $(1-\eta)^{2j}$ and $(1+\eta)^{2j}$ by positivity and homogeneity. That bound does not certify a floating implementation using logarithms and exponentials.

## 3. Remove the radial factor before modular reduction

Let
\[
 y_i=1/w_i,\quad x_i=L y_i\in\mathbb Z,\quad
 D_j=\prod_{v=0}^{3j-1}(n-1+2v),\qquad Z_j=D_j m_j .
\]
Here $m_j=\mathbb E T^{2j}$. Let $C=\sum_i\sqrt{y_i}\,G_i^3$ for independent standard normals $G_i$. Orthogonal decomposition as in C1445 gives
$C=G^3+3GR^2+R^3T$, with independent standard normal $G$, chi-square $R^2$ of $n-1$ degrees of freedom and sphere variable $T$. Let $P_m(y)=\mathbb E C^{2m}$, a homogeneous integer polynomial of degree $m$ by independence and parity. Put $k=m-j$. Direct expansion gives
\[
 P_m(y)=\sum_{j=0}^m H_{mj}Z_j,\qquad
 H_{mj}=\binom{2m}{2j}\sum_{l=0}^{2k}\binom{2k}{l}3^l
 (6k-2l-1)!!\prod_{v=0}^{l-1}(n-1+6j+2v).
\]
Use $(-1)!!=1$. The radial expectation contained a factor $D_j$ in **every** term of column $j$. Thus $H$ is unit lower triangular over the integers. The polynomial extension $Z=H^{-1}P$ has integer coefficients with total degrees at most $j$ in row $j$, even off the normalized reciprocal locus. Its degree-$j$ homogeneous part is exactly $P_j$. In particular
\[
 U_j=L^j Z_j\in\mathbb Z,\qquad m_j=\frac{U_j}{L^j D_j}.
\]
The scaled triangular entries are $L^{m-j}H_{mj}$ and the raw inputs are $P_m(x)$. This is also a direct slower oracle. Entry construction by the displayed sum takes $O(M^3)$ arithmetic operations with factorials, pairings and consecutive products precomputed or updated. Intermediate sizes have the bounds below.

**Coefficient sizes.** Use the coefficient one-norm and
\[
 A=16(2M)^2(6M)^3(n+6M)^2,\qquad W=2A .
\]
Then $H_{mj}\le A^{m-j}$. Bound the first binomial by $(2M)^{2k}$, the sum of the binomial and power-of-three factors by $16^k$, the Gaussian moment by $(6M)^{3k}$ and the radial product by $(n+6M)^{2k}$. Likewise $\|P_m\|_1\le n^{2m}(6M)^{3m}\le A^m$ by expansion and pairings. The triangular recursion gives $\|Z_m\|_1\le W^m$ by induction since $1+\sum_{j<m}2^j=2^m$. Consequently
\[
 |Z_m(y)|\le(WB)^m,\qquad
 |\partial_{w_i} Z_m(1/w)|\le m B(WB)^m .
\]
Indeed $1\le y_i\le B$ and the chain factor is $-y_i^2$. The same coefficient bound with an extra $L^m$ controls integer forward substitution. Also $D_M\le(n+6M)^{3M}$. These estimates avoid a product of all the triangular diagonals.

## 4. Scaled inverse-factorial conversion

The fast algorithm computes these same integers **without** building the triangular matrix. Let
\[
 \mathcal B_d(f)=\sum_{j=0}^M
       f_j z^j\bigg/\prod_{i=1}^j(1+d_i z)\pmod{z^{M+1}},
 \quad
 d_i=L(i/2+(n-2)/4),\qquad e_i=-Li.
\]
Use $A(u)=\sum_j (6j-1)!!\,u^j/(216^j(2j)!)$, and let $I$ be the coefficient list of the universal column $I_0$ of C1445, scaled by $L^j$ in degree $j$. For the raw list $R=[\prod_i A(x_i u)]_{\le M}$ set
\[
 \boxed{\quad U_j=216^j(2j)!\,
 \left[\mathcal B_e^{-1}\left(
 \frac{\mathcal B_d(R)}{\mathcal B_d(I)}\right)\right]_j .\quad} \tag{1}
\]
**Polynomial extension lemma.** For fixed $L,n$ formula (1) gives the scaled triangular solution as a polynomial in arbitrary inputs $x_i$. Its dependence on the raw list $R$ is linear. To see it even before imposing weight normalization, the triangular columns of §3 in exponential-series coordinates are
\[
 \sum_{m\ge j} H_{mj}\frac{v^m}{216^m(2m)!}
 =\frac{v^j}{216^j(2j)!}
 \mathbb E_G\!\left[e^{tG^3}(1-6tG)^{-(n-1)/2-3j}\right],
 \qquad t^2=v/216.
\]
Indeed expand both factors, use $2^l((n-1)/2+3j)_l$ for the radial suffix in $H_{mj}$ and take Gaussian moments. This is a formal series identity. The column conversion in C1445 §§2–3 acts on **each** column, sending the unscaled basis to inverse falling factorials after division by the universal column. Equivalently the first-order operator $H_0=v^{-1}-(v/2)\partial_v+(2-n)/4$ sends the normalized column $I_j$ (the right side times $216^j(2j)!$) to $jI_j+I_{j-1}$ for $j\ge1$. The first factorial conversion intertwines $H_0$ with multiplication by $1/z$ on positive-order inputs. The restriction $j\ge1$ avoids the constant-term endpoint. Replacing both formal variables by $L$ times themselves now gives (1). Equivalently $\mathcal B_{Ld'}((L^j f_j)_j)(z)=\mathcal B_{d'}(f)(Lz)$. This is an identity over the rationals before reduction. In particular it holds for independent polynomial variables $x_i$, so polynomial adjoints are valid for the same extension as in §3.

Choose a prime $p>6M+3$ of size $O(M)$ by sieving to $2(6M+3)$. Take $P=p^a$ strictly larger than
\[
 2 D_M L^{M+1}(1+\sum|\ell_j|)(M+1)B(WB)^M . \tag{2}
\]
The exponent may be overestimated within a constant factor in bit length or chosen by repeated squaring of the modulus until it exceeds the bound. This costs quasi-linear bit work at the final scale. Use only the following operations modulo $P$.

1. Compute $x_i$ by exact integer arithmetic before reducing. Use power sums of $x_i$ as in §2 and the coefficients of $\log A$ to obtain $R$. No division by $x_i$ occurs.
2. Use the series $y=(v-1)\sqrt{(v+2)/3}$ about $v=1$. Revert by Newton iteration with derivative one at the origin and unit square root branch. By C1445 §3B the universal entry is
\[
 I_j^{\rm list}=L^j(2j-1)!!\,6^{-j}
 [y^{2j}]v(y)^{-(n-1)/2}v'(y).
\]
Here $I_j^{\rm list}$ denotes the $j$th entry of $I$, not a separate column. Compute $v$ through degree $2M+1$. Newton, square root and the logarithm and exponential for the signed half-power require only units at the constant term and integer divisors covered by the prime bound.
3. For each factorial conversion clear its unit denominator. A split after $h$ coefficients gives numerator $N=N_1 Q_2+z^h N_2$, with $Q_2=\prod_{i=h}^M(1+d_i z)$ for the first conversion. The left block uses shifts $1,\ldots,h-1$ and the right one $h+1,\ldots,M$. Invert by $N_1=N/Q_2\bmod z^h$ and subtraction. Dividing the difference by $z^h$ just removes $h$ zero coefficients. Recurse on the balanced halves in either direction. Use the same rule for $e$. No differences of the shifts occur as divisors. Divide by $\mathcal B_d(I)$, whose constant is one, and restore the integer factors in (1).
4. Lift $U_j$ to integers and return $U_j/(D_j L^j)$, reducing by a gcd if desired. The estimate in §3 proves the unique lift. In particular $p$ can divide $L$, $B$, or some $D_j$. A modular method dividing by any of them would have required additional restrictions.

**Adjoint.** Form the loss numerator
\[
 S=\sum_j \ell_j(D_M/D_j)L^{M-j}U_j=E D_M L^M\mathcal L
\]
where the quotients are integer suffix products. Reverse the linear conversion (1) with the displayed coefficients as seeds. More explicitly transpose each multiplication by a fixed series with a reversed convolution, transpose truncation by zero padding, and transpose a shift by the opposite truncating shift. A division by a fixed unit uses multiplication by its precomputed inverse. The two recursive conversion trees therefore reverse node for node at the same asymptotic cost. Let $v_j$ be the resulting adjoints of $R_j$. Differentiating the raw product gives
\[
 q_k=[u^k]\log A(u)\ \sum_{j=k}^M v_j R_{j-k},\qquad
 G_i^*=-x_i^2\sum_{k=1}^M kq_k x_i^{k-1}.
\]
Thus $G_i^*=-x_i^2\partial_{x_i} S=E D_M L^{M+1}\partial_{w_i}\mathcal L$, with $L$ fixed. Compute by convolution and multipoint evaluation as in §2. The derivative bound of §3 gives $|G_i^*|<P/2$ by (2). Divide after signed lifting, in the rationals. This is a reverse pass for one scalar loss. A full Jacobian requires accounting for the larger output.

All ring precisions are $O(s_T+h)$ bits. Computing reduced numerators and their LCM by gcds and exact products fits the same per-input charge. Integer products forming common bounds and denominators have at most the stated bit length up to constant factors. Hence the second row in §1 follows, with no assumption on a special FFT prime, numerical evaluation of an integral or precision of a floating-point series division.

## 5. The sphere denominator can cost this much

Every pure power $y_i^j$ in the top part of $Z_j$ has coefficient $(6j-1)!!$. Choose $n-1$ distinct primes $p_i>\max(n,6M)$ as the first $n-1$ input numerators. Choose the last integer $b_n\in[1,n]$ so that none of the primes divides the total $B$. This is possible because each excludes at most one candidate. Then $y_i=B/p_i$ has valuation $-1$ at $p_i$, and all other $y$'s have nonnegative valuation there. For $j\le M$ the pure power is the only term of valuation $-j$ in $Z_j$, with unit coefficient. Thus $v_{p_i}(m_j)=-j-v_{p_i}(D_j)$ exactly. Thus the reduced denominator of $m_j$ is divisible by $(\prod_{i<n}p_i)^j$.

Here $L$ lies between $\prod p_i$ and $n\prod p_i$, and $\log(B(n+6M))=O(\log L)$ on this family. The exact prefix alone requires $\Omega(M^2\log L)$ bits. For $M\ge n$ this matches the upper bound up to logarithmic factors. This is a worst-case comparison for exact rational output. There is no claimed lower bound of that size for every input or for rounded answers.

## 6. Checks and Mystery ledger · ej + tt

- The independent calculation in `sphere/` (b8315f2c1) checked seven input vectors through degree ten, 42 moments by four methods and every entry of the reverse linear centering check. The empirical denominator bound follows from the integer triangular proof in §3. The skipped modular inverses in §4 explain why no exclusion of primes dividing $L$ or $D_j$ is required.
- The independent modular checks in `phasor/` (c2c1debe5) and `scaled/` (c9341681b) use small correctness oracles. The phasor checks include 251 directional comparisons across 83 cases. The scaled sphere checks include 33 positions, 40 losses and 253 coordinates per precision, including $23$ dividing both the scale and radial factors. Their test precisions use oracle information. The production bounds in §§2 and 4 are independent of that information. Replayed all three committed hash manifests and checks locally.
- A fresh reader verified the algebra and bit bounds including the off-simplex extension. The extra factor $L$ in the signed gradient denominator and the exact valuation in §5 are essential distinctions from simply knowing the moment denominators.
- Still open. No claim of near-optimal bit cost when $n\gg M$, no timing or floating stability guarantee, and no estimate of the precision needed to infer nearly coincident weights from noisy moments. Common input denominators can be large. Use the separate finite-time bounds for approximation questions.
