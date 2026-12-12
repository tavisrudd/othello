# C1445 · Minimal differential order on every interval

11 December 2026 · cubic-threefolds · private research following `skewness-distribution` v0.1.0. No priority assessment.

## 1. Result

Take the signed sample skewness $T=m_3/m_2^{3/2}$, divisor $n$, for $n\ge3$ independent observations from a common nondegenerate normal distribution. Let $f$ be its density. Write
\[
 h=\#\{d\in\mathbf Z_{\ge0}:3d\le n-6,\ d\equiv n\bmod 2\}
 =\begin{cases}\lfloor n/6\rfloor&n\text{ even},\\
 \lfloor(n-3)/6\rfloor&n\text{ odd}.\end{cases}
\]
**Theorem.** On every open regular interval inside the support, the least order of a homogeneous scalar linear differential equation over $\mathbf C(t)$ for $f$ is
\[
 \boxed{n-2-h=\lceil n/3\rceil+\lceil n/2\rceil-2.}
\]
More generally the least order for $f^{(s)}$, $s\ge0$, is
\[
 n-2-h-\#\{0\le d<s:3d\le n-6,\ d\equiv n\bmod 2\}.
\]
For $n=3,\ldots,12$ the density orders are $1,2,3,3,5,5,6,7,8,8$. At six the derivative has order two. At nine the density and first derivative have order six and the second derivative has order five. This is distinct from the shift width of the even moments in `2026-12-11-moment-order-and-five.md`.

The proof separates two issues. We show that the continuations of each physical vector generate the **entire** rational system, even for an interval where neither neighboring singularity appears from the inside. Then we count the solutions whose first coordinate or its derivative vanishes.

## 2. Notation and a spanning argument

Use Theorem 1.1, Proposition 2.2 and Section 3 of `skewness-distribution`. With $x$ on the centered sphere of squared radius $n$, write $T=\sum x_i^3/n$, $M_j$ for the pushforward density weighted by $e_j(x)$, and $Y=(f,M_4,\ldots,M_n)^t$. In the equations below fill in
\[
 M_0=f,\quad M_1=0,\quad M_2=-nf/2,\quad M_3=ntf/3,\quad M_{n+1}=0.
\]
The system for $3\le j\le n$ is
\[
 3D\big[(j+1)M_{j+1}+(n-j+1)M_{j-1}+jtM_j\big]
 =(n-j+2)(n-j+1)M_{j-2}+j(j+n-3)M_j. \tag{1}
\]
Write $\mathcal B Y$ for the bracket. Let $W$ be the space of vector solution germs at a common upper-half-plane basepoint, of dimension $n-2$. All comparisons of germs from different intervals and local loops use paths in the upper half-plane. The finite poles are $t_k=(n-2k)/\sqrt{k(n-k)}$, $1\le k\le n-1$, in descending order. Put $\nu=(n-4)/2$.

Let $F_j\in W$ represent the physical solution on $(t_{j+1},t_j)$ and put $F_0=F_{n-1}=0$ for the two exterior intervals. Put
\[
 V_k=F_k-F_{k-1}\quad(1\le k\le n-1).
\]
By the connection formula, on the left of $t_k$ this is $i^{k-1}K_k(t_k-t)^\nu Z_k(t_k-t)$ with $Z_k(0)=E_k$ the evaluation vector at the critical point. This includes the bottom endpoint by continuing its right shell above the point, since $-e^{i\pi\nu}=i^{n-2}$. In particular $\mathcal B(t_k)E_k=0$. The local monodromy $T_k$ sends $V_k$ to $(-1)^n V_k$.

**Lemma.** The only relation among $V_1,\ldots,V_{n-1}$ is their sum, up to scalar.

Given $\sum a_k V_k=0$, take the successive partial sums as solutions on the intervening real intervals, zero outside. These form a compactly supported distributional solution of (1). In fact at a crossing one is adding $a_k$ times the physical correction. Subtract $a_kY$ locally. What remains passes by upper continuation alone. To check the boundary term, for any local solution $U$ the bracket $\mathcal B U$ has the same finite limit along either side of this continuation. Here is a direct verification. The residue of the system has image in $\mathbf C E_k$, and in a holomorphic frame with first vector $Z_k$ the first line is invariant with solution $u^\nu$ for $u=t_k-t$. The remaining components solve an ordinary analytic system on the quotient. The first coordinate then solves $y'=(\nu/u)y+g(u)/u$ with $g$ analytic. Thus it is locally integrable, with at most a power $u^{-1/2}$ or a logarithm when unbounded. Multiplication by $\mathcal B Z_k=O(u)$ removes its contribution to the limit. This proves the assertion, including resonance. Equation (1) follows by integration by parts, since $Y$ itself satisfies it distributionally.

