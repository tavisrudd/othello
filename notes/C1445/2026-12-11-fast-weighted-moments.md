# C1445 · Fast moment generation and inversion despite exponential recurrence width

11 December 2026 · cubic-threefolds · private research after the supplied skewness_k3_combined_research_packet.zip. Archive SHA-256 `5985a7a3cc042e8d9c13e2cab341d4792425c63bb9dcc6f45917404fa25d5852`. Read the entire TeX source, README, script and supplied output. The weighted phasor argument in §§5 and 7 of the packet suggested comparing width to the cost of a finite prefix. Its weighted walk and the weighted skewness sphere below are different problems. Results below are proof candidates, with no implementation, benchmark or priority claim.

## 1. The separation

Fix $n\ge3$, $p_i>0$, $\sum_i p_i=1$. Use the metric $\sum p_i\,dx_i^2$ and its uniform probability measure on
\[
 \sum p_i X_i=0,\qquad \sum p_i X_i^2=1.
\]
Write $T=\sum p_i X_i^3$, $\mu_k=\mathbf E T^k$ and $a_j=\mu_{2j}$. At equal weights this is ordinary divisor-$n$ Gaussian sample skewness. At unequal weights this uniform sphere arises from independent Gaussians of variances $1/p_i$ after weighted centering and normalization. Weighting iid observations in the usual way generally gives another law.

**Fast prefix.** Given the weights, compute $a_0,\ldots,a_M$ in
\[
 O\big(\mathsf M(n)\log(2n)+\mathsf M(M)\log(2M)\big)
\]
arithmetic operations for $M\ge1$, where $\mathsf M$ is a regular polynomial multiplication cost. At equal weights represented just by $n$, the first term disappears. All calculations use characteristic zero and formal series with rational constants. With fast polynomial arithmetic this is quasi-linear. No claim about coefficient bit lengths, floating-point stability, or the cost of writing an exact large rational in bits is implicit.

**Inverse.** For known $n$, the first $n-1$ nontrivial even moments suffice to reconstruct the monic polynomial of the weights, in the same arithmetic bound. This holds even at coincident weights. The count is generically sharp for continuous scalar measurements on an open chamber. Finding numerical roots and separating near-coincidences cost extra.

**Sharp width.** Group equal weights in classes of sizes $n_1,\ldots,n_s$ and set $D=\prod_i(n_i+1)$. Suppose distinct class-count vectors give distinct subset sums, with complementary values paired on squaring the critical height. In other words there are no collisions beyond those from within-class permutations and complementation. The least width among nontrivial polynomial-coefficient linear recurrences on $a_j$ valid eventually is
\[
 w=\lfloor D/2\rfloor-1.
\]
The least number of terms is $w+1$. The upper bound works with accidental coincidences too. At equal weights $w=\lfloor(n-1)/2\rfloor$. At generic distinct weights $w=2^{n-1}-1$. A width lower bound for one scalar recurrence can thus coexist with a fast algorithm even for exact recovery of the input.

## 2. One formal integral for removing the mean

Let $Y_i$ be independent centered real Gaussians of variance $1/p_i$. Their weighted mean $B$ is standard normal, independent of the weighted residuals $\rho X_i=Y_i-B$. The squared radius $\rho^2$ is chi-square with $n-1$ degrees of freedom and independent of $X$. Hence
\[
 \sum p_iY_i^3=B^3+3B\rho^2+\rho^3 T.
\]
All expectations of exponentials below mean coefficientwise Gaussian moments. An ordinary moment generating integral of a cubic need not exist. Put $\alpha=(n-1)/2$, $t^2=1/(216x)$ and
\[
 A(u)=\sum_{j\ge0}\frac{(6j-1)!!}{216^j(2j)!}u^j,\qquad
 R(x)=\mathbf E\exp\left(t\sum p_iY_i^3\right)=\prod_i A(1/(p_i x)).
\]
Here $(-1)!!=1$. Expanding the centered cubic and integrating the radius gives the factor $2^{3j}(\alpha)_{3j}(1-6tB)^{-\alpha-3j}$ from $\rho^{6j}e^{3tB\rho^2}$, where parentheses denote rising factorials. Odd terms vanish by symmetry. Thus
\[
 R(x)=\sum_{j\ge0}c_j I_j(x),\qquad
 c_j=\frac{(\alpha)_{3j}}{27^j(2j)!}a_j,\qquad
 I_j=x^{-j}\mathbf E_B[e^{tB^3}(1-6tB)^{-\alpha-3j}]. \tag{1}
\]
In particular $I_j=x^{-j}(1+O(x^{-1}))$.

