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
For $n=3,\ldots,12$ the density orders are $1,2,3,3,5,5,6,7,8,8$. At six the derivative has order two. At nine the density and first derivative have order six and the second derivative has order five. Sections 7–9 give the algebraic monodromy group, the sharp order even allowing nonlinear polynomial equations, and the least possible coefficient degree in a recurrence for the even moments. This degree equals the linear differential order. The least shift width from `2026-12-11-moment-order-and-five.md` is a different quantity.

**Further theorems.** The monodromy closure fixes the $2h$-dimensional polynomial solution space pointwise and induces the full symplectic group for even $n$ and full orthogonal group for odd $n$ on the quotient, with all shears into the fixed space. Allowing nonlinear polynomial equations saves exactly one order for odd $n$ and none for even $n$. These orders persist under finite algebraic extension. The characteristic function has linear order $n-1$.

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

Finally let $\ell_s$ denote the rational row taking $Y$ to $f^{(s)}$, starting with extraction of the first entry and iterating $\ell\mapsto\ell'+\ell\mathcal R$ where $Y'=\mathcal RY$. The dimension of the space of scalar solution germs $\ell_s W$ is $n-2$ minus the dimension of the solutions with first entry polynomial of degree $<s$, counting the zero entry as well. This gives the asserted number $r_s$. Every linear scalar equation over $\mathbf C(t)$ for the physical branch of $f^{(s)}$ must contain all these continuations by Section 5. Extra poles of a proposed equation can be avoided by small path perturbations. An order below $r_s$ is impossible. Conversely the $r_s+1$ successive rows starting at $\ell_s$ annihilate a common space of dimension $n-2-r_s$ at each ordinary point by evaluation on those solutions. Their row rank is therefore at most $r_s$ over $\mathbf C(t)$, giving a rational dependence among the $r_s+1$ rows. This includes $r_s=n-2$, where there are more rows than columns. This proves the upper bound and the theorem.

## 7. The full algebraic monodromy group

There is a stronger consequence. Let $R\subset W$ be the space of polynomial vector solutions. By Section 6 its dimension is $2h$. Put $b=\dim(W/R)=n-2-2h$. For $n\ge4$ there is a form $B$ on $W$, with radical $R$, alternating for even $n$ and symmetric for odd $n$. The complex Zariski closure of the monodromy on $W$ is **the entire group of isometries fixing $R$ pointwise**. In a splitting $W=R\oplus H$ this is
\[
 \operatorname{Hom}(H,R)\rtimes
 \begin{cases}
 \operatorname{Sp}(H),&n\text{ even},\\
 \operatorname{O}(H),&n\text{ odd}.
 \end{cases} \tag{5}
\]
No assertion about the index of an integral subgroup is intended.

**The form.** In middle homology take the span $C$ of the $\Delta_k$. Each element transforms by sign under permutations. Thus its intersections with the individual oriented cycles at one height are equal. Equation (2) restricts to
\[
 (T_k-1)c=\frac{\epsilon_m}{\binom nk}(\Delta_k\cdot c)\Delta_k,\qquad c\in C.
\]
In particular $C$ is stable. The map to period germs $C\to W$ is onto by Section 2, and its kernel lies in the radical by this formula, since no $V_k$ vanishes. The intersection form therefore descends to $B$ and the displayed action holds with $V_k$ replacing $\Delta_k$. Its radical is exactly the common fixed space of the finite loops, which generate monodromy.

A fixed solution is single-valued, hence holomorphic at each finite pole by the local frame argument of Section 2. At infinity use $M_3$ in place of $f$. In (1) the bracket matrix now has the form $t\operatorname{diag}(3,\ldots,n)+O(1)$ and the right matrix is bounded since $M_2=-3M_3/(2t)$. The connection is $O(1/t)$ there. A single-valued solution has at most polynomial growth, by integrating along radii from a fixed circle. Returning to $f$ preserves this bound. Thus the fixed space is $R$.

**The Lie algebra for even $n$.** Abbreviate $v_j=V_j$ and $B(u,\cdot)$ by $u^*$. The powers of a single local transvection have Zariski closure containing its entire one-parameter subgroup. Hence the Lie algebra contains $v_jv_j^*$ for all $j$. Taking brackets gives $v_iv_j^*+v_jv_i^*$ whenever $i,j$ are adjacent, since $B(v_i,v_j)\ne0$. Induct on distance. Bracket the mixed tensor for $i,j$ with the square for $j+1$ to obtain the mixed tensor for $i,j+1$ times $B(v_j,v_{j+1})$ plus a multiple of the already known adjacent tensor for $j,j+1$. Thus all symmetric tensors act.

