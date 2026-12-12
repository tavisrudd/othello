# C1450 · What the scalar Cauchy transform loses

12 December 2026 · Private research. Input from C1449, `2026-12-12-oscillatory-rank.md` §§1–5 at 56656299c. The Fuchsian system, residue calculation and proposed odd multiplicity are from the supplied algorithmic packet §5. We identify the missing space directly. No priority assertion.

## 1. Statement

For positive lengths $w_i$ let $a_j$ be the distinct values of multiplicities $n_j$, with $n=\sum n_j\ge1$, $D=\prod(n_j+1)$. Let $\lambda_k=\sum_j(n_j-2k_j)a_j$ and $q_\lambda=\#\{k:\lambda_k=\lambda\}$, using $0\le k_j\le n_j$. Define
\[
 b=[x^{\lfloor n/2\rfloor}]\prod_j(1+x+\cdots+x^{n_j}).
\]
Take independent uniform phases. Set $X=\sum w_i\cos\theta_i$ and let
\[
 G(s)=\mathbb E\frac1{s-X}=\int_0^\infty e^{-st}F(t)\,dt,\qquad
 F(t)=\prod_j I_0(a_jt)^{n_j},\quad \Re s>\sum w_i.
\]

**Scalar order.** For all $n$, the minimum order of a homogeneous linear differential equation over $\mathbb C(s)$ for $G$ is
\[
 \boxed{D-b}.
\]
The rank-$D$ Fuchsian system below maps onto the solution space of the minimal scalar equation by taking its first coordinate. The kernel consists of $b$ polynomial vector solutions. This holds even at lengths with arbitrary additive relations.

**Local monodromy (candidate D of the packet).** For odd $n$ the scalar monodromy about each finite signed sum $\lambda$, including zero if present, is an involution with
\[
 \dim E_{-1}=q_\lambda,\qquad \dim E_{+1}=D-b-q_\lambda .
\]
Away from these sums finite local monodromy is trivial. The scalar equation can have apparent singularities where a choice of scalar coordinates degenerates. No claim that all other points are ordinary for a chosen scalar operator.

There are two different counts. The amount lost on projection is a central coefficient determined by the multiplicities of the **lengths**. It need not equal the number of balanced occupations, which depends also on their values.

## 2. Full system

Write $Y$ for the vector of products in C1449 §5 in the derivative-count basis, with $Y_{\bf0}=F$ and
\[
 Y'=(A-K/t)Y,\quad K_{kk}=|k|,\quad
 A_{k,k+e_j}=(n_j-k_j)a_j,\quad A_{k,k-e_j}=k_j a_j.
\]
All other entries are zero. The Laplace transform $W$ of this regular vector satisfies
\[
 (sI-A)W'=(K-I)W
\]
by integrating the equation for $tY'$. The endpoints vanish because of the factor $t$ at zero and the exponential weight at infinity. The system has only simple poles including at infinity in the reciprocal coordinate. In a basis of tensor eigenvectors of $A$, $K$ is $nI/2$ plus terms flipping one choice in one factor. Such flips change the frequency by $\pm2a_j\ne0$, regardless of aggregate collisions. Thus, with $P_\lambda$ the spectral projector,
\[
 P_\lambda KP_\lambda=(n/2)P_\lambda,\qquad
 R_\lambda=P_\lambda(K-I),\qquad R_\lambda^2=(n/2-1)R_\lambda .
\]
If $n$ is odd the residue has eigenvalue $n/2-1$ with multiplicity $q_\lambda$ (it acts by this scalar on the range of $P_\lambda$) and zero on its complementary kernel. Its eigenvalues have no nonzero integral differences. The usual Frobenius argument gives semisimple local monodromy with the asserted $-1$ multiplicity **on this full system**. Indeed the coefficients of a holomorphic gauge to the pure residue system are obtained by inverting $mI-\operatorname{ad}R_\lambda$ for $m\ge1$. These inverses are $O(1/m)$ for large $m$, so comparison with a convergent majorant gives convergence.

The remaining issue is whether this count survives two operations. One passes from the full system to its first coordinate. One then uses the equation of a particular branch. We treat both with the same row calculation.

## 3. The half-line generates exactly the expected module

