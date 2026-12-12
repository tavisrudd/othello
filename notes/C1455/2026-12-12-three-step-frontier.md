# C1455 · The exact width and degree tradeoff for three planar steps

12 December 2026 · Private follow-up to the degree theorem. See C1449 `2026-12-12-oscillatory-rank.md` for the width theorem and C1455 `sunset/sunset-order.tex` for the degree theorem and elimination of polynomial forcing. The comparison notes `2026-12-12-radial-degree-audit.md` and `2026-12-12-lairez-reading.md` record the sources. Verrill (arXiv:math/0407327, Theorem 13 and §5) already constructs degree four at width four in the general case and trades width for degree two. Lairez–Vanhove (arXiv:2209.10962v2, (4.21)–(4.22)) give the thresholds and residual quadratic. Our question is the full lower boundary, including degree three and all positive specializations. No novelty claim.

## 1. Result

Take three positive lengths $a,b,c$, independent uniform angles $\theta_i$, $H=|a e^{i\theta_1}+b e^{i\theta_2}+c e^{i\theta_3}|^2$ and $M_j=\mathbb E H^j$. Recurrence coefficients are polynomials over $\mathbb C$. Let $l$ be the number of distinct lengths and let $\epsilon=1$ if the largest is the sum of the other two, zero otherwise. Define
\[
                   r=l+1-\epsilon,\qquad k=l-1-\epsilon=r-2 .
\]
Use the eventual moment recurrence convention of C1449, with width $w$ the spread between extreme shifts and degree $m$ the maximum degree of its polynomial coefficients.

**Theorem.** For $w,m\in\mathbb Z_{\ge0}$ a nonzero recurrence with width at most $w$ and degree at most $m$ exists if and only if
\[
                        w\ge r,\qquad m\ge2,\qquad w+m\ge2r .
\]
Thus the distinct unbalanced case has minimal pairs $(4,4),(5,3),(6,2)$, where entries are width then degree. The distinct balanced case and the two-value unbalanced case have $(3,3),(4,2)$. The equal case and the two-value balanced case have just $(2,2)$. Here balance refers to a zero signed sum, not merely to admitting a nondegenerate triangle.

**Translation.** Put $D=s\partial_s$, $G=\mathbb E(s-H)^{-1}$. By polynomial simplicity, §7 of the order note, we can work with polynomial Euler operators annihilating $G$,
\[
                    \sum_{j=0}^m A_j(s)D^j,\qquad \deg A_j\le w.
\]
The recurrence term $P_j(k)M_{k+j}$ corresponds to $s^j P_j(-D-1-j)G$. Remove any common power of $s$. Extracting coefficients or going in the reverse direction preserves the order and the width after reindexing. The separate minima are $m=2$ and $w=r$. For width use C1449 or §3 below. We analyze the cost of requiring both bounds.

## 2. The elliptic equation

Put $A=(a-b)^2$, $B=(a+b)^2$, $C=(\sqrt s-c)^2$, $D_1=(\sqrt s+c)^2$ and work first at real $s>(a+b+c)^2$. The squared length of the first two steps has density $1/(\pi\sqrt{(x-A)(B-x)})$ on $(A,B)$ by changing variables from their angle difference. Averaging the last angle gives $1/\sqrt{(C-x)(D_1-x)}$, using the elementary integral of $1/(u-v\cos\theta)$. Consequently
\[
 G(s)=\frac1\pi\int_A^B\frac{dx}{\sqrt{(x-A)(B-x)(C-x)(D_1-x)}}
     = E^{-1/2}\,{}_2F_1(1/2,1/2;1;\lambda),
\]
where
\[
 E=(C-A)(D_1-B),\qquad \lambda=\frac{(B-A)(D_1-C)}{E}.
\]
Indeed the substitution $u=(D_1-B)(x-A)/((B-A)(D_1-x))$ gives the integral of $[u(1-u)(1-\lambda u)]^{-1/2}/\pi$ on $[0,1]$. Its series yields the equation
$\lambda(1-\lambda)y''+(1-2\lambda)y'-y/4=0$ by the adjacent coefficient ratio.