**The Lie algebra for odd $n\ge5$.** Local transformations are orthogonal reflections. For two adjacent vectors $u=v_k$, $v=v_{k+1}$ the product of the two off-diagonal reflection coefficients is
\[
 \frac{4 B(u,v)^2}{B(u,u)B(v,v)}=(k+1)(n-k)>4 .
\]
Indeed their magnitudes follow from (3), and both norms have the same sign since the self-intersection of an oriented vanishing sphere is $2(-1)^{m/2}$, with disjoint spheres at one height. Their plane is nondegenerate. The product of reflections fixes its orthogonal complement and has determinant one and trace $(k+1)(n-k)-2>2$ on the plane. It has infinite order, so its powers are Zariski dense in the one-dimensional special orthogonal torus of the plane. Thus the Lie algebra contains $uv^*-vu^*$. Bracket two such tensors with a common middle vector $v$. Modulo their span this gives the outer pair tensor times $\pm B(v,v)\ne0$. Induction gives all alternating tensors.

In both cases $v_i$ span $W$. Tensors on $H$ give the full classical Lie algebra there by nondegeneracy. Mixed tensors with one entry in $R$ give all maps $H\to R$, since $u^*=0$ for every $u\in R$. These are all infinitesimal isometries fixing $R$ pointwise. Equality of Lie algebras yields the full identity component of (5). The symplectic group is connected, and in the orthogonal case a single reflection supplies the other component. This proves (5).

In particular the quotient of dimension $b$ is irreducible. An elementary way to see the subspace assertion is that any invariant subspace of $W$ containing a nonfixed vector contains some $V_k$ by the reflection or transvection formula, and hence all of $W$ by (3). Once $s$ exceeds every visible polynomial degree in Section 1, the scalar derivative equation realizes this irreducible quotient. If there are no such degrees this applies already at $s=0$.

## 8. Even nonlinear polynomial equations have a sharp threshold

By algebraic differential order of $g$ we mean the smallest $q\ge0$ for which a nonzero polynomial in $g,g',\ldots,g^{(q)}$ with coefficients in $\mathbf C(t)$ vanishes. Order zero means algebraic. Write $r_s$ for the linear order of $g=f^{(s)}$ in Section 1. On every stated interval the algebraic differential order is
\[
 \boxed{r_s\text{ for even }n,\qquad r_s-1\text{ for odd }n.}
\]
At three this follows directly from the arcsine law. For $n\ge4$ put $W_s=\ell_s W$. Its kernel of projection from $W$ lies in $R$, so it carries the descended form $B_s$ with radical the projected polynomial space $R_s$. Formula (5) projects onto the same full group for $W_s$, since all maps to a quotient of $R$ lift. The physical branch has nonzero projection to $H$ by Section 5.

At a generic ordinary point $t$, evaluation of the jet through order $r_s-1$ identifies $W_s$ with $\mathbf C^{r_s}$ by the Wronskian of a basis of independent analytic germs. Any polynomial identity over $\mathbf C(t)$ persists on all continuations and hence, at fixed $t$, on the Zariski closure of their orbit. For even $n$ this is the whole jet space. Indeed any two nonzero vectors in $H$ are related by a symplectic basis change, and the maps to $R_s$ supply arbitrary radical coordinates. Therefore there is no relation of order below $r_s$.

For odd $n\ge5$, $b\ge3$. The orbit closure in $W_s$ is the quadric
\[
 B_s(v,v)=B_s(g,g).
\]
To see this, the orthogonal group is transitive on nonzero vectors of each fixed norm by extending a normalized vector, or a hyperbolic pair in the isotropic case, to a basis. The radical coordinates are free. A nonzero isotropic orbit also has the zero vector in its closure, and the rank is at least three. This quadric has a rational equation in jets with constant right side. In fact write the form using the inverse jet matrix of a basis. Its entries are single-valued meromorphic functions of $t$ by monodromy invariance. To check meromorphicity at the punctures, the basis jets have at most power growth on sectors of bounded angle by the regular singular estimates in Section 7 and rationality of the jet rows. Their determinant changes by a sign under continuation, by (5) on the quotient. Its square is single-valued with at most power growth, hence meromorphic and not identically zero. The inverse matrix therefore also has at most power growth on those sectors. The form entries extend meromorphically to the sphere, hence are rational.