The mass of the first coordinate determines every compactly supported solution. Pair (1) with $t^m$ for $m=0,1,\ldots$ using a cutoff equal to one near the support. At fixed $m$ the coefficient for the moment of $M_j$ after moving the differentiated $t M_j$ to the right is $j(j+n-3+3m)\ne0$. The other terms involve $M_{j-2}$ at the same moment or moments of degree $m-1$. Ascend in $j$ starting with the known first coordinate moment at $m$. The value for $M_3$ gives the first coordinate moment at $m+1$. A compactly supported distribution with zero moments vanishes by its entire Fourier transform. The map from relations to solutions is injective by taking successive differences. The physical relation exists, proving the lemma. Consequently the $V_k$ span $W$.

## 3. The vanishing spheres and their orientations

We may assume $n\ge4$, as the arcsine law gives all assertions for three. On the complex affine quadric $Q=\{\sum x_i=0,\sum x_i^2=n\}$ take the polynomial $T$. Its regular fibres have complex dimension $m=n-3$. The critical points are the same two-valued points as on the real sphere, now by the complex multiplier equations. Label one by its positive block $A$, a nonempty proper subset of $[n]$ of size $k$. We shall use the same labels after varying the weights.

Here are details justifying the local monodromy calculation. Use positive weights $p_i$ of sum one, initially $1/n$, and replace the three equations by
\[
 \sum p_i x_i=0,\quad \sum p_i x_i^2=1,\quad \sum p_i x_i^3=t .
\]
For $p(A)=\sum_{i\in A}p_i$ the critical value is $(1-2p(A))/\sqrt{p(A)(1-p(A))}$. In fact $x_i^2=1+t x_i$ at a critical point, and the two roots are the real values determined by the two blocks. The Hessian is nondegenerate on the two blockwise weighted zero-sum spaces. Homogenize with one variable. At infinity failure of independence of the three gradients in the $x$ coordinates would put every $x_i$ among the roots of a common polynomial of degree at most two. The first two weighted sums there vanish, forcing all coordinates to vanish since each nonempty block has positive weight. Thus the boundary is smooth and transverse, or empty. Proper smooth transport of the compactified pairs gives transport in the affine fibres, including with parameters. At a critical value the complement of disjoint Morse balls is likewise locally trivial as a pair with boundary.