With $v=1-6tB$ and $\phi(v)=v^3-3v+2$, the same Gaussian expansion reads
\[
 I_j=\sqrt{3x/\pi}\int_{v\sim1}e^{-x\phi(v)} v^{-\alpha}(xv^3)^{-j}\,dv. \tag{2}
\]
The integral symbol means the expansion at the local minimum, never an integral on the whole real axis. A rigorous convention is to restrict to a fixed small interval around 1. Set $v=1+u/\sqrt{6x}$. Taylor expansion at $x^{-1/2}=0$ gives (1) to every order. On this interval the exponent is bounded above by $-c u^2$ for some $c>0$, and each fixed number of parameter derivatives costs at most a polynomial in $u$ times a Gaussian. One may insert a smooth cutoff equal to one near the minimum, with derivatives of the cutoff contributing exponentially small tails. This also justifies termwise differentiation and integration by parts.

### A first-order operator on all the columns

Let
\[
 H=x+\tfrac12 x\partial_x+\tfrac{2-n}4 .
\]
For every $j\ge1$,
\[
 (H-j)I_j=I_{j-1}. \tag{3}
\]
Indeed with the full integrand of (2) including its prefactor denoted by brackets, integration of the derivative in $v$ after multiplication by $v$ gives
$3x\langle v^3-v\rangle=(1-\alpha-3j)\langle1\rangle$.
Applying $H-j$ under the integral and subtracting $xv^3$ leaves
$-3x(v^3-v)/2+(3-n)/4-3j/2$, whose integral is zero.

Define the triangular change of basis
\[
 \mathcal T(x^{-k})=\prod_{i=1}^k\left(z+\frac i2+\frac{n-2}{4}\right)^{-1}.
\]
The empty product is one and all outputs are expanded at $z=\infty$. For $k\ge1$, $\mathcal T H(x^{-k})=z\mathcal T(x^{-k})$. The restriction to strictly negative powers is essential. By (3) it applies to every column except $I_0$, giving
\[
 \boxed{\frac{\mathcal T R}{\mathcal T I_0}
  =\sum_{j\ge0}\frac{c_j}{(z-1)(z-2)\cdots(z-j)}.} \tag{4}
\]
All series transformations preserve the filtration. The first $M+1$ coefficients on either side involve no higher moments.

## 3. Fast algorithms in both directions

**A. Raw series.** Put $u=1/x$, $q_j=\sum_i p_i^{-j}$, $Q(u)=\prod_i(1-u/p_i)$. Compute $Q$ by a product tree. Then
\[
 -u Q'/Q=\sum_{j\ge1}q_j u^j,\qquad
 \log R=\sum_{j\ge1}q_j [u^j]\log A(u)\,u^j.
\]
The second expression means coefficientwise multiplication of the two sequences. At equal weights simply use $q_j=n^{j+1}$. Coefficients of $A$ have a constant-cost successive ratio. Use formal logarithm and exponential, truncating at $M$ throughout.

**B. The one universal column.** Revert $y=(v-1)\sqrt{(v+2)/3}$ at $v=1$. Then $\phi(v)=3y^2$ and
\[
 [x^{-k}]I_0=\frac{(2k-1)!!}{6^k}[y^{2k}]v(y)^{-\alpha}v'(y).
\]
This is a Gaussian moment. Use Newton iteration through degree $2M+1$ on the displayed equation with the branch of the square root equal to one. The derivative with respect to $v$ is one at the centre. Each doubling uses arithmetic of series, including an ordinary unit square root. There is no arbitrary series composition or general series reversion subroutine. Compute $v^{-\alpha}$ by formal logarithm and exponential.

**C. Both factorial conversions.** For either list of shifts $b_i=i/2+(n-2)/4$ or $b_i=-i$, set $w=1/z$. The map in question is
\[
 (s_0,\ldots,s_M)\longmapsto
 \sum_{j=0}^M s_j w^j\Big/\prod_{i=1}^j(1+b_iw)\pmod{w^{M+1}}.
\]
Clearing the full denominator gives an ordinary polynomial of degree at most $M$. At a split after the first $h$ coefficients its form is
$P=P_L Q_R+w^h P_R$, where $P_L$ clears factors $1,\ldots,h-1$, $Q_R$ is the product of factors $h,\ldots,M$, and $P_R$ uses the shifts $h+1,\ldots,M$ with coefficients starting at $s_h$. This also gives the inverse. Compute $P_L=P/Q_R\bmod w^h$, subtract, divide by $w^h$ and recurse. All denominators have constant coefficient one. Balanced subdivision and a product tree give $O(\mathsf M(M)\log(2M))$ operations in either direction.