Finally the projection of this quadric forgetting just the last jet coordinate is dominant. The direction forgotten cannot lie in $R_s$ at a generic point. Otherwise some nonzero polynomial solution in $R_s$ would have its first $r_s-1$ jet entries zero there, whereas the Wronskian of a basis of that polynomial space is generically nonzero and its dimension is at most $r_s-1$. A quadratic equation along a nonradical direction is nonconstant on a generic parallel line, so it has a complex root there. Thus no polynomial relation in the shorter jet is possible. This proves the sharp lower bound and the quadratic equation attains it.

**Algebraic changes of parameter.** Both orders persist over any finite algebraic extension of $\mathbf C(t)$. Remove its branch points and possible extra poles before continuing. The remaining monodromy on a chosen sheet comes from a subgroup of finite index, whose Zariski closure contains the identity component of (5). Indeed finitely many cosets of its closure cover the whole group. In the orthogonal case $\operatorname{SO}(H)$ still acts transitively on nonzero vectors of a given norm for $b\ge3$. One may correct a determinant by reflection in a nonisotropic vector perpendicular to the target. The orbit closures used above are therefore unchanged. The quadric for odd $n$ spans the whole vector space even when the right side is zero, because isotropic vectors span a complex nondegenerate quadratic space of dimension at least three. Thus the linear bound also persists. At three use the arcsine formula directly. Here an algebraic substitution pulls back $f^{(s)}$ itself. Taking $s$ derivatives after changing parameter is a different operation. For a nonconstant algebraic substitution the chain rule gives the same conclusion on the unramified locus over a common function field containing the substitution. No descent to the rational field of a new parameter alone is asserted.

Every proper right factor of a minimal scalar operator, even after such a field extension, has only polynomial solutions in $t$. Its local solutions give a proper stable subspace. If it contained a vector projecting nontrivially to $H$, the connected group orbit would span the whole space by the preceding argument. Thus it lies in $R_s$. Conversely any subspace of $R_s$ has a monic rational annihilator of the corresponding order by the Wronskian construction. It right-divides the minimal operator by differential division and the dimension bound on solutions of a nonzero remainder. In particular the scalar equation after the polynomial part has disappeared is absolutely irreducible.

## 9. Simultaneous optimality of the moment recurrence

This closes the degree question left by `2026-12-11-moment-order-and-five.md`. For polynomial-coefficient linear recurrences on $a_k=E[T^{2k}]$, the **least possible maximal coefficient degree is $n-2-h$**, even if arbitrarily many shifts are permitted. It is achieved at the least shift width $r=\lfloor(n-1)/2\rfloor$, with exactly $r+1$ terms. Thus there is no tradeoff between these three minima.

For the lower bound let the maximal degree be $d$. By the distributional argument in Section 1 of that note the density $\rho(w)=f(\sqrt w)/\sqrt w$ of $T^2$ on $w>0$ satisfies
\[
 \sum_j P_j(-\partial_w\circ w)\big(w^j\rho(w)\big)=0 .
\]
The operator has order exactly $d$, since the coefficient of $\partial_w^d$ is $(-w)^d\sum_j [k^d]P_j(k)w^j$. Substitute $w=t^2$ and multiply the solution by $t$ on the positive axis. This gives an order-$d$ equation for $f$ there. The linear theorem forces $d\ge n-2-h$.