Let $\mathcal W=\mathbb C[t,t^{-1}]^{1\times D}$ with ordinary multiplication by $t$ and derivative action
\[
 \partial r=r'+r(A-K/t).
\]
Thus a row gives the scalar $rY$ and the action differentiates it. Write $e$ for the first row and $\mathcal V=\mathbb C[t,\partial]e\subset\mathcal W$ for the span under polynomial differential operators (with $[\partial,t]=1$). Put $F_+=\mathbf1_{t>0}F$ as a distribution.

**Endpoint lemma.** The map $Le\mapsto L F_+$ is a well-defined injection. If $L F_+=0$ then $L F=0$ on $t>0$. C1449 gives $Le=0$ there as a rational row. Conversely suppose $Le=0$. It kills every mixed scalar solution. A second solution in one factor is $I_0(at)\log(-t)$ plus a holomorphic function near zero by reduction of order. Replacing just that factor gives the scalar solution $F(t)\log(-t)+B(t)$ with $B$ holomorphic. The upper and lower boundary values on the real axis differ by $\pm2\pi i F_+$ near zero. They are locally integrable distribution limits, since the logarithm is, and differentiation commutes with the limits. The polynomial operator kills each limit, hence also their difference. Away from zero the assertion is immediate. This proves the lemma, including the absence of residual derivatives of a point mass.

Laplace transformation now identifies $\mathcal V$ with the module generated by $G$ under $s,\partial_s$, using $s=\partial$ and $\partial_s=-t$. Injectivity here is just Fourier uniqueness on a vertical line after exponential damping of distributions supported on the positive half-line. The regular product and its derivatives have exponential growth at most $\sum w_i$ by the angular integral.

## 4. Exactly which rows are missing?

Take a fundamental matrix $\Psi$ of the original system. At each nonzero ordinary point the rows $\partial^j e$ span the whole fiber. Otherwise some nonzero column combination of $\Psi$ would have first component with all derivatives zero there, contradicting C1449. Over the Laurent polynomial ring the rows therefore generate the whole module. Indeed the ideal of their maximal minors has no nonzero common root, and the adjugate formula suffices. In particular
\[
 t^L\mathbb C[t]^{1\times D}\subset\mathcal V
\]
for some $L$, since a finite set of Laurent combinations gives the standard basis.

Near zero take in each factor the regular column and a logarithmic column, normalized to have log coefficient the regular column. Their two-row fundamental matrix is a meromorphically invertible matrix times $\exp(N_j\log t)$ with $N_j$ a single nilpotent Jordan block of size two. Tensoring the symmetric powers gives
\[
 \Psi=P(t)\exp(N\log t),\quad P,P^{-1}\text{ meromorphic at zero},
 \qquad N=\sum_j d\rho_j(N_j).
\]
Here $P$ has no logarithms, $d\rho_j$ denotes the induced infinitesimal action on the indicated symmetric power. The first row of $P$ is holomorphic since the scalar regular and logarithm-subtracted solutions are holomorphic. On rows $rP$ the derivative action is $p\mapsto p'+pN/t$.

For the constant column space $U=\ker N$ define
\[
 \pi(r)=\operatorname{pp}_{0}\big((rP)|_U\big)
 \ \in\ \big(t^{-1}\mathbb C[t^{-1}]\big)\otimes U^* .
\]
Here $\operatorname{pp}_0$ keeps the negative powers. On the target $t$ acts modulo holomorphic series and $\partial$ acts by ordinary differentiation. This is a module map since $NU=0$. It kills $e$. It is onto because arbitrary prescribed finite principal parts on $U$ can be extended to Laurent rows, multiplied by $P^{-1}$ and truncated far enough in positive powers to leave the required principal parts unchanged.

**Local calculation.** The kernel is exactly $\mathcal V$. To see this, work in $p=rP$ coordinates using meromorphic germs. Take the span of $\mathcal V P$ over holomorphic germs. This span is stable under $p\mapsto p'+pN/t$ and contains every row vanishing to sufficiently high order, by the inclusion with $L$ above and meromorphic invertibility. It contains all holomorphic rows by descending induction, since differentiation of $t^h c$ gives $t^{h-1}c(hI+N)$ for constant rows $c$, with $hI+N$ invertible for $h>0$. At $h=0$ it gives precisely the simple poles with coefficient in the row space of $N$, the annihilator of $U$. For a pole of order $m>0$, differentiation replaces its leading row $c$ by $c(N-mI)$ at the next order. This matrix is invertible on the row space of $N$, so further differentiation gives all higher poles there. These are exactly the rows with vanishing principal part on $U$. Conversely the span stays in that kernel.

