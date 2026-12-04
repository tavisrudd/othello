# Three-division reduction of the finite means at 11

The folded mean of one projected term reduces to values at 31 nonzero rational weights and a sum of integer maximal-minor squares. The weights are the nonzero vertices of $[0,2]^5$ when $v_s(s)=1$, or of $[0,1]^5$ when $v_{11}(11)=1$. A value at a vertex may lie on several walls. The formula uses the continuous valuation there.

## From source boxes to a periodic wall function

Let $L=6$, $T=(\mathbf R/L\mathbf Z)^5$, and let $F:T\to\mathbf R$ be the valuation $v_s(P(W))$ of the primitive projected polynomial on the Tate skeleton, relative to the zero vertex. Thus $F(0)=0$, and $F$ is even in every coordinate. Write $d_i=\deg_{W_i}P$.

The zero cycle on $T$ is the sum of the coordinate-sign translates of the mixed image in the Tate coordinates. This follows from the finite abscissa map $p:E^5\to(\mathbf P^1)^5$: on cycles $p^*p_*D=\sum_{\sigma}\sigma_*D$ with multiplicities, where $\sigma$ runs over the 32 coordinate sign choices. The pushforward convention includes the source generic degree. The individual coordinate maps are dominant, so no source divisor is a component of the branch or infinity locus of the abscissa map. The only poles of $P(W)$ have order $2d_i$ on the coordinate origin sections of $E^5$. Their tropical supports are $t_i=0$ modulo $L$.

In the $v_s$ units of [the source-square calculation](fano-squares.md), each rank-four source box has the parametrization $t=b+A y$, $y\in[0,1]^4$. Assume here that the actual marked vertex positions used to define $b$ are even modulo six, and that the columns of $A$ are even, as they are for the slope scales six and two. The condition is preserved by signed coordinate permutations. Put $I=\gcd\{|\det A_{\widehat j}|:1\le j\le5\}$, where $A_{\widehat j}$ deletes row $j$. This is the saturation index of the column lattice. For a generic point in a sheet of the box image, the zero weight is $I$. Indeed on the fixed-radius tori the initial map has the same integral slope matrix, so its degree onto its image torus is $I$; the Laurent monomial argument for this degree is given in the [source-square calculation](fano-squares.md). Count different sheets of the same box separately. A box of rank below four supplies no hypersurface wall.

Define the fibre sum
$$
G(t)=\sum_{a\in\{0,1,2\}^5} F\big((t+La)/3\big).
$$
The map $[3]:T\to T$ is a cover of degree $3^5$. Locally on an inverse branch, the differential is $1/3$ times the identity, so each slope jump of $F$ becomes $1/3$ of its original value. The image of the box under $[3]$ lies on an origin hyperplane torus $H_n=\{n\cdot t=0\bmod L\}$, where $n$ is its primitive normal. Indeed $3b/L=b/2$ is integral, and after division by $L$ the image is the torus map with integer matrix $A/2$ on the unit parameter torus. Its wrapping degree is $I/2^4$. Outside box boundaries, which have measure zero in the wall, the contribution to the zero weight of $G$ is consequently
$$
m_A=\frac{I}{3}\,\frac{I}{16}=\frac{I^2}{48}.
$$
The integer box index $I$ is divisible by 16, but a wall weight of the real function $G$ need not be integral. For a pole wall $t_i=0$, the restriction of $[3]$ wraps $3^4$ times in the four tangent directions. The corresponding pole weight of $G$ is $p_i=(3^4/3)2d_i=27\cdot2d_i$.

## The mean and the affine ambiguity

Set $g(t)=t(L-t)/(2L)$ on $0\le t\le L$, extended periodically. With the ordinary length measure on a period, $g''=\delta_0-1/L$, $g(0)=0$, and its probability mean is $L/12$.

Across a zero wall of weight $m$ with primitive normal $n$, the change of gradient is the negative jump given by $-m g(n\cdot t)$. Across a pole wall it is the positive jump. Equivalently, along a generic coordinate line the second-derivative atom at $n\cdot t=0$ has size $-m|n_i|$ for a zero, or $+m|n_i|$ for a pole. This is the Newton slope convention for the valuation of a rational function. Thus $G$ and
$$
B(t)=\sum_i p_i g(t_i)-\sum_A m_A g(n_A\cdot t)
$$
have identical distributional Hessian wall terms. Their difference has only a constant Hessian, from the smooth quadratic terms of $B$. The average of each second derivative of a periodic function is zero, so this constant Hessian vanishes. In particular
$\sum_A m_A n_A n_A^{\mathsf t}=\operatorname{diag}(p_i)$, an independent matrix check for the wall input. The difference $G-B$ is affine and periodic, hence constant. Since $B(0)=0$ and all the $n_A$ are primitive nonzero vectors, averaging gives
$$
\overline G-G(0)
=\frac{6}{12}\left(\sum_i p_i-\sum_A\frac{I_A^2}{48}\right).
$$
No unmeasured linear or quadratic term survives.

The covering gives $\overline G=243\,\overline F$. At zero its preimages are $2a$, with coordinate values $0,2,4$. Evenness identifies $2$ with $4$, independently in each coordinate. With $1_S$ the indicator of a subset of the five coordinates, this proves
$$
243\,\overline F
= \sum_{S\subseteq\{1,\ldots,5\}}2^{|S|} F(2\,1_S)
+\frac{6}{12}\left(\sum_i 27\cdot2d_i-\sum_A\frac{I_A^2}{48}\right).
$$
Divide the right-hand side by 243 for the mean in $v_s$ units, and by a further two for the mean in $v_{11}$ units. The empty-set value is zero. The sum is linear in projected cycles, so it can be applied with the signed coefficients after accounting for marking and symmetry multiplicities. The [orbit counts](../stage4-normalization/README.md) $568,976,568$ give $65{,}472$ nonzero anchor evaluations per marking pair before sharing evaluations. The estimate counts anchor queries, not the cost of obtaining their exact values.

## Elementary controls

- A box with columns $2e_2,\ldots,2e_5$ makes $I=16$ and covers its image wall once after three-division. Its transferred weight is $16/3$. Replacing all four slopes by $6e_i$ gives $I=6^4$, wraps $3^4$ times, and transfers weight $27I$, as for any complete wall.
- On the length-six circle, $f(t)=\min(t,6-t,2)$ has pole jump $2$ at zero and zero jumps $1$ at each of $2,4$. Three-division puts the three jumps at zero with weights $2/3,1/3,1/3$, so the fibre sum is constant. Its value at zero is $0+2+2=4$, and three times the direct mean is $3\cdot(8/6)=4$.
- On $T$, put $r(t)=\min(t,6-t)$ on a period and $F(t)=\min(r(t_1),r(t_2))$. Its poles have weights two on the two coordinate walls and its zeros weight one on each of $t_1\pm t_2=0$. Indeed $F=2g(t_1)+2g(t_2)-g(t_1+t_2)-g(t_1-t_2)$, checked by folding to $0\le t_1\le t_2\le3$. Three-division multiplies each complete-wall weight by 27, giving $\overline G-G(0)=(6/12)(108-54)=27$. Also $G(0)=2\cdot4\cdot3^3=216$, since only the first two coordinates must be nonzero. The formula gives $\overline F=1$, the direct mean of the minimum of two independent uniform coordinates on $[0,3]$.