For the matching upper bound use the unnormalized recurrence $H_{n+1}(m)$ of that note with $m=2k+2r-1$. Treat its entries as formal coefficient polynomials in $m$ in front of the symbols $\mu_{m+1-2i}$, **before** evaluating any moments. For completeness the starting rows are
\[
 H_3(m)=n\mu_{m+1}/3,\qquad
 12H_4(m)=n(n+3m)\mu_{m+1}-\tfrac32n(n-2)m\mu_{m-1}.
\]
At $j=4$ replace the entire expression $m(m-1)H_2(m-2)$ by $nm\mu_{m-1}/2$, from pairing $M_2'$ with $t^m$. Make this replacement before specializing $m$, including at one. Thus all coefficients are polynomials. The common factor of the final row is, up to a scalar,
\[
 \prod_{d\ge0,\ 3d\le n-6,\ d\equiv n\bmod2}(m-d). \tag{6}
\]
Indeed for any such $d$ set $J_d=(n+6+3d)/2$. The coefficient array of $H_j$ at $m=d$ vanishes identically for $j\ge J_d+1$. To see this, in the recursion
\[
\begin{aligned}
 3(j+1)H_{j+1}(m)
 &=j(n-2j+6+3m)H_j(m)\\
 &\quad+m(m-1)(n-j+1)
 \{(n-j+2)H_{j-2}(m-2)-3H_{j-1}(m-2)\}
\end{aligned}
\]
the first term vanishes at $j=J_d$. At $d=0,1$ the second line vanishes at all such rows because $J_d\ge6$ and the exceptional row involving $H_2$ never enters this step. At larger $d$, the second line vanishes for every $j\ge J_d$ by induction, since $J_{d-2}=J_d-3$. Thus the zero propagates through row $n+1$. This proves divisibility coefficient by coefficient, including coefficients carried formally at negative moment labels. The original degree was $n-2$ and the factors are distinct. No further common polynomial is possible by the lower bound. The factors are nonzero for $m=2k+2r-1$, $k\ge0$, so the forward recurrence still runs from $k=0$.

**Explicit minimal equation.** Divide out (6) and apply the displayed differential operator to $\rho$. This constructs a minimal order equation on the squared variable without solving for any periods. Its top derivative coefficient is a nonzero multiple of
\[
 w^{n-2-h}\prod_{i=1}^{r}\left(w-\frac{(n-2i)^2}{i(n-i)}\right)
\]
by the leading-polynomial theorem in the companion note. There are no additional finite singularities away from zero. The same equation pulled back by $w=t^2$ with the multiplier $t$ works on the negative intervals as well by reflection. It need not be interpreted distributionally through $w=0$.

## 10. Two further consequences

**The norm in the odd case.** The quadratic relation in Section 8 has a topological normalization. For odd $n\ge5$ the intersection form of Section 7 gives
\[
 B(F_j,F_j)=2(-1)^{(n-3)/2}\left(1-(-1)^j\binom{n-1}j\right),
 \qquad 1\le j\le n-2. \tag{7}
\]
Indeed $B(V_j,V_j)=2(-1)^{(n-3)/2}\binom nj$. At odd $j$ the right germ $F_{j-1}$ is fixed by $T_j$ and hence perpendicular to $V_j$. At even $j$ the left germ $F_j$ is fixed and perpendicular instead. Since $F_j-F_{j-1}=V_j$, the norm increases by the signed square of $V_j$ at odd indices and decreases by it at even indices. Summing from $F_0=0$ gives (7). In particular the physical quadrics are never isotropic. At five the central norm is ten, agreeing with the independent real-cycle computation in `five-sample-geometry.md`. The same norm applies after differentiation because the discarded subspace is radical.

**The characteristic function.** The least order over $\mathbf C(z)$ for $\Phi(z)=E[e^{izT}]$ is exactly $n-1$. In fact this holds for the Fourier transform of any polynomial multiple of $f$ whose density retains all $n-1$ singularities. To see the lower bound, clear denominators and invert the Fourier transform. An order-$a$ equation in $z$ gives a nonzero equation in $t$ with polynomial coefficients of degrees at most $a$, since commuting derivatives past powers of $t$ only lowers those powers. Each $t_k$ has to be a root of its leading derivative coefficient, using the zero-extended distribution and analyticity at ordinary points. For the upper bound the undivided scalar equation $Q_{n+1}=0$ of the released notes has coefficients of degrees at most $n-1$ by the recursion, starting with $Q_3=ntf/3$ and increasing the maximal degree by at most one in each row. It holds on the whole line. Fourier transformation therefore gives order at most $n-1$. Polynomial multiplication before transformation is constant-coefficient differentiation afterwards, so all such transforms lie in the same rational differential span. For example every derivative of $\Phi$ has the same order, since multiplying by $t^j$ preserves the nonanalytic terms, including a one-sided power or logarithm at zero when present.

## 11. Independent transform identity