For a Laurent row $r$ satisfying the local test, express $rP$ in this holomorphic span and cancel $P$. Replace the finitely many holomorphic coefficients by long enough Taylor polynomials. The remainder in the original coordinates is a Laurent row vanishing to order at least $L$, hence in $\mathcal V$. This passes the local conclusion back to the polynomial module globally.

Finally $\dim U=b$. Put the standard two-dimensional raising, lowering and diagonal operators on every factor and take their sums on the tensor product. With the inner product induced from the standard tensor powers, raising $N$ and lowering $N^*$ are adjoints, and $[N,N^*]$ acts by $h=n-2|k|$ on a level. On weight $h$ one has $\|N^*v\|^2-\|Nv\|^2=h\|v\|^2$. Thus raising is injective on negative weights and maps weight $h$ onto weight $h+2$ when the latter weight is positive. The dimensions of the kernels telescope to the dimension of the central nonnegative weight, precisely $b$.

## 5. Transfer back to scalar solutions

View the modules as modules over $\mathbb C[s]$ by $s=\partial$ and pass to $\mathbb C(s)$. Localization is exact (all denominators can be cleared at once). The derivative $-t$ extends by the product rule. The target of $\pi$ becomes a trivial connection of dimension $b$, since it is freely generated over $\mathbb C[\partial]$ by the classes of $t^{-1}$ times constant functionals on $U$, all killed by $t$.

The localized $\mathcal W$ has dimension exactly $D$, with basis the monomials of exponent $-1$. To check this use symbols $[t^h e_i]$ for all integer $h$ and constant basis rows $e_i$. The only vector relations to impose are
\[
 (sI-A)[t^h e]=(hI-K)[t^{h-1}e],
\]
where inside this display $[t^h e]$ denotes the column listing **all** the row symbols. This presentation follows by taking the vector space basis of Laurent monomials and imposing the action of $s$ on each basis entry, which reduces any polynomial coefficient to constants before localization. Starting at exponent $-1$, solve for exponents $0,1,2,\ldots$ with $h=0,1,2,\ldots$ using $(sI-A)^{-1}$. In the other direction take $h=-1,-2,\ldots$ to solve for $h-1$ since $hI-K$ is invertible. Thus $[t^{-1}e]$ is free, with no constraints, and $h=0$ gives $[e]$ in terms of it by the possibly singular matrix $-K$.

By exactness the localized $\mathcal V$ has dimension $D-b$. The endpoint lemma identifies this with the dimension of the rational span of all derivatives of $G$, hence the minimum scalar order. Notice that $[t^{-1}e]$, rather than the constant rows, was needed for the ambient calculation. The constant rows span just $D-1$ dimensions since $K$ has a one-dimensional kernel.

## 6. The polynomial solutions invisible to the first coordinate

The link with the original Fuchsian system can be made completely explicit. Near a generic ordinary point take its $D$-dimensional solution space. For $u\in U$ the meromorphic vector $Y_u=P(t)u$ solves the original system. Define the polynomial vector
\[
 W_u(s)=\operatorname{Res}_{t=0} e^{-st}Y_u(t)\,dt .
\]
Its first coordinate is zero by holomorphy of the first row of $P$. Integration by parts on a small circle gives the Fuchsian system of §2. Its kernel as a map from $U$ consists of precisely the holomorphic vector solutions at zero, of dimension one. Indeed vanishing of the polynomial kills each negative Laurent coefficient, and the Taylor recursion $(hI+K)y_h=Ay_{h-1}$ determines all coefficients from $y_0\in\ker K$. The physical vector supplies such a solution.

This gives $b-1$ polynomial vectors. They obey
\[
 ((sI-A)W_u)_{\bf0}=0
\]
by the residue of the derivative of $e^{-st}(Y_u)_{\bf0}$. One more independent solution with first coordinate zero is the constant vector supported on any one index of level one. It solves the system since $(K-I)$ kills it. The displayed quantity is nonzero since that column of the first row of $A$ is nonzero. This gives $b$ polynomial solutions in the projection kernel.