**D. Output.** Apply the first conversion to $R,I_0$, divide, invert the second conversion and rescale by (1). This proves the prefix bound. Checks at first order give
\[
 [x^{-1}]R=5q_1/144,\quad [x^{-1}]I_0=(3n^2+6n-4)/144,\quad
 a_1=\frac{15(q_1-1)-9(n-1)(n+3)}{(n-1)(n+1)(n+3)} .
\]
At equal weights this reduces to $6(n-2)/((n+1)(n+3))$.

**E. Inversion.** Reverse D and take $\log R$. Every nonconstant coefficient of $\log A$ is strictly positive. Indeed Gaussian pairings on $2j$ labeled cubic vertices with three distinguished stubs at each vertex are counted by $(6j-1)!!$. The exponential formula for the partition into connected components makes the logarithm count connected pairings with the same positive scaling. Such a pairing exists for every $j\ge1$, by a cycle through the vertices (two parallel edges for two vertices) and a perfect matching of the remaining stubs. Every component has even order. Thus we recover $q_1,\ldots,q_{n-1}$ by scalar divisions. Compute the coefficients through degree $n-1$ of
$Q=\exp(-\sum_{j\ge1}q_j u^j/j)$.
For the reciprocal weights the last elementary symmetric functions satisfy $e_{n-1}=e_n\sum_i p_i=e_n$, fixing the last coefficient with its sign. The desired monic polynomial is $Q$ divided by its leading coefficient. On a chamber of ordered distinct weights the domain has dimension $n-1$. Fewer continuous real outputs cannot be injective there by invariance of domain. Even with exact moments, repeated roots make numerical recovery delicate.

## 4. Why a minimal recurrence can still be exponentially wide

For a subset $A$ write $X_A=\prod_{i\in A}X_i$, $p(A)=\sum_{i\in A}p_i$ and $m_A(k)=\mathbf E[X_A T^k]$. In particular $m_\varnothing(k)=\mu_k$. Only $|A|\equiv k\bmod 2$ need be kept. For nonempty $A$ and $k\ge1$ we have
\[
 \begin{aligned}
 &(3k+n+|A|-3)p(A)m_A(k)\\
 &=-3k\left(\sum_{i\in A}p_i m_{A-i}(k-1)+
                  \sum_{i\notin A}p_i m_{A+i}(k-1)\right)
 -\sum_{i\in A}p_i\sum_{j\in A-i}m_{A-i-j}(k). \tag{5}
 \end{aligned}
\]
Indeed $\Delta X_i=-(n-2)X_i$,
$\langle\nabla X_i,\nabla X_j\rangle=\delta_{ij}/p_i-1-X_iX_j$
and $\langle\nabla X_i,\nabla T\rangle=3(X_i^2-1-X_iT)$. Integrate the divergence of $X_{A-i}T^k\nabla X_i$ and sum over $i\in A$ with weight $p_i$. Eliminate the squares by
$\sum_{i\in A}p_i X_i^2X_{A-i}=-\sum_{i\notin A}p_i X_{A+i}$.
This proves (5).

**Solving the empty slot.** For even $k\ge2$ start from the odd block at $k-1$. Ascend in $|A|$ to compute the even block at $k$, provisionally setting the empty slot to an unknown $s$. A pair has coefficient $-1/(3k+n-1)$ on $s$. At $k+1$ the singleton equations give
\[
 (3(k+1)+n-2)p_i m_i(k+1)
 =-3(k+1)\left(p_i s+\sum_{j\ne i} p_j m_{ij}(k)\right).
\]
Sum over $i$. The left side vanishes identically by centering. The coefficient inside the summed parentheses is
$1-(n-1)/(3k+n-1)>0$, using $\sum_i p_i=1$. Thus $s$ is uniquely determined. Complete the odd block in order of increasing size. This gives both the scalar output and the next state by rational linear operations on the current odd block.

Within-class permutations identify coordinates having the same count vector. The number of odd count vectors in the box is $\lfloor D/2\rfloor$, by evaluating the box enumerator at $1,-1$. The odd block lies in a fixed hyperplane by the singleton constraint. Hence $w+1$ consecutive scalar outputs are dependent over the rational function field in the moment index. Clear denominators to obtain the upper bound. Nothing here assumes genericity.