Write
\[
 S=a^2+b^2+c^2,\quad P=a^2b^2+b^2c^2+c^2a^2,\quad
 \Delta=S^2-4P,\quad f=s^2-2Ss+\Delta,\quad Q=f-2sf' .
\]
Then $E=f+8abc\sqrt s$, $\lambda=16abc\sqrt s/E$ and
\[
 1-\lambda=(f-8abc\sqrt{s})/E,\qquad
 R=E^2(1-\lambda)=f^2-64a^2 b^2 c^2 s
   =\prod_{\epsilon_1,\epsilon_2=\pm1}(s-(a+\epsilon_1 b+\epsilon_2 c)^2).
\]
The Wronskian with rows $y,Dy$ of a transformed fundamental pair is, up to a nonzero constant,
\[
             E^{-1}\frac{D\lambda}{\lambda(1-\lambda)}
                        =\frac{Q}{2R}.
\]
Here the ordinary hypergeometric Wronskian is proportional to $1/(\lambda(1-\lambda))$ by its equation. This gives a monic Euler equation
\[
                 L=D^2+pD+q,\qquad p=D\log(R/Q).
\]
The last coefficient a priori lies in $\mathbb C(\sqrt s)$, but $q=-(D^2G+pDG)/G$ is single valued near infinity by the series of $G$, hence lies in $\mathbb C(s)$. This order-two equation is minimal by C1455. Its coefficients are bounded at zero and infinity. Indeed the hypergeometric equation is regular singular at $0,1,\infty$ and ordinary elsewhere. Local substitutions of finite ramification and algebraic scalar prefactors preserve regular singularity, seen by writing the equation with the Euler derivative in a local parameter and conjugating by the prefactor. This applies also at zero after the square root cover.

## 3. True and apparent points

Let $T$ be the monic polynomial of the distinct nonzero thresholds, so $\deg T=r$. To verify the count, a collision among signed sums up to overall sign requires a vanishing subsum of the three signed lengths. A proper nonempty one requires two equal lengths. For all distinct lengths one gets four distinct squares, one of them zero exactly in the balanced case. At $(a,a,c)$ with $a\ne c$ the squares are $(2a+c)^2,(2a-c)^2,c^2,c^2$. With all equal there is a triple square and a singleton.

Let $J$ be the product of the simple factors of $Q$ away from zero and those thresholds, normalized to be monic. Its degree is $k$. Indeed $Q=\Delta+2Ss-3s^2$ has discriminant $16(S^2-3P)$, strictly positive except for three equal lengths. For any signed lengths $a',b',c'$ with sum $v$,
\[
              Q(v^2)=-8v(a'+b')(a'+c')(b'+c').
\]
Thus at the duplicated square of a two-value input $Q$ cancels one copy. At three equal lengths $Q=-3(s-a^2)^2$ cancels two. A zero threshold is simple in $R$ and cancels a simple zero of $Q$. There are no other common roots. In particular $p=D\log T-D\log J$.

At a nonzero threshold, in the local coordinate $x=\log(s/s_0)$ so $D=\partial_x$, $p$ has residue $1$ and $q$ has at most a simple pole. For the latter assertion there is a local solution holomorphic and nonzero at the threshold. When $1-\lambda$ vanishes, use the regular solution at $\lambda=1$. When $E$ vanishes, use the solution $\lambda^{-1/2}\,{}_2F_1(1/2,1/2;1;1/\lambda)$ at infinity, verified by substitution. The product $E\lambda$ is nonzero there. These arguments allow multiple ramification. A second solution has a logarithm by reduction of order from the simple Wronskian pole. By right division by $L$ and minimality, every annihilator is a left multiple of $L$ and kills this logarithmic solution too. It cannot have an ordinary point there. Consequently the polynomial leading coefficient must vanish. This gives $w\ge r$ directly.

At each root $\alpha$ of $J$ both solutions are holomorphic, with Wronskian of order one. The value $\lambda$ is ordinary, $D\lambda=0$ and $D\log E=1/2$ there. Choose a solution $y$ nonzero at the point. Its logarithmic derivative is $\beta=-1/4$. Hence in the same local coordinate
\[
    p=-1/x+p_0+p_1x+\cdots,\qquad q=\beta/x+q_0+\cdots .
\]
There are no other finite nonzero poles, by the pullback and Wronskian calculations. Thus clearing the equation $L$ needs exactly $TJ$ and gives width $r+k$. Boundedness at the ends ensures no higher polynomial degree. Any other order-two operator is a rational scalar multiple, so this proves the width optimum at degree two.