The auxiliary Airy route gives a direct double Fourier representation. It is unnecessary for the order proofs. Write $\widehat u(s)=\int e^{-isr}u(r)\,dr$, let $S$ be the area of the unit $(n-2)$-sphere, and define
\[
 U(r)=\mathbf1_{r>0}r^{(n-3)/2}
       \Phi\left(\frac{r^{3/2}}{3\sqrt n}\right),\qquad
 A(x)=\int_{\mathbf R}^{\rm osc} e^{i(z^3/3+xz)}\,dz.
\]
Then $A''=xA$ and, as tempered distributions,
\[
 \boxed{A(x)^n=\frac{\sqrt n\,S}{2}
          \mathcal F_{s\to nx}\!\left[e^{-ins^3/3}\widehat U(s)\right].}
\]
Thus a single Airy solution raised to the $n$th power encodes the entire law. Invert in $nx$, remove the cubic phase, invert in $s$ and read off positive arguments of $\Phi$.

To verify constants insert $e^{-\epsilon z^2}$ into each copy of $A$. Write $z_i=y_i-s$ with $\sum y_i=0$. Lebesgue measure is $\sqrt n\,ds\,dy$ using orthonormal coordinates on that hyperplane. At $r=\sum y_i^2$ the angular average of $\exp(i\sum y_i^3/3)$ is exactly the displayed characteristic function factor and the radial measure is $(S/2)r^{(n-3)/2}\,dr$. The phase left over is $-nsx-ns^3/3-sr$. The two damping factors are $e^{-\epsilon ns^2}$ outside and $e^{-\epsilon r}$ inside. This proves the regularized identity.

For the limit, $e^{-\epsilon r}U$ on its half-line converges in tempered distributions by dominated convergence, with a uniform bound against a fixed Schwartz seminorm. Multiplication of a Schwartz test function by $e^{-\epsilon ns^2}$ converges in Schwartz space to that test function, and the cubic phase is a Schwartz multiplier. On the Airy side, splitting at $|z|=2\sqrt{1+|x|}$ bounds the central interval by its length. On each tail integrate by parts using $z^2+x$, of size at least $3z^2/4$, and the bounded total variation of the damping. This gives a uniform polynomial bound and a tail tending to zero as the cutoff grows. The regularized integrals therefore converge pointwise and their $n$th powers converge in tempered distributions. Fourier differentiation of $d(e^{iz^3/3})/dz=iz^2e^{iz^3/3}$ proves the stated Airy equation. No claim about irreducibility of a Fourier transform is required.

## 12. Mystery ledger · ej + tt

1. **Settled.** The exceptional order at six is the first invisible polynomial vector. The free indices of the same parity account for all later drops, and the visible polynomial degrees account for the further derivative drops. The common factors (6) show the same count in a separate moment calculation.
2. **Settled.** The real germ on an interval with two regular inside limits still sees every vanishing solution. The adjacent absolute intersection is one on incident pairs and zero on the others. The competing monodromy contributions cannot cancel. No irreducibility assumption about the initial system was needed.
3. **Settled.** The radical has dimension $2h$. The shears explain why the full system can be reducible and every physical branch can still generate it. The orthogonal invariant gives exactly one algebraic relation below the linear order at odd sizes. Its normalization (7) recovers the real norm ten at five. The alternating form imposes no relation on a single vector at even sizes.
4. **Settled.** The shift, sparsity and degree minima of the moment recurrence are attained together. The Fourier order follows separately from all real singularities, and the Airy identity records the alternative transform description.
5. **Evidence and limits.** Two independent attacks gave the order formula. The small-weight degeneration, local period normalization, algebraic monodromy argument and nonlinear lower bound received additional targeted checks. A cold journal-style read through Section 10 found a false maximal-minors sentence when $r_s=n-2$, corrected to row dependence. The proof now also states the field after substitution and the exceptional starting row. Section 11 is a later analytic observation. There is no computer-assisted proof, external referee approval, or priority verdict. The Picard–Lefschetz input is as specified in Section 3.
6. **Open.** Algebraic closure of monodromy leaves the integral image and its index undetermined. An explicit integral lattice and the nonadjacent intersection entries would be needed for a stronger arithmetic statement. The five-sample absolute comparison in C1446 remains separate. For a public revision the immediate gate is an audit of fixed-size holonomic equations, minimal recurrences, monodromy and the transform identity, followed by a fresh complete read of the integrated text.