**Lower bound.** The proper nonempty labels have heights
$t_A=(1-2p(A))/\sqrt{p(A)(1-p(A))}$ by the weighted multiplier equation (Integral §2, meaning 2026-12-11-integral-monodromy.md). On the sphere these are Morse critical points, since the two blockwise tangent spaces have nonzero Hessians of opposite signs, omitting zero-dimensional blocks. At a nonzero squared height squaring preserves nondegeneracy. Under the stated genericity, all points at that height are carried to each other by permutations within classes and simultaneous negation. Hence the localized stationary-phase terms have the same signature and positive amplitudes. More explicitly, multiplying the law by a smooth cutoff selecting just that height, equal to one near it, gives a Fourier integral with a nonzero leading term of order $|\xi|^{-(n-2)/2}$ by the quadratic Morse model. The regular part decays faster than any power by integration by parts. The zero-extended law cannot be smooth there. This includes the outermost endpoint.

Discard the two extreme count vectors (empty and full), and the self-complementary vector of zero height when all class sizes are even. The remaining vectors pair off by complement, giving $\lfloor D/2\rfloor-1$ distinct positive singularities of the law of $T^2$. For a recurrence $\sum_j P_j(k)a_{k+j}=0$ set $d=\max_j\deg P_j$ and $B(x)=\sum_j[k^d]P_j(k)x^j$. The compact distribution $\sum_jP_j((x\partial_x)^*)(x^j\operatorname{law}(T^2))$ has all sufficiently high moments zero, hence polynomial Fourier transform and support at zero. Away from zero its top differential coefficient is $(-x)^d B(x)$. Every positive singularity forces a root of $B$ by ordinary-point regularity. Thus shift width is at least $w$. Descartes' rule applied to a nonzero real or imaginary part gives at least $w+1$ terms. At equality in width the leading polynomial is a scalar times the product over the distinct positive singularities. This is the singularity argument of 2026-12-11-moment-order-and-five.md §1 and the supplied packet §5.

## 5. Further algorithmic consequences

### Phasors and return amplitudes

For the packet's $H=|\sum w_i e^{i\theta_i}|^2$ with positive weights and independent uniform phases, write $B(u)=\sum u^k/(k!)^2$. Phase integration gives
\[
 \sum_{k\ge0}\mathbf E H^k\,u^k/(k!)^2=\prod_i B(w_i^2u).
\]
Step A alone computes the prefix with the same fast bound, now on ordinary squared weights. It also inverts. With $\Theta=u\partial_u$ and $h=\Theta\log B$, $\Theta h=u-h^2$ by $\Theta^2B=uB$. Its linear coefficient is one. Induction gives each coefficient of order $k\ge1$ strict sign $(-1)^{k-1}$, since every product contributing to the convolution has the same sign. The first $N$ moments recover all $N$ squared weights via log, division and Newton identities, without a genericity assumption. In this setting no normalization supplies the final coefficient. This extension is independent of the packet's proposed sharp width $\lfloor D/2\rfloor$ for generic class weights. The parity shift and singularity arguments in that proposal check at the level of the supplied proof. Use weak continuity under weight perturbation, since moving singularities need not give pointwise density continuity.

### Certified truncation without enumerating modes

For the packet's tight-binding return amplitude take $\rho=\sum_i w_i$, while for the skewness characteristic function take $\rho=(1-2p_{\min})/\sqrt{p_{\min}(1-p_{\min})}$, the outer height. For either cosine expectation, let $m_k$ denote the relevant even moment ($\mathbf E H^k$ or $a_k$). Taylor's theorem through odd degree $2M+1$ gives
\[
 \left|\mathbf E\cos(sZ)-\sum_{k=0}^M
       \frac{(-1)^ks^{2k}m_k}{(2k)!}\right|
 \le \frac{(|s|\rho)^{2M+2}}{(2M+2)!}
\]
with $Z=\sqrt H$ or $T$. This bound is uniform on bounded time ranges after replacing $|s|$ by its maximum. For $\mathbf E e^{\beta T}$ multiply the bound by $e^{|\beta|\rho}$ and remove the alternating signs. These are analytic truncation certificates. Numerical evaluation with cancellation needs roundoff control. Recovering a discontinuous threshold or a density at a knot is a separate problem.

### A single trajectory can identify the weights too