## 4. One extra derivative

For a nonzero point $\alpha$ write $u_\alpha=s/(s-\alpha)=1/x+1/2+O(x)$, $x=\log(s/\alpha)$. Write $L_T=D\log T$, $L_J=D\log J$, and use finite part to mean constant term in this $x$. Consider $(D+g)L$. At a true threshold it has at most simple poles in all coefficients if $g$ has principal part $1/x$, by cancellation of the double poles. At an apparent point it is holomorphic precisely when
\[
           g=1/x+g_0+\cdots,\qquad g_0=p_0+\beta .
\]
Indeed the $D^2$ coefficient is $p+g$, and the $D$ coefficient is $Dp+q+gp$. Once both are regular so is the constant term, by applying the operator to the nonzero analytic solution from §3 and solving for that coefficient.

At width $r$ any order-three operator must have leading coefficient proportional to $T$. Divide by that coefficient. Right division by the minimal operator gives $(D+g)L$ with rational $g$. The coefficient of $D^2$ allows $g$ at most simple poles at the true and apparent points, bounded at zero and infinity. At each true point cancellation of the double pole of $Dp+q+gp$ forces residue one. Thus $g=L_T+L_J+C$ for a constant $C$. At an apparent point the above condition becomes
\[
             C=\beta-2\operatorname{fp}_\alpha L_J .
\]
For one apparent point a constant suffices. For two, say $\alpha_1,\alpha_2$, the two right sides differ since
\[
 \operatorname{fp}_{\alpha_i} L_J=\frac12+\frac{\alpha_i}{\alpha_i-\alpha_{3-i}},
 \qquad \alpha_1+\alpha_2=2S/3\ne0 .
\]
So width $r$ is impossible at order three in the latter case. Taking an affine function $C(s)$ interpolating the two values instead gives width at most $r+1$ after multiplying by $T$ because $p,q$ and their Euler derivatives are bounded at infinity and zero. This proves the order-three optimum.

## 5. Two extra derivatives

Only the case of two apparent points remains. Here is a construction independent of any printed recurrence coefficients. Use
\[
 (D^2+gD+j)L,\qquad g=2L_T+L_J+C .
\]
At every true point take the principal part $j=g_0/x+O(1)$, where $g_0$ is the local finite part of $g$. At each apparent point take
\[
 j=-1/x^2+j_{-1}/x+j_0+\cdots,\qquad
 j_{-1}=g_0-p_0-\beta .
\]
There is a rational $j$ with these principal parts and no other poles, bounded at both ends, unique up to an additive constant $K$. Use the $u_\alpha$ for simple parts and $D u_\alpha$ for negative double parts.

The coefficients of $D^3,D^2,D,1$ are respectively
\[
 p+g,\quad 2Dp+q+gp+j,\quad D^2p+2Dq+g(Dp+q)+jp,\quad D^2q+gDq+jq.
\]
At true points the prescribed terms remove everything beyond simple poles. At apparent points the first two coefficients are regular and the third has at most a simple pole. Its remaining residue vanishes precisely when
\[
                     j_0=q_0+g_0\beta+g_1+j_{-1}p_0 ,
\]
where $g_1$ is the linear coefficient of $g$ in $x$. For example the potential double pole of the third coefficient at an apparent point has coefficient $-2\beta+\beta+g_0-p_0-j_{-1}$, zero by design. Its simple coefficient is the displayed right side minus $j_0$. Again regularity of the constant coefficient follows from the nonzero analytic solution.

The two equations are affine linear in $C,K$. Varying $C$ by one adds one to $g$ and $L_T+L_J$ to $j$ in the stated partial fraction convention. The resulting change in the right side minus left side at $\alpha$ is exactly $\beta-2\operatorname{fp}_\alpha L_J$. These two changes are distinct by §4, while changing $K$ by one has the same effect at both points. Thus the equations have a unique solution. Multiplication by $T$ now gives an order-four operator with width at most $r$. All coefficients are bounded before clearing at zero and infinity. This completes the proof.

The proof identifies the source of the tradeoff. An apparent point costs one interpolation condition at the next order. For three steps the two possible conditions are independent by strict positivity of $S$.