We use the ordinary Picard–Lefschetz formula, in the convention up to a common sign
\[
 (T_k-1)c=\epsilon_m\sum_{|A|=k}(\delta_A\cdot c)\delta_A,\qquad |\epsilon_m|=1, \tag{2}
\]
where $\delta_A$ is the vanishing sphere transported along the chosen path. For the single-node formula see Massuyeau, Oancea and Salamon, [arXiv:0708.2051v4, p. 2, (1)](https://massuyea.perso.math.cnrs.fr/papers/PL_cocycle.pdf#page=2), partial read, opening and formula with hypotheses. The action is supported in the separate Morse neighborhoods. One may use the local twists in the affine fibre because the exterior including infinity is trivial over the disk. Their supports are disjoint, giving the sum in (2) at simultaneous nodes.

Take the holomorphic volume form on $Q$ defined by dividing the centered ambient volume by the differential of the squared norm, scaled to restrict to normalized volume on the real sphere. On a regular fibre take the Gelfand–Leray form obtained by dividing by $dT$, and integrate it with the vector weights $(1,e_4,\ldots,e_n)^t$. The physical $F_j$ is such a period over the oriented real level. This follows from the same coarea identity as in the sphere proof. Periods on compact cycles continue by transport. The normalized holomorphic form only needs to be defined on the affine quadric.

Let $\Delta_k=\sum_{|A|=k}\delta_A$. Orient each sphere on the left of its node using the real Morse chart $T=t_k+c_k(u^2-v^2)$ with $k-1$ positive variables. Rotate those variables by $i$ and take the round vanishing sphere. Fix the orientation so the leading first period is $i^{k-1}K_k(t_k-t)^\nu/\binom nk$. Then the period of $\Delta_k$ is **exactly** $V_k$. Indeed the volume factor of rotation is $i^{k-1}$. In the spherical average the fraction $z$ of squared radius in the $v$ block has beta parameters $((n-k-1)/2,(k-1)/2)$. Thus the two squared radii in the original Morse chart, multiplied by $c_k$, are $(-(t_k-t)(1-z),(t_k-t)z)$. Averaging the analytic Jacobian times the weights gives precisely the integral for $Z_k$ in Section 3.2 of the released notes. At the two endpoints the fraction is deterministic. This checks the entire germ and relative multiplicities. A permutation $\sigma$ sends $\delta_A$ to $\operatorname{sgn}(\sigma)\delta_{\sigma A}$ because the centered ambient volume transforms by sign and the oriented first periods at a given size coincide. Thus simultaneously permuting both labels preserves their intersection integer.

## 4. Adjacent intersections

**Lemma.** For $|A|=k$, $|B|=k+1$, in the common upper determination,
\[
 |\delta_A\cdot\delta_B|=\mathbf1_{A\subset B}.
\]

As the weights vary in the open simplex the pairing is constant, up to orientation conventions. To see this, keep the basepoint strictly above the real axis. Each critical point is a labeled section, with its own Morse ball even at coincidences of values. Take its local cycle a short distance vertically above its value, then carry it to the basepoint entirely above the real axis. This construction is continuous locally along any weight path. All such upper paths agree up to homotopy. There is no requirement to keep a list of distinct real heights in a fixed order.

If the subsets are incomparable, choose positive weights giving $p(A\setminus B)=p(B\setminus A)$. The cycles then occur in disjoint balls of one fibre, so the intersection vanishes.

Suppose $B=A\cup\{i\}$. Give $i$ weight $\varepsilon$ and the other indices weights $(1-\varepsilon)q_j$, where the positive $q_j$ sum to one and have distinct subset sums. In the problem on the remaining $n-1$ indices let $y^*$ be the critical point of positive block $A$ and value $a$. Set $z=x_i$. Write
\[
 x_j=\mu+\lambda y_j,\quad
 \mu=-\frac{\varepsilon z}{1-\varepsilon},\qquad
 \lambda^2=\frac{1-\varepsilon-\varepsilon z^2}{(1-\varepsilon)^2},
 \qquad \sum q_j y_j=0,\quad \sum q_j y_j^2=1.
\]
Use the square root near one. This is an analytic chart near $y^*$ uniformly on any fixed bounded $z$ region for small $\varepsilon$. In Morse coordinates there $\sum q_j y_j^3=a+\sum_{\ell=1}^{m}u_\ell^2$. The exact cubic becomes
\[
 T_\varepsilon=H_\varepsilon(z)+(1-\varepsilon)\lambda^3\sum u_\ell^2,\quad
 H_\varepsilon(z)=\varepsilon z^3+
 (1-\varepsilon)(\mu^3+3\mu\lambda^2+\lambda^3 a).
\]
Consequently $(T_\varepsilon-a)/\varepsilon$ is exactly $g_\varepsilon(z)+\sum v_\ell^2$ after a constant-in-$u$ rescaling of $u$ depending on $z$, with
\[
 g_\varepsilon=(H_\varepsilon-a)/\varepsilon
 \longrightarrow z^3-\tfrac32 a z^2-3z+a/2 .
\]
Convergence is analytic on bounded disks. Conversely bounded $v$ gives $u=O(\sqrt\varepsilon)$, so every bounded part used below is in the chart. The limiting derivative $3(z^2-az-1)$ has a negative and a positive zero. These continue to the points labeled $A$ and $B$ with $v=0$, a maximum and a minimum of the real one-variable function. No other critical value is in this cluster for small positive $\varepsilon$, by the subset-sum choice and the limits of the critical values. Blocks containing only the small index or its complement have unbounded heights.

Fix a real regular level $b$ strictly between the two limiting critical values of $g_0$. For sufficiently small $\varepsilon$ there are three consecutive simple real roots $z_1<z_2<z_3$ of $g_\varepsilon=b$ near the limiting roots. Over $[z_1,z_2]$ take the imaginary round $v$-sphere with $\sum v_\ell^2=b-g_\varepsilon(z)$, and over $[z_2,z_3]$ the real round sphere. Collapse the sphere at each end. These are smooth vanishing $m$-spheres. Moving $b$ to the maximum or minimum collapses the corresponding sphere to its Morse point, with the usual quadratic local model. They meet only at $(z_2,0)$. Since $z$ is a function of $v$ there, their tangent planes in the fibre are $i\mathbf R^m$ and $\mathbf R^m$. The intersection is transverse of absolute value one. The two real paths in this empty gap can be approached from above. Transporting both spheres to the common upper basepoint proves the lemma.

By permutation symmetry all incident pairs have the same sign for each fixed $k$. Each $(k+1)$-subset contains $k+1$ subsets of size $k$, and each $k$-subset has $n-k$ immediate supersets. Formula (2) and the period calculation therefore give
\[
 (T_{k+1}-1)V_k=\pm(k+1)V_{k+1},\qquad
 (T_k-1)V_{k+1}=\pm(n-k)V_k. \tag{3}
\]
Only the absolute coefficients will matter.

## 5. Every physical vector generates

If a monodromy-stable subspace contains one $V_k$, it is all of $W$ by (3) and Section 2. If a physical branch $F_j$ has nontrivial local monodromy at any wall, the difference is a nonzero multiple of the corresponding $V_k$, by (2) and equality of the individual period germs at a given size. Equivalently the quotient by the normalized local solution has ordinary connection, as in Section 2.

For even $n$ every interior interval abuts an even-index interior knot and thus a nonzero logarithm by Corollary 3.2 of the released notes. For odd $n$ and odd $j$ the left side of the $j$th wall has a nonzero half-integral power, including the upper endpoint. These cases give the conclusion immediately.

For odd $n$ and even $j$, neither adjacent knot need be singular as seen from inside. Use the next wall to the right. We have $F_j=F_{j-1}+V_j$ and $F_{j-1}=F_{j-2}+V_{j-1}$. Since $j-1$ is odd, $F_{j-2}$ extends analytically through $t_{j-1}$ from its right, including the zero exterior. Thus
\[
 (T_{j-1}-1)F_j=-2V_{j-1}\ \pm(n-j+1)V_{j-1}.
\]
Here $j\le n-3$, so cancellation is impossible. This completes the generation proof on **every** interval.

## 6. Polynomial solutions and scalar order

A solution with polynomial first entry has polynomial entries throughout, by solving (1) successively for $M_{j+1}'$. We count first those with first entry zero. Then $\deg M_j\le j-4$ for $j\ge4$. Put $a_{j,p}=[t^{j-p}]M_j$ for $4\le p\le j$, zero for missing entries. Extract degree $j-p$ in (1) for $p\le j\le n$ to get
\[
\begin{aligned}
3(j+1)(j+1-p)a_{j+1,p}
 &=j(n-2j+3p-6)a_{j,p}\\
 &\quad+(n-j+2)(n-j+1)a_{j-2,p-2}\\
 &\quad-3(n-j+1)(j+1-p)a_{j-1,p-2}. \tag{4}
\end{aligned}
\]
Start with $a_{n+1,p}=0$. Solve in increasing $p$ and, at each $p$, in decreasing $j$. A free entry is possible exactly at
\[
 J_p=(n+3p-6)/2,\qquad p\le J_p\le n,\quad J_p\in\mathbf Z .
\]
It is always free there. Inductively the preceding diagonal of this parity is supported at $j\le J_{p-2}=J_p-3$. The forcing therefore vanishes at and above $J_p$. All entries above $J_p$ vanish and the equation at an integral resonance reads $0=0$. The lower entries follow by division. The allowed $p$ are $4\le p\le(n+6)/3$, $p\equiv n\bmod 2$. Subtract four to see that the number of invisible solutions is $h$.

Now allow a polynomial first coordinate. Work with $M_3=ntf/3$, so $M_2=-3M_3/(2t)$. Formula (4) still applies, from row $j=\max(3,p)$ to $n$, with $a_{1,p}=0$ and $a_{2,p}=-3a_{3,p}/2$ for $p\le2$. Set $a_{3,3}=0$ to keep $M_3$ divisible by $t$. For $p\le2$ one starts with zero diagonals far enough below zero. The same downward induction applies, since the entry in row two can only extend the support downwards. A resonance is possible at $3\le J_p\le n$ exactly for $p=2-d$ with $3d\le n-6$, $d\ge0$, $d\equiv n\bmod2$. The new free entry propagates to $a_{3,p}$ with nonzero multiplier because the numerators $3(j+1)(j+1-p)$ below the resonance are nonzero. Thus each such parameter changes the first coordinate in degree $d$, with only lower-degree changes thereafter.

At $p=3$ the divisibility constraint requires a check. If $n$ is even all preceding odd diagonals vanish and this diagonal is zero. If $n$ is odd, $J_3=(n+3)/2$ is integral between 3 and $n$. Its free entry propagates to row three with nonzero multiplier and is uniquely fixed by $a_{3,3}=0$. There is no condition on the preceding diagonals. From $p=4$ onwards solve as before, with row two never needed except for entries already specified. This proves that the possible nonzero degrees of polynomial first entries are exactly the $h$ values of $d$ above, with one dimension per degree in the associated filtration.

Finally let $\ell_s$ denote the rational row taking $Y$ to $f^{(s)}$, starting with extraction of the first entry and iterating $\ell\mapsto\ell'+\ell\mathcal R$ where $Y'=\mathcal RY$. The dimension of the space of scalar solution germs $\ell_s W$ is $n-2$ minus the dimension of the solutions with first entry polynomial of degree $<s$, counting the zero entry as well. This gives the asserted number $r_s$. Every linear scalar equation over $\mathbf C(t)$ for the physical branch of $f^{(s)}$ must contain all these continuations by Section 5. Extra poles of a proposed equation can be avoided by small path perturbations. An order below $r_s$ is impossible. Conversely the $r_s+1$ successive rows starting at $\ell_s$ annihilate a common space of dimension $n-2-r_s$ at each ordinary point by evaluation on those solutions. Their maximal minors vanish identically, giving a rational dependence. This proves the upper bound and the theorem.