For the weighted sphere take ascent $\dot X_i=3(X_i^2-1-TX_i)$, writing $q_k=\sum p_i X_i^k$ here for the state moments. This changes the packet's coordinate scale at equal weights. The dynamics are
\[
 \dot q_k=3k(q_{k+1}-q_{k-1}-Tq_k).
\]
Starting from $q_0=1,q_1=0,q_2=1,q_3=T$, the jet through $T^{(2n-4)}$ yields $q_0,\ldots,q_{2n-1}$ recursively. For distinct coordinates, the matrix $(q_{i+j})_{0\le i,j<n}$ is the Vandermonde times the positive diagonal weight matrix times the transpose. Solve that Hankel system with right side $(-q_{i+n})_{i=0}^{n-1}$ to get the low-to-high coefficients of the monic polynomial with roots $X_i$. Indeed integration of the polynomial times each $X^i$ vanishes. Recover the weights by a Vandermonde solve. This last step is the classical Prony construction. It gives unordered **pairs** of weights and states, in contrast to recovery of weights from ensemble moments. The $2n-3$ scalar jet entries are generically minimal when both are unknown, by dimension on a chamber ($2n$ coordinates less the three independent constraints). This is an exact identifiability statement. Derivative estimation and nearly colliding states can be severely ill-conditioned. No robust noisy inversion follows.

### Exact continuation and membership at six

Integral §8 gives a different algorithm. For six observations two loop words induce the same transformation on the full rank-four vector system **if and only if** their products of the two-by-two integral quotient matrices coincide up to sign. This follows from projective injectivity. For a word of length $k$ in the fixed local generators and their inverses, sequential comparison takes $O(k)$ arithmetic operations on entries of $O(k+1)$ bits by the fixed row-sum norm bound. One need not continue periods numerically. The affine translations of the scalar primitives can likewise be tracked exactly by adjoining the two translation coordinates of 2026-12-11-second-period.md, or in units of $d$ over $\mathbf Q(\sqrt{-30})$ by (1) of **that** note. Physical density reconstruction across a real wall still requires the additive connection formula.

There is even an integral membership test. Given a proposed rank-four automorphism, first check preservation of the form and pointwise fixation of the radical, and project to its two-by-two quotient. Apply the quotient matrix to $2i$, strictly in the fundamental region of Integral §8. Use its strip translations and circle moves to reduce this image to the closed region, recording the left multipliers. All comparisons are rational and each circle move strictly increases imaginary height, so reduction terminates by the integral bottom-row bound there. Apply the recorded multipliers upstairs to the proposed matrix. Accept exactly when the result is the identity. For necessity, if the input belongs, any remaining nonidentity group word must send $2i$ strictly inside a forbidden set by the free product argument. Sufficiency follows by inverting the recorded moves. This tests the actual thin group, including the translation coordinates. A test using a single congruence modulus cannot do so because its acceptance subgroup would have finite index.

## 6. Mystery ledger · ej + tt

1. **Settled in the argument.** Exponential recurrence width and finite-prefix complexity can diverge in the same law. The inverse-factorial basis turns centering into division by one universal series. No exponential state is allocated. The equal-weight case costs only series work in the requested order.
2. **Settled in the argument.** Neither centering nor normalization destroys the reciprocal weight power sums. Connected pairings prevent division by zero in the logarithm. Normalization removes the need for the last moment. Unknown weights together with unknown dynamical state can also be identified from a minimal exact jet.
3. **Open.** Conditioning, bit complexity, a fast implementation and verified benchmarks. A first test should compare (4) to the independent subset recursion (5), including repeated weights, and then compare equal weights to the released density formulas. For large-index queries a scalar recurrence may still be useful. The bounds here concern prefixes.
4. **Open.** Classify width when signed subset sums collide accidentally. Equal signatures within an orbit are used essentially. No sharp coefficient-degree claim is made for unequal weights. The strong arithmetic conclusions at six in Integral are separate from computational speed.
5. **Evidence.** Independent hand checks covered the Gaussian scaling and transform, the subset update and the generic lower bound. The seed coefficient above follows by summing the displayed singleton equation, with the weights summing to one. The supplied verification script addresses other constants and identities. It was read, not run, and supplies no evidence for these algorithms. A full independent review and literature audit remain pending. Prior-art leads only, **abstract/metadata only** for each via indexed arXiv headers, are math/0407327 on multinomial squares and 1506.00450 on Prony's method. Neither is used as a source for the new calculations.