For clarity, the differential order of the row projecting the full system is the dimension of its scalar solution image. Stack its successive derivative rows up to their first rational dependence. At a generic ordinary point they have full row rank, and initial data are arbitrary. Thus the image has precisely that dimension and satisfies the monic row equation. It contains $G$, so this order is at least $D-b$. The polynomial kernel makes it at most $D-b$. Equality follows. The monic row equation equals the minimal one of $G$, since their difference would have smaller order. This proves surjection and identifies the entire kernel for every $n$.

The minimal scalar equation is regular singular in the sense of its differential module. One can also see the moderate growth directly from this description of its solutions. At an extra finite pole of its coefficients, all solutions extend holomorphically since the full system is ordinary there. At a signed sum for odd $n$ the kernel just found has identity monodromy, so quotienting the semisimple full monodromy in §2 preserves the whole $-1$ eigenspace. This proves D even at a balanced sum. No apparent pole can masquerade as a nonzero multiplicity.

## 7. Independent check by formal Laplace transformation

For odd $n$ the lower bound in D has a shorter proof that does not need the exact order count. Clear denominators in the scalar equation of $G$ and invert the Laplace substitution. The result kills the regular product on $t>0$ by uniqueness, regardless of possible terms supported at zero. C1449 then gives all $q_\lambda$ independent scalar formal products at frequency $\lambda$. Apply the termwise map
\[
 e^{\lambda t}t^\alpha\longmapsto
 \Gamma(\alpha+1)(s-\lambda)^{-\alpha-1},
 \qquad \alpha\in-n/2+\mathbb Z.
\]
Each formal sum is bounded above in its $t$ powers. No Gamma factor has a pole or a zero. The functional equation intertwines multiplication by $t$ with $-\partial_s$ and differentiation with $s$. This is a purely formal map with no convergence assumption on the expansions at infinity.

To recover genuine local solutions, take the scalar equation from stacking derivative rows of the full Fuchsian system. Every formal solution of its right factor, the minimal scalar equation, solves this row equation as well. Complete the independent rows to an invertible rational matrix and express the system in this basis. Its first block is the scalar companion system. The remaining rows may depend on it. A local fundamental matrix for the full system is holomorphic times the residue powers in §2. Its projection has as many independent convergent columns as the row rank. A nonzero square minor of that projected fundamental matrix is invertible over convergent Laurent series in $(s-\lambda)^{1/2}$. Any formal companion solution with half-integral exponents is therefore a constant combination of the projected columns, by differentiating the coordinates in that basis. Thus the formal lower bound indeed counts genuine $-1$ eigenvectors. The reverse bound follows from the full system. This route also explains the obstacle to using the packet's Gamma argument at even $n$.

## 8. Checks and Mystery ledger · ej + tt

- Settled. Projecting from the Bessel system loses exactly $b$ dimensions. Of these $b-1$ come from principal parts of the meromorphic solutions at zero. The extra constant solution is necessary because the original row relation at level zero disappears on multiplying the equation by $t$.
- Settled. The pole at the half-line endpoint contributes no extra scalar order. Taking the jump of a logarithmic solution is an explicit proof. At odd $n$ no nontrivial local eigenspace can be lost in a polynomial kernel.
- For two equal lengths the missing space is the one level-one constant. At two distinct lengths $a,c$, the residue vector at level one is proportional to $(c,-a)$, by the constant-row constraint in §6. Either coordinate constant completes the two-dimensional kernel. The scalar order is two in both cases.
- Checks. For one length class $b=1$ and the order is $n$. For distinct lengths $b=\binom{n}{\lfloor n/2\rfloor}$. For $(1,1,2,2,4)$ the product is $(1+x+x^2)^2(1+x)$, so $b=5$ and the order is 13. The multiplicities at $0,2,4,6,8,10$ are $2,3,1,2,1,1$ respectively. For $(3,1,1,1,10)$ the central coefficient is four and the order is 12. The signed sums include a double $10$ despite leading stationary cancellation.
- Reviewed. The cold reader verified the Laurent presentation, local kernel, endpoint jump and scalar projection, including small cases. See `2026-12-12-cauchy-literature.md` for the scope of prior rank and local Fourier results. Our argument establishes the required extension directly.
- Open outside the first gate. At even $n$ the nonzero residue exponent is integral (and for $n=2$ both exponents are zero). The residue no longer determines monodromy. A logarithmic coefficient could lie in the polynomial kernel. No Jordan classification or global group assertion is used.
